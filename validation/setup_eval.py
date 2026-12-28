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
) -> Dict[str, Any]:
    """按 (ticker, anchor_date) 样本组成加权的基率。

    full_history=False: 每个标的只取该标的事件锚点日期跨度 [min,max] 内的逐日基率（同期同标的）；
    full_history=True : 每个标的取全部可用历史（仅作背景参照）。
    返回 {"rate", "n_events", "n_samples", "per_ticker"}；无样本 rate=None。
    """
    anchors = [(t, d) for t, d in anchors]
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
