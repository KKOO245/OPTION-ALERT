# -*- coding: utf-8 -*-
"""Forward Expiration Structure v1（冻结 2026-08-24）。

独立观察层：回答"OI 变化集中在哪个未来时间窗口 × 行权价区域"。
纪律：
  - 不预测价格、不判断买卖方向（买卖方不可观测），不进入 Direction Edge / Gate；
  - ΔOI 对比"最近一次保存的期权链快照"（storage.save_snapshot）；
  - 上次没有的合约/到期日 → ΔOI = N/A（新上架），不算 0；
  - Forward Activity = max(C 侧, P 侧) 的 event_magnitude 等级（复用 r1/r2/绝对ΔOI 阈值）；
  - L2 仅 Activity=HIGH 展开；L3 需 HIGH + 距现价≤±5% + OI 集中 Top3 + ΔOI/Volume 高。
"""

from __future__ import annotations

import datetime
import math
import os
from pathlib import Path
from typing import Any, Dict, List, Optional

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_CONFIG_ROOT = os.path.join(BASE_DIR, "config")
THRESHOLDS_FILE = "thresholds.yaml"

_DEFAULTS = {
    "n_expirations": 4,
    "min_dte": 1,
    "top_delta_oi_n": 3,
    "l3_max_distance_pct": 5.0,
}


def _num(v):
    try:
        f = float(v)
    except (TypeError, ValueError):
        return None
    return f if math.isfinite(f) else None


def _load_cfg(config_root: Optional[str]) -> Dict[str, Any]:
    from engine import yaml_mini

    root = Path(config_root) if config_root else Path(DEFAULT_CONFIG_ROOT)
    path = root / THRESHOLDS_FILE
    if not path.exists():
        # 兼容调用方传"仓库根目录"与传"config 目录"两种约定
        alt = root / "config" / THRESHOLDS_FILE
        if alt.exists():
            path = alt
    return yaml_mini.load(path)


def _contract_rows(contracts: Optional[List[Dict[str, Any]]]) -> List[Dict[str, Any]]:
    rows = []
    for c in contracts or []:
        try:
            typ = str(c.get("type") or "").lower()
            if typ not in ("call", "put"):
                continue
            strike = float(c.get("strike"))
            if not math.isfinite(strike):
                continue
            exp_raw = c.get("expiration")
            vol = _num(c.get("volume"))
            rows.append({
                "symbol": c.get("contract_symbol"),
                "expiration": str(exp_raw)[:10] if exp_raw is not None else "",
                "type": typ,
                "strike": strike,
                "last": _num(c.get("last")),
                "volume": vol if vol is not None else 0.0,
                # NaN/缺失 → None：这是"未知"，不是 0；ΔOI 时跳过，不冒充变化
                "oi": _num(c.get("open_interest")),
                "iv": _num(c.get("iv")),
                "delta": _num(c.get("delta")),
            })
        except (TypeError, ValueError):
            continue
    return rows


def _iter_prev_rows(prev) -> List[Any]:
    """兼容 pandas DataFrame 或 list[dict]（测试零依赖用 list）。"""
    if prev is None:
        return []
    if hasattr(prev, "iterrows"):
        return [r for _, r in prev.iterrows()]
    return list(prev)


def _prev_oi_map(prev) -> Dict[str, float]:
    """基线合约 → OI。基线 OI 是 NaN/缺失时视为无前值（不参与 ΔOI），
    避免 NaN 进入差值后在取整处崩溃（2026-12-16 SOXX 事故）。"""
    out: Dict[str, float] = {}
    for r in _iter_prev_rows(prev):
        if not hasattr(r, "get"):
            continue
        sym = r.get("contractSymbol") or r.get("contract_symbol")
        if not sym:
            continue
        raw = r.get("openInterest")
        if raw is None or (isinstance(raw, float) and math.isnan(raw)):
            raw = r.get("open_interest")
        val = _num(raw)
        if val is None:
            continue
        out[str(sym)] = val
    return out


def _prev_symbols(prev) -> set:
    """基线里出现过的全部合约符号（含 OI 为 NaN 的行）：用于区分"新上架"与"基线缺失"。"""
    syms = set()
    for r in _iter_prev_rows(prev):
        if not hasattr(r, "get"):
            continue
        sym = r.get("contractSymbol") or r.get("contract_symbol")
        if sym:
            syms.add(str(sym))
    return syms


