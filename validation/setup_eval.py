# -*- coding: utf-8 -*-
"""Setup 验证层：命中率 + 匹配基率（同标的、同期间）+ Wilson 区间 + 环境拆分。

纪律：
  - 条件率用独立 Episode（代表事件 outcome），EXPIRED/PENDING/INVALIDATED 不入分母；
  - 基率必须同标的、同期间加权，不能拿 SPY 的基率去比 NVDA 的条件率；
  - n 小就如实标 n 小、给 Wilson CI，不给"已验证"结论。
"""

from __future__ import annotations

import math
from typing import Any, Callable, Dict, Iterable, List, Optional, Tuple

from validation.confidence import wilson_ci


def _hit(direction: str, threshold: float, value: float) -> bool:
    if direction == ">=":
        return value >= threshold
    if direction == "<=":
        return value <= threshold
    if direction == ">":
        return value > threshold
    if direction == "<":
        return value < threshold
    return False


def _max_drawdown(closes: List[float]) -> float:
    peak = closes[0]
    mdd = 0.0
    for c in closes[1:]:
        if c > peak:
            peak = c
        dd = (peak - c) / peak if peak else 0.0
        if dd > mdd:
            mdd = dd
    return mdd


def daily_hit_rows(
    closes: List[Dict[str, Any]],
    metric: str,
    direction: str,
    threshold: float,
    horizon: int,
    rv_rows: Optional[List[Dict[str, Any]]] = None,
) -> List[Tuple[str, bool]]:
    """单标的逐日基率样本：返回 [(anchor_date, hit)]，口径与 OutcomeEngine 一致。

    - 3D_close_return: anchor i → closes[i+horizon] / closes[i] - 1
    - 5D_rv_expansion / 5D_rv_contraction: anchor i → 终点日 i+horizon 的 rv5d/rv20d
    - 3D_mdd: anchor i → [i, i+horizon] 收盘路径的最大回撤
    """
    rows = sorted(closes, key=lambda r: r["date"][:10])
    if len(rows) <= horizon:
        return []
    out: List[Tuple[str, bool]] = []
    if metric == "3D_close_return":
        for i in range(len(rows) - horizon):
            a, b = float(rows[i]["close"]), float(rows[i + horizon]["close"])
            if a <= 0:
                continue
            out.append((rows[i]["date"][:10], _hit(direction, threshold, b / a - 1.0)))
        return out
    if metric in ("5D_rv_expansion", "5D_rv_contraction"):
        rv_map = {r["date"][:10]: r for r in (rv_rows or [])}
        for i in range(len(rows) - horizon):
            end = rows[i + horizon]["date"][:10]
            r = rv_map.get(end)
            if not r:
                continue
            rv5, rv20 = r.get("rv5d"), r.get("rv20d")
            if rv5 is None or rv20 is None or float(rv20) == 0:
                continue
            out.append((rows[i]["date"][:10], _hit(direction, threshold, float(rv5) / float(rv20))))
        return out
    if metric == "3D_mdd":
        for i in range(len(rows) - horizon):
            seg = [float(rows[j]["close"]) for j in range(i, i + horizon + 1)]
            if not seg or seg[0] <= 0:
                continue
            out.append((rows[i]["date"][:10], _hit(direction, threshold, _max_drawdown(seg))))
        return out
    return []


