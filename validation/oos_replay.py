# -*- coding: utf-8 -*-
"""Setup A 规则的长历史回放（SPY/QQQ，2008–2025，replay gamma 层）。

目的：把 live Setup A 的触发逻辑搬到 2008–2025 的长历史上，看它是否只是
2026-08~12 这段下跌行情的产物。

可复现的口径（只用回放行自带的截至 T 的输入 + T 之后的 ret_3d）：
  - gamma NEGATIVE   : net_gex < 0
  - trend DOWN       : spot(T)/spot(T-1) - 1 < -0.005（与 live trend_regime 同一阈值）
  - price_location   : 复用 live 的 price_location_of(spot, flip, call_wall, put_wall, band=0.02)
  - 命中             : ret_3d <= -0.02（与 Setup A Primary Target 同阈值）

诚实边界：
  - 回放 gamma 层的 flip 是 `_find_flip`（最低行权价起第一个 GEX 过零点）；负 Gamma 日
    几乎从不出现 spot < flip，因此 live A 的 below_flip 分支在回放里无法复现；
    本回放实际验证的是 near_put_concentration 分支（以及去掉 location 的消融）。
  - 仅 SPY/QQQ 有 2008–2025 的 Gamma 层数据；18 标的 IV 层只有 2023-06 起 3 年。
"""

from __future__ import annotations

import json
import statistics
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional

from engine.snapshot_builder import price_location_of, trend_regime
from validation.confidence import wilson_ci

PERIOD_BLOCKS = (
    ("2008-2014", "2008-01-01", "2014-12-31"),
    ("2015-2019", "2015-01-01", "2019-12-31"),
    ("2020-2025", "2020-01-01", "2025-12-31"),
)
TARGET_DIRECTION = "<="
TARGET_THRESHOLD = -0.02


def _block(date: str) -> str:
    for name, lo, hi in PERIOD_BLOCKS:
        if lo <= date <= hi:
            return name
    return "OTHER"