def _exp_max_pain(crs: List[Dict[str, Any]]) -> Optional[float]:
    """该期限 Max Pain（结算口径，与 metrics.max_pain 同公式）：让期权买方在假设结算价 S 下
    总赔付最小的行权价。只依赖 OI 分布，与 Spot/IV/Wall 无关。薄/空链返回 None。"""
    rows = [c for c in crs if (c.get("oi") or 0) > 0]
    if not rows:
        return None
    strikes = sorted({c["strike"] for c in rows})
    best_k, best_cost = None, None
    for s in strikes:
        cost = 0.0
        for c in rows:
            k = c["strike"]
            oi = c["oi"]
            if c["type"] == "call" and k <= s:
                cost += (s - k) * oi
            elif c["type"] == "put" and k >= s:
                cost += (k - s) * oi
        if best_cost is None or cost < best_cost:
            best_cost, best_k = cost, s
    return best_k


def _exp_wall(crs: List[Dict[str, Any]], typ: str, spot: Optional[float],
              wq: Optional[Dict[str, Any]] = None,
              ticker: Optional[str] = None) -> Optional[Dict[str, Any]]:
    """该期限单侧 Wall（与 metrics.walls_v1 同口径，墙位候选参数一致）：
      - 距离过滤：|Wall 距现价| > distance_cap_pct → REMOTE（彩票式远端档），返回 None 不进报告；
      - dominance：Wall OI / 次强非零 OI ≥ dominance_min；
      - strength：Wall OI ≥ strength_median_mult × 非零 OI 中位数；
      PRIMARY = 距离内 + dominant + strong；WEAK = 距离内但不满足 dominance/strength。"""
    if spot is None:
        return None
    wq = wq or {}
    t = (ticker or "").upper()
    cap = float((wq.get("distance_cap_by_ticker") or {}).get(
        t, wq.get("distance_cap_pct", 10.0)
    ))
    dom_min = float(wq.get("dominance_min", 1.5))
    str_mult = float(wq.get("strength_median_mult", 3.0))
    oi_by_k: Dict[float, float] = {}
    for c in crs:
        if c.get("type") != typ:
            continue
        oi = c.get("oi") or 0
        if oi <= 0:
            continue
        k = c["strike"]
        oi_by_k[k] = oi_by_k.get(k, 0.0) + oi
    if not oi_by_k:
        return None
    remote_k = max(oi_by_k, key=lambda k: oi_by_k[k])
    remote_oi = oi_by_k[remote_k]
    remote_dist = (remote_k / float(spot) - 1.0) * 100.0
    candidate = {k: v for k, v in oi_by_k.items()
                 if abs((k / float(spot) - 1.0) * 100.0) <= cap}
    if not candidate:
        return None  # 全档均为远端彩票档
    peak_k = max(candidate, key=lambda k: candidate[k])
    peak_oi = candidate[peak_k]
    dist = (peak_k / float(spot) - 1.0) * 100.0
    fallback = peak_k != remote_k
    if fallback and peak_oi < 0.20 * remote_oi:
        return None  # 带内档位过弱：不以噪音冒充墙位
    others = [v for k, v in candidate.items() if k != peak_k]
    others = [v for k, v in oi_by_k.items() if k != peak_k]
    dominance = peak_oi / max(others) if others else None
    vals = sorted(oi_by_k.values())
    n = len(vals)
    median = vals[n // 2] if n % 2 else (vals[n // 2 - 1] + vals[n // 2]) / 2.0
    strong = peak_oi >= str_mult * median
    cls = "PRIMARY" if (dominance is not None and dominance >= dom_min and strong) else "WEAK"
    out = {"strike": peak_k, "oi": round(peak_oi, 0), "class": cls}
    if fallback:
        out["fallback_from_remote"] = {"strike": remote_k, "oi": round(remote_oi, 0), "distance_pct": round(remote_dist, 2)}
    return out


def build_forward_structure(
    contracts: Optional[List[Dict[str, Any]]],
    prev,
    spot: Optional[float],
    as_of_date: Optional[datetime.date] = None,
    config_root: Optional[str] = None,
    ticker: Optional[str] = None,
    delta_policy: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    cfg = _load_cfg(config_root)
    fs = cfg.get("forward_structure") or _DEFAULTS
    n_exp = int(fs.get("n_expirations", 4))
    min_dte = int(fs.get("min_dte", 1))
    top_n = int(fs.get("top_delta_oi_n", 3))
    l3_dist = float(fs.get("l3_max_distance_pct", 5.0))
    act_t = cfg.get("activity_magnitude") or {}

    from engine.annotations import event_magnitude

    today = as_of_date or datetime.date.today()
    prev_oi = _prev_oi_map(prev)
    prev_syms = _prev_symbols(prev)

    rows = _contract_rows(contracts)
    by_exp: Dict[str, List[Dict[str, Any]]] = {}
    for r in rows:
        by_exp.setdefault(r["expiration"], []).append(r)

    expirations: List[Dict[str, Any]] = []
    for exp, crs in by_exp.items():
        try:
            dte = (datetime.date.fromisoformat(exp) - today).days
        except ValueError:
            continue
        if dte < min_dte:
            continue
        calls = [c for c in crs if c["type"] == "call"]
        puts = [c for c in crs if c["type"] == "put"]
        if not calls and not puts:
            continue

        # 缺失 OI（None，多来自 yfinance 的 NaN）不参与求和，也不冒充为 0。
        call_oi = sum(c["oi"] for c in calls if c["oi"] is not None)
        put_oi = sum(c["oi"] for c in puts if c["oi"] is not None)
        call_vol = sum(c["volume"] for c in calls)
        put_vol = sum(c["volume"] for c in puts)
        has_prev = any(c["symbol"] in prev_syms for c in crs)

        # 同合约口径：ΔOI 只统计"上次也存在的合约"且两侧 OI 都是有效数值；
        # 任一侧是 NaN/缺失 → 视为无前值、跳过差值（不冒充 0）。
        matched_calls = [c for c in calls if c["symbol"] in prev_oi and c["oi"] is not None]
        matched_puts = [c for c in puts if c["symbol"] in prev_oi and c["oi"] is not None]
        call_oi_prev = sum(prev_oi[c["symbol"]] for c in matched_calls)
        put_oi_prev = sum(prev_oi[c["symbol"]] for c in matched_puts)
        call_oi_matched = sum(c["oi"] for c in matched_calls)
        put_oi_matched = sum(c["oi"] for c in matched_puts)
        call_d = (call_oi_matched - call_oi_prev) if has_prev else None
        put_d = (put_oi_matched - put_oi_prev) if has_prev else None
        call_new_oi = (sum(c["oi"] for c in calls
                           if c["symbol"] not in prev_syms and c["oi"] is not None)
                       if has_prev else 0.0)
        put_new_oi = (sum(c["oi"] for c in puts
                          if c["symbol"] not in prev_syms and c["oi"] is not None)
                      if has_prev else 0.0)

        # ATM：行权价离现价最近
        atm_strike = None
        atm_call_price = atm_put_price = atm_iv = None
        if spot is not None:
            atm_strike = min(crs, key=lambda c: abs(c["strike"] - float(spot)))["strike"]
            atm_call = next((c for c in calls if abs(c["strike"] - atm_strike) < 1e-6), None)
            atm_put = next((c for c in puts if abs(c["strike"] - atm_strike) < 1e-6), None)
            # ExpMove v2：优先 bid/ask mid（更稳），缺失回退 last
            atm_call_price = (atm_call.get("mid") if atm_call else None) or (atm_call.get("last") if atm_call else None)
            atm_put_price = (atm_put.get("mid") if atm_put else None) or (atm_put.get("last") if atm_put else None)
            ivs = [c["iv"] for c in (atm_call, atm_put) if c and c["iv"] is not None]
            atm_iv = round(sum(ivs) / len(ivs), 4) if ivs else None
        # ExpMove 期限化（expmove_v1）：ATM 跨式价 ÷ 现价 × 100，逐期限独立
        expmove_pct = None
        if spot is not None and atm_call_price is not None and atm_put_price is not None:
            expmove_pct = round((atm_call_price + atm_put_price) / float(spot) * 100.0, 2)

        # Top ΔOI（单一行权价明细，按 |ΔOI| 降序）
        top: List[Dict[str, Any]] = []
        for c in crs:
            if c["oi"] is None or c["symbol"] not in prev_oi:
                continue  # 无前值/新上架/当前或基线 OI 缺失 → 不参与变化计算
            d = c["oi"] - prev_oi[c["symbol"]]
            if abs(d) < 1:
                continue
            dist = (c["strike"] / float(spot) - 1.0) * 100.0 if spot else None
            mag = event_magnitude(c["volume"], prev_oi[c["symbol"]], c["oi"], act_t)
            notional = (d * c["last"] * 100.0) if c["last"] is not None else None
            # Top ΔOI 经济相关性：名义 < 阈值 或 距现价 > 远端阈值 → LOW（彩票/低信息价值）
            rel_low_k, rel_far_pct = 50.0, 10.0
            try:
                from engine.yaml_mini import load

                qs = (load(Path(DEFAULT_CONFIG_ROOT) / THRESHOLDS_FILE) or {}).get("quant_summary_v1") or {}
                rel_low_k = float(qs.get("notional_low_k", 50.0))
                rel_far_pct = float(qs.get("dist_far_pct", 10.0))
            except Exception:  # noqa: BLE001
                pass
            relevance = "OK"
            # 名义判据（修正版）：ΔOI×价格×100 的权利金总额 < 阈值 → 低相关性。
            # 纯名义与标的价格无关：低价股近月档不误伤；大额彩票累计不漏。
            # 彩票判据（AND，实证校准 2026-09-01）：权利金名义 <$50k 且 距现价 >10%。
            # 必须两者同时成立：近月档价格低是"标的便宜"不是彩票（不误伤低价股）；
            # 大额累计（如 10万张×$0.03=$30万）名义超阈值 → 不误杀。
            if (
                notional is not None and abs(notional) < rel_low_k * 1000.0
                and dist is not None and abs(dist) > rel_far_pct
            ):
                relevance = "LOW"
            top.append({
                "strike": c["strike"],
                "type": c["type"],
                "delta_oi": int(d),
                "last_price": c["last"],
                "notional": notional,
                "relevance": relevance,
                "distance_pct": round(dist, 1) if dist is not None else None,
                "volume": c["volume"],
                "magnitude": mag["magnitude"],
                "r1": mag.get("r1"),
                "contract_symbol": c["symbol"],
            })
        top.sort(key=lambda t: -abs(t["delta_oi"]))
        top = top[:top_n]

        # Possible Roll 候选（后台字段，不进报告/评分）：
        # 同类型、同一期限出现一正一负的大额 ΔOI → 配对为疑似 roll；
        # 行权价越接近置信越高；仅为观察假设，买开/卖开不可观测。
        roll_candidates: List[Dict[str, Any]] = []
        if has_prev:
            roll_min = float((cfg.get("highlight") or {}).get("roll_candidate_min_abs", 1000))
            by_type: Dict[str, List[Dict[str, Any]]] = {"call": [], "put": []}
            for c in crs:
                if c["oi"] is None or c["symbol"] not in prev_oi:
                    continue
                d = c["oi"] - prev_oi[c["symbol"]]
                if abs(d) < roll_min:
                    continue
                by_type[c["type"]].append({"strike": c["strike"], "delta_oi": int(d)})
            for typ in ("call", "put"):
                pos = [x for x in by_type[typ] if x["delta_oi"] > 0]
                neg = [x for x in by_type[typ] if x["delta_oi"] < 0]
                if not pos or not neg:
                    continue
                best = None
                best_gap = None
                for p in pos:
                    for n in neg:
                        gap = abs(p["strike"] - abs(n["strike"]))
                        if best_gap is None or gap < best_gap:
                            best_gap = gap
                            best = {
                                "type": typ,
                                "from_strike": abs(n["strike"]),
                                "to_strike": p["strike"],
                                "from_delta_oi": n["delta_oi"],
                                "to_delta_oi": p["delta_oi"],
                            }
                if best is not None:
                    best["confidence"] = (
                        "MEDIUM" if best_gap <= max(1.0, 0.10 * best["to_strike"]) else "LOW"
                    )
                    roll_candidates.append(best)

        # ΔOI Δ Exposure = Σ ΔOI × delta × 100（模型估算）
        delta_exposure = None
        if has_prev:
            total = 0.0
            for c in crs:
                if c["oi"] is not None and c["symbol"] in prev_oi and c["delta"] is not None:
                    total += (c["oi"] - prev_oi[c["symbol"]]) * c["delta"] * 100.0
            delta_exposure = round(total, 0)

        # Forward Activity：max(C 侧, P 侧) 的 event_magnitude；无前值 → LOW
        activity = "LOW"
        if has_prev:
            mg_c = event_magnitude(call_vol, call_oi_prev, call_oi_matched, act_t)
            mg_p = event_magnitude(put_vol, put_oi_prev, put_oi_matched, act_t)
            activity = max(mg_c["magnitude"], mg_p["magnitude"], key=lambda x: ("LOW", "MEDIUM", "HIGH").index(x))

        # L3 显著条件：Activity HIGH + 合约级 r1(ΔOI/Volume) ≥ 高分档 + 距现价 ≤ ±15% + OI 集中 Top3
        significant: List[Dict[str, Any]] = []
        r1_hi = float((act_t.get("r1_pct") or {}).get("high", 20))
        if activity == "HIGH":
            conc = sorted(crs, key=lambda c: -(c["oi"] if c["oi"] is not None else 0))[:3]
            conc_symbols = {c["symbol"] for c in conc}
            for t in top:
                if (
                    t["magnitude"] == "HIGH"
                    and t.get("relevance") != "LOW"
                    and t.get("r1") is not None
                    and t["r1"] >= r1_hi
                    and t["distance_pct"] is not None
                    and abs(t["distance_pct"]) <= l3_dist
                    and t["contract_symbol"] in conc_symbols
                ):
                    significant.append(t)

        exp_mp = _exp_max_pain(crs)
        wq = (cfg.get("wall_quality_v2") or {}) if isinstance(cfg, dict) else {}
        exp_cw = _exp_wall(crs, "call", spot, wq, ticker=ticker)
        exp_pw = _exp_wall(crs, "put", spot, wq, ticker=ticker)
        expirations.append({
            "expiration": exp,
            "dte": int(dte),
            "call_oi": round(call_oi, 0),
            "put_oi": round(put_oi, 0),
            "call_oi_prev": round(call_oi_prev, 0),
            "put_oi_prev": round(put_oi_prev, 0),
            "call_delta_oi": round(call_d, 0) if call_d is not None else None,
            "put_delta_oi": round(put_d, 0) if put_d is not None else None,
            "call_new_oi": round(call_new_oi, 0),
            "put_new_oi": round(put_new_oi, 0),
            "call_volume": round(call_vol, 0),
            "put_volume": round(put_vol, 0),
            "missing_oi_contracts": sum(1 for c in crs if c["oi"] is None),
            "has_prev": has_prev,
            "new_listing": not has_prev,
            "atm_strike": atm_strike,
            "atm_call_price": atm_call_price,
            "atm_put_price": atm_put_price,
            "atm_iv": atm_iv,
            "expmove_pct": expmove_pct,
            "activity": activity,
            "delta_exposure": delta_exposure,
            "top_delta_oi": top,
            "roll_candidates": roll_candidates,
            "significant": significant,
            "max_pain": exp_mp,
            "call_wall": exp_cw,
            "put_wall": exp_pw,
        })

    # ΔOI 口径：同源且隔 1 个交易日才允许当资金流用；
    # 跨源/缺口/同交易日重复对比 → 不出增量（N/A），只保留当前 OI 事实。
    pol = delta_policy or {}
    policy = pol.get("policy") or "same_source"
    delta_available = policy in ("same_source", "cross_source")
    confidence = pol.get("confidence") or (
        "HIGH" if policy == "same_source" else ("LOW" if policy == "cross_source" else "NONE")
    )
    for e in expirations:
        e["delta_available"] = delta_available
        e["delta_confidence"] = confidence
        if not delta_available:
            e["call_delta_oi"] = None
            e["put_delta_oi"] = None
            e["activity"] = "N/A"
            e["top_delta_oi"] = []
            e["roll_candidates"] = []
            e["significant"] = []
            e["delta_exposure"] = None
            # 基准不可用时，"新行权价"只是相对旧基准的差集，没有信息量 → 不渲染
            e["call_new_oi"] = 0
            e["put_new_oi"] = 0

    expirations.sort(key=lambda e: e["dte"])
    expirations = expirations[:n_exp]
    return {
        "schema_version": "forward_v1",
        "expirations": expirations,
        "delta_policy": {
            "policy": policy,
            "confidence": confidence,
            "gap_days": pol.get("gap_days"),
            "note": pol.get("note") or "",
        },
    }