def matched_base_rate(
    anchors: Iterable[Tuple[str, str]],
    hits_by_ticker: Dict[str, List[Tuple[str, bool]]],
    full_history: bool = False,
    by_month: bool = False,
) -> Dict[str, Any]:
    """按 (ticker, anchor_date) 样本组成加权的基率。

    full_history=False: 每个标的只取该标的事件锚点日期跨度 [min,max] 内的逐日基率（同期同标的）；
    full_history=True : 每个标的取全部可用历史（仅作背景参照）；
    by_month=True     : 再把基率按锚点所在自然月匹配（ticker × month），逐锚点等权平均。
    返回 {"rate", "n_events", "n_samples", "per_ticker"}；无样本 rate=None。
    """
    anchors = [(t, d) for t, d in anchors]
    if by_month:
        rows_by_t: Dict[str, List[Tuple[str, bool]]] = {}
        weighted = 0.0
        covered = 0
        samples = 0
        for t, d in anchors:
            if t not in rows_by_t:
                rows_by_t[t] = hits_by_ticker.get(t) or []
            rows = [(x, h) for x, h in rows_by_t[t] if x[:7] == d[:7]]
            if not rows:
                continue
            weighted += sum(1 for _, h in rows if h) / len(rows)
            covered += 1
            samples += len(rows)
        return {
            "rate": weighted / covered if covered else None,
            "n_events": len(anchors),
            "n_samples": samples,
            "per_ticker": {},
        }
    by_t: Dict[str, List[str]] = {}
    for t, d in anchors:
        by_t.setdefault(t, []).append(d)
    total_w = len(anchors)
    if total_w == 0:
        return {"rate": None, "n_events": 0, "n_samples": 0, "per_ticker": {}}
    weighted = 0.0
    covered = 0
    total_samples = 0
    per_ticker: Dict[str, Dict[str, Any]] = {}
    for t, dates in by_t.items():
        rows = hits_by_ticker.get(t) or []
        if not full_history and rows:
            lo, hi = min(dates), max(dates)
            rows = [(d, h) for d, h in rows if lo <= d <= hi]
        if not rows:
            per_ticker[t] = {"rate": None, "n": 0, "events": len(dates)}
            continue
        rate = sum(1 for _, h in rows if h) / len(rows)
        per_ticker[t] = {"rate": rate, "n": len(rows), "events": len(dates)}
        weighted += rate * len(dates)
        covered += len(dates)
        total_samples += len(rows)
    return {
        "rate": weighted / covered if covered else None,
        "n_events": total_w,
        "n_samples": total_samples,
        "per_ticker": per_ticker,
    }


def weekly_cluster_ci(rows: Iterable[Dict[str, Any]]) -> Dict[str, Any]:
    """按锚点自然周聚类的稳健 95% 置信区间（修正同一周多标的/重叠窗口的相关性）。

    输入行需含 anchor（YYYY-MM-DD）与 outcome。聚类数过少（<4）返回 None，不硬算。
    """
    from datetime import date as _date

    clusters: Dict[str, List[bool]] = {}
    for r in rows:
        o = r.get("outcome")
        if o not in ("CONFIRMED", "REJECTED"):
            continue
        d = str(r.get("anchor") or "")[:10]
        try:
            iso = _date.fromisoformat(d).isocalendar()
            key = f"{iso[0]}-W{iso[1]:02d}"
        except ValueError:
            key = d[:7] or "UNKNOWN"
        clusters.setdefault(key, []).append(o == "CONFIRMED")
    n = sum(len(v) for v in clusters.values())
    G = len(clusters)
    if n == 0 or G < 4:
        return {"ci": None, "clusters": G}
    p = sum(sum(1 for x in v if x) for v in clusters.values()) / n
    sse = 0.0
    for v in clusters.values():
        n_i = len(v)
        k_i = sum(1 for x in v if x)
        sse += (k_i - n_i * p) ** 2
    var = (G / (G - 1)) * sse / (n * n)
    se = math.sqrt(var) if var > 0 else 0.0
    return {
        "ci": (max(0.0, p - 1.96 * se), min(1.0, p + 1.96 * se)),
        "clusters": G,
        "se": se,
    }


def summarize_outcomes(rows: Iterable[Dict[str, Any]]) -> Dict[str, Any]:
    """对带 outcome 的行（事件或 episode）汇总 CONFIRMED / REJECTED / 其它。"""
    confirmed = rejected = 0
    excluded: Dict[str, int] = {}
    for r in rows:
        o = r.get("outcome")
        if o == "CONFIRMED":
            confirmed += 1
        elif o == "REJECTED":
            rejected += 1
        else:
            key = str(o or "PENDING")
            excluded[key] = excluded.get(key, 0) + 1
    n = confirmed + rejected
    rate = confirmed / n if n else None
    ci = wilson_ci(confirmed, n) if n else None
    return {
        "confirmed": confirmed,
        "rejected": rejected,
        "n": n,
        "rate": rate,
        "ci": ci,
        "excluded": excluded,
    }


def group_breakdown(
    rows: Iterable[Dict[str, Any]],
    key_fn: Callable[[Dict[str, Any]], Optional[str]],
) -> List[Dict[str, Any]]:
    """按环境标签分组汇总；只保留有可评价样本（CONFIRMED/REJECTED）的分组。"""
    groups: Dict[str, List[Dict[str, Any]]] = {}
    for r in rows:
        k = key_fn(r)
        if k is None:
            k = "UNKNOWN"
        groups.setdefault(str(k), []).append(r)
    out = []
    for k in sorted(groups):
        s = summarize_outcomes(groups[k])
        if s["n"] == 0:
            continue
        out.append({"group": k, **s})
    return out