def build_gamma_features(rows: Iterable[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """从 replay 行里取 gamma 层，构造逐日特征（trend/location/gamma 符号/命中）。"""
    by_ticker: Dict[str, List[Dict[str, Any]]] = {}
    for r in rows:
        if r.get("layer") == "gamma":
            by_ticker.setdefault(r.get("ticker"), []).append(r)
    feats: List[Dict[str, Any]] = []
    for ticker, rs in by_ticker.items():
        rs.sort(key=lambda x: x.get("date", ""))
        prev_spot: Optional[float] = None
        for r in rs:
            inp = r.get("inputs") or {}
            out = r.get("outcome") or {}
            spot = inp.get("spot")
            net = inp.get("net_gex")
            ret3 = out.get("ret_3d")
            pct = (spot / prev_spot - 1.0) if (spot and prev_spot) else None
            loc = (
                price_location_of(spot, inp.get("flip"), inp.get("call_wall"), inp.get("put_wall"))
                if spot is not None
                else None
            )
            feats.append({
                "ticker": ticker,
                "date": str(r.get("date", ""))[:10],
                "spot": spot,
                "net_gex": net,
                "flip": inp.get("flip"),
                "location": loc,
                "trend": trend_regime(pct),
                "ret_3d": ret3,
                "hit": (ret3 is not None and ret3 <= TARGET_THRESHOLD),
            })
            prev_spot = spot
    return feats


def _summarize(rows: List[Dict[str, Any]]) -> Dict[str, Any]:
    rows = [r for r in rows if r.get("ret_3d") is not None]
    n = len(rows)
    if n == 0:
        return {"n": 0, "confirmed": 0, "rate": None, "ci": None,
                "mean_ret3d": None, "median_ret3d": None}
    k = sum(1 for r in rows if r["hit"])
    rets = [float(r["ret_3d"]) for r in rows]
    return {
        "n": n,
        "confirmed": k,
        "rate": k / n,
        "ci": wilson_ci(k, n),
        "mean_ret3d": statistics.mean(rets),
        "median_ret3d": statistics.median(rets),
    }


def _matched_base(selected: List[Dict[str, Any]], universe: List[Dict[str, Any]]) -> Dict[str, Any]:
    """按 (ticker, period_block) 分层的同层基率，按命中样本组成加权。"""
    strata: Dict[tuple, List[Dict[str, Any]]] = {}
    for r in universe:
        if r.get("ret_3d") is None:
            continue
        strata.setdefault((r["ticker"], _block(r["date"])), []).append(r)
    counts: Dict[tuple, int] = {}
    for r in selected:
        key = (r["ticker"], _block(r["date"]))
        counts[key] = counts.get(key, 0) + 1
    total = sum(counts.values())
    if total == 0:
        return {"rate": None, "n_strata": len(strata)}
    weighted = 0.0
    covered = 0
    for key, cnt in counts.items():
        pool = strata.get(key) or []
        if not pool:
            continue
        rate = sum(1 for x in pool if x["hit"]) / len(pool)
        weighted += rate * cnt
        covered += cnt
    return {"rate": weighted / covered if covered else None, "n_strata": len(strata)}


def setup_a_replay_oos(replay_path: str | Path) -> Dict[str, Any]:
    rows = []
    with open(replay_path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                rows.append(json.loads(line))
    feats = build_gamma_features(rows)
    universe = [r for r in feats if r.get("ret_3d") is not None]

    def _is_a_proxy(r: Dict[str, Any]) -> bool:
        return (
            r.get("net_gex") is not None
            and r["net_gex"] < 0
            and r.get("trend") == "DOWN"
            and r.get("location") in ("below_flip", "near_put_concentration")
        )

    variants: List[tuple] = [
        ("all_gamma", "全部 gamma 回放行（对照）", lambda r: True),
        ("gamma_negative", "仅 Gamma NEGATIVE", lambda r: r.get("net_gex") is not None and r["net_gex"] < 0),
        ("trend_down_only", "仅趋势 DOWN", lambda r: r.get("trend") == "DOWN"),
        ("gamma_neg_trend_down", "Gamma NEGATIVE + 趋势 DOWN",
         lambda r: r.get("net_gex") is not None and r["net_gex"] < 0 and r.get("trend") == "DOWN"),
        ("near_put_only", "仅 near_put_concentration",
         lambda r: r.get("location") == "near_put_concentration"),
        ("a_proxy", "A 代理（负 Gamma + 趋势 DOWN + 近 Put 墙）", _is_a_proxy),
    ]
    results: Dict[str, Any] = {}
    for key, label, pred in variants:
        sel = [r for r in universe if pred(r)]
        summ = _summarize(sel)
        base = _matched_base(sel, universe)
        lifted = None
        if summ["rate"] is not None and base.get("rate") is not None:
            lifted = (summ["rate"] - base["rate"]) * 100.0
        results[key] = {
            "label": label,
            "summary": summ,
            "matched_base_rate": base.get("rate"),
            "n_strata": base.get("n_strata"),
            "lift_pp": lifted,
        }

    a_rows = [r for r in universe if _is_a_proxy(r)]
    by_period = {}
    for name, lo, hi in PERIOD_BLOCKS:
        sub = [r for r in a_rows if lo <= r["date"] <= hi]
        summ = _summarize(sub)
        base = _matched_base(sub, universe)
        by_period[name] = {
            "summary": summ,
            "matched_base_rate": base.get("rate"),
            "lift_pp": ((summ["rate"] - base["rate"]) * 100.0)
            if (summ["rate"] is not None and base.get("rate") is not None) else None,
        }

    early = [r for r in a_rows if r["date"] <= "2016-12-31"]
    late = [r for r in a_rows if r["date"] > "2016-12-31"]
    split = {}
    for name, sub in (("2008-2016", early), ("2017-2025", late)):
        summ = _summarize(sub)
        base = _matched_base(sub, universe)
        split[name] = {
            "summary": summ,
            "matched_base_rate": base.get("rate"),
            "lift_pp": ((summ["rate"] - base["rate"]) * 100.0)
            if (summ["rate"] is not None and base.get("rate") is not None) else None,
        }

    below_flip_neg = sum(
        1 for r in feats
        if r.get("net_gex") is not None and r["net_gex"] < 0 and r.get("location") == "below_flip"
    )
    return {
        "source_rows": len(universe),
        "tickers": sorted({r["ticker"] for r in universe}),
        "date_range": [min((r["date"] for r in universe), default=None),
                       max((r["date"] for r in universe), default=None)],
        "variants": results,
        "a_proxy_by_period": by_period,
        "a_proxy_split": split,
        "below_flip_negative_gamma_rows": below_flip_neg,
        "note": (
            "回放 gamma 层 flip 为最低行权价首个 GEX 过零点，负 Gamma 日不存在 spot<flip，"
            "below_flip 分支无法在长历史复现；A 代理实际覆盖 near_put_concentration 分支。"
        ),
    }


def build_repriced_features(rows: Iterable[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """从重定价回放行（layer=gamma_repriced）构造特征：primary flip 与实盘同口径。"""
    by_ticker: Dict[str, List[Dict[str, Any]]] = {}
    for r in rows:
        if r.get("layer") == "gamma_repriced":
            by_ticker.setdefault(r.get("ticker"), []).append(r)
    feats: List[Dict[str, Any]] = []
    for ticker, rs in by_ticker.items():
        rs.sort(key=lambda x: x.get("date", ""))
        prev_spot: Optional[float] = None
        for r in rs:
            inp = r.get("inputs") or {}
            out = r.get("outcome") or {}
            spot = inp.get("spot")
            net = inp.get("net_gex_at_spot")
            if net is None:
                net = inp.get("net_gex")
            flips = inp.get("flip_levels") or []
            primary = inp.get("primary_flip")
            price_ref = primary if primary is not None else (flips[0] if flips else None)
            loc = (
                price_location_of(spot, price_ref, inp.get("call_wall"), inp.get("put_wall"))
                if spot is not None
                else None
            )
            pct = (spot / prev_spot - 1.0) if (spot and prev_spot) else None
            ret3 = out.get("ret_3d")
            feats.append({
                "ticker": ticker,
                "date": str(r.get("date", ""))[:10],
                "spot": spot,
                "net_gex": net,
                "primary_flip": primary,
                "location": loc,
                "trend": trend_regime(pct),
                "ret_3d": ret3,
                "hit": (ret3 is not None and ret3 <= TARGET_THRESHOLD),
            })
            prev_spot = spot
    return feats


def setup_a_repriced_oos(repriced_path: str | Path) -> Dict[str, Any]:
    """Setup A 全规则（含 below_flip）在实盘同口径重定价长历史回放上的表现。"""
    import collections

    rows = []
    with open(repriced_path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                rows.append(json.loads(line))
    feats = build_repriced_features(rows)
    universe = [r for r in feats if r.get("ret_3d") is not None]

    def _is_a(r: Dict[str, Any]) -> bool:
        return (
            r.get("net_gex") is not None
            and r["net_gex"] < 0
            and r.get("trend") == "DOWN"
            and r.get("location") in ("below_flip", "near_put_concentration")
        )

    variants = [
        ("all_repriced", "全部重定价回放行（对照）", lambda r: True),
        ("gamma_negative", "仅 Gamma NEGATIVE（实盘同口径）",
         lambda r: r.get("net_gex") is not None and r["net_gex"] < 0),
        ("gamma_neg_trend_down", "Gamma NEGATIVE + 趋势 DOWN",
         lambda r: r.get("net_gex") is not None and r["net_gex"] < 0 and r.get("trend") == "DOWN"),
        ("below_flip_only", "仅 below_flip",
         lambda r: r.get("location") == "below_flip"),
        ("a_full", "A 全规则代理（负 Gamma + 趋势 DOWN + below_flip/近 Put 墙）", _is_a),
    ]
    results: Dict[str, Any] = {}
    for key, label, pred in variants:
        sel = [r for r in universe if pred(r)]
        summ = _summarize(sel)
        base = _matched_base(sel, universe)
        results[key] = {
            "label": label,
            "summary": summ,
            "matched_base_rate": base.get("rate"),
            "n_strata": base.get("n_strata"),
            "lift_pp": ((summ["rate"] - base["rate"]) * 100.0)
            if (summ["rate"] is not None and base.get("rate") is not None) else None,
        }
    a_rows = [r for r in universe if _is_a(r)]
    by_period = {}
    for name, lo, hi in PERIOD_BLOCKS:
        sub = [r for r in a_rows if lo <= r["date"] <= hi]
        summ = _summarize(sub)
        base = _matched_base(sub, universe)
        by_period[name] = {
            "summary": summ,
            "matched_base_rate": base.get("rate"),
            "lift_pp": ((summ["rate"] - base["rate"]) * 100.0)
            if (summ["rate"] is not None and base.get("rate") is not None) else None,
        }
    early = [r for r in a_rows if r["date"] <= "2016-12-31"]
    late = [r for r in a_rows if r["date"] > "2016-12-31"]
    split = {}
    for name, sub in (("2008-2016", early), ("2017-2025", late)):
        summ = _summarize(sub)
        base = _matched_base(sub, universe)
        split[name] = {
            "summary": summ,
            "matched_base_rate": base.get("rate"),
            "lift_pp": ((summ["rate"] - base["rate"]) * 100.0)
            if (summ["rate"] is not None and base.get("rate") is not None) else None,
        }
    loc_counts = dict(collections.Counter(r.get("location") for r in universe))
    return {
        "source_rows": len(universe),
        "tickers": sorted({r["ticker"] for r in universe}),
        "date_range": [min((r["date"] for r in universe), default=None),
                       max((r["date"] for r in universe), default=None)],
        "variants": results,
        "a_proxy_by_period": by_period,
        "a_proxy_split": split,
        "location_counts": loc_counts,
        "note": "重定价口径与 live regime_map 一致（sticky-strike BS 重定价 + sign_resolved_nearest primary flip）；含 below_flip 分支。",
    }