def setup_validation_card(
    episodes: Iterable[Dict[str, Any]],
    data_root: Any,
    setup_id: str,
    metric: str,
    direction: str,
    threshold: float,
    horizon: int,
) -> Dict[str, Any]:
    """日报验证卡：某 Setup 的独立 Episode 命中率、标的×月匹配基率、Lift、CI 与证据标签。"""
    from engine.eval_data import closes_for_ticker, rv_rows_from_closes

    s_eps = [e for e in episodes if e.get("setup_id") == setup_id]
    rows = [
        {
            "outcome": ep.get("representative_outcome", "PENDING"),
            "ticker": ep.get("ticker"),
            "anchor": str(ep.get("start_ts") or "")[:10],
        }
        for ep in s_eps
    ]
    summ = summarize_outcomes(rows)
    eval_rows = [r for r in rows if r["outcome"] in ("CONFIRMED", "REJECTED")]
    anchors = [(r["ticker"], r["anchor"]) for r in eval_rows]
    hits: Dict[str, List[Tuple[str, bool]]] = {}
    closes_by_t: Dict[str, List[Dict[str, Any]]] = {}
    for t in sorted({t for t, _ in anchors}):
        c = closes_for_ticker(data_root, t)
        closes_by_t[t] = c
        hits[t] = daily_hit_rows(c, metric, direction, threshold, horizon, rv_rows_from_closes(c)) if c else []
    # 路径统计：MFE/MAE（收盘口径，anchor→horizon）；成本后期望需要成本参数，未接入。
    mfes: List[float] = []
    maes: List[float] = []
    for t, anchor in anchors:
        c = closes_by_t.get(t) or []
        idx = {str(r.get("date") or "")[:10]: i for i, r in enumerate(c)}
        i = idx.get(str(anchor)[:10])
        if i is None or i + horizon >= len(c):
            continue
        try:
            entry = float(c[i]["close"])
            seg = [float(x["close"]) for x in c[i:i + horizon + 1]]
        except (KeyError, TypeError, ValueError):
            continue
        if entry <= 0 or not seg:
            continue
        mfes.append(max(seg) / entry - 1.0)
        maes.append(min(seg) / entry - 1.0)
    mfe_avg = (sum(mfes) / len(mfes)) if mfes else None
    mae_avg = (sum(maes) / len(maes)) if maes else None
    base = matched_base_rate(anchors, hits, by_month=True)
    cluster = weekly_cluster_ci(eval_rows)
    ci = cluster.get("ci") or summ.get("ci")
    base_rate = base.get("rate")
    if summ["n"] == 0:
        evidence = "无已评价样本（观察级）"
    elif summ["n"] < 10:
        evidence = "样本不足（观察级）"
    elif base_rate is None or ci is None:
        evidence = "观察级（基率不足，不可作信号）"
    elif ci[0] > base_rate:
        evidence = "观察级：点估计高于基率，聚类稳健 CI 下界高于基率（仍非交易信号）"
    elif ci[1] < base_rate:
        evidence = "观察级：低于基率（不可作为信号）"
    else:
        evidence = "观察级：与基率不可区分（不可作为信号）"
    span_start = min((a for _, a in anchors), default=None)
    span_end = max((a for _, a in anchors), default=None)
    return {
        "n": summ["n"],
        "n_eval": len(eval_rows),
        "confirmed": summ["confirmed"],
        "rejected": summ["rejected"],
        "rate": summ["rate"],
        "ci": ci,
        "cluster_ci": cluster.get("ci"),
        "cluster_weeks": cluster.get("clusters"),
        "matched_base_rate": base_rate,
        "matched_base_events": base.get("n_events"),
        "lift_pp": (summ["rate"] - base_rate) * 100.0
        if (summ["rate"] is not None and base_rate is not None) else None,
        "evidence": evidence,
        "metric": metric,
        "direction": direction,
        "threshold": threshold,
        "horizon": horizon,
        "horizon_label": f"{horizon}D",
        "hit_definition": f"{metric} {direction} {threshold}（{horizon}D）",
        "span_start": span_start,
        "span_end": span_end,
        "independent_events": cluster.get("clusters"),
        "mfe": mfe_avg,
        "mae": mae_avg,
        "mfe_mae_n": len(mfes),
        "expectancy_after_cost": None,
        "expectancy_note": "成本参数未定义，未接入；MFE/MAE 为收盘口径均值",
    }
