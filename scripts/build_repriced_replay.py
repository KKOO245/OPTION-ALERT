# -*- coding: utf-8 -*-
"""重建与实盘同口径的 GEX/Flip 长历史回放（SPY/QQQ，2008–2025）。

背景：
  - 旧 replay_episodes_v1 的 gamma 层用 lambdaclass 原始 gamma + `_find_flip`（最低行权价
    首个过零点），与实盘 regime_map 的“全链重定价 BS gamma + 符号解析最近过零点”不同；
    负 Gamma 日在旧回放里几乎从不出现 spot<flip，导致 Setup A 的 below_flip 分支无法做长历史验证。
  - 本脚本按 engine/regime_map.py 的同一口径（sticky-strike BS 重定价、网格 85%–115%、
    步长 0.25%、round(net,2)、符号解析 primary flip）对 D:/git/EXTERNAL DATA/IAMBDCLASS
    的 SPY/QQQ 期权 parquet 逐日重算，输出 thesis/replay_repriced_v1.jsonl。

口径边界：
  - q=0、BS 欧式近似、IV 只保留 0<iv<3（过滤明显坏值；实盘 CBOE 链路本身有 IV 有效性过滤）。
  - spot 用 data/closes 当日收盘（与旧回放 gamma 层一致）；outcome 同旧回放。
"""

from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from engine.eval_data import closes_for_ticker  # noqa: E402
from engine.regime_map import _zero_crossings, RISK_FREE_RATE  # noqa: E402

LAMBDA_DIR = Path(r"D:\git\EXTERNAL DATA\IAMBDCLASS")
OUT_DEFAULT = ROOT / "thesis" / "replay_repriced_v1.jsonl"


def _outcome(closes, idx):
    n = len(closes)
    if idx + 3 >= n:
        return None
    c0 = closes[idx]["close"]
    if not c0 or c0 <= 0:
        return None
    out = {}
    for h in (1, 3, 5):
        j = idx + h
        if j < n:
            out[f"ret_{h}d"] = round(closes[j]["close"] / c0 - 1.0, 6)
    return out


def _repriced_day_features(g: pd.DataFrame, spot: float, day: pd.Timestamp):
    """单日全链 → 重定价 net_gex 网格 / flip_levels / primary_flip / walls。"""
    g = g[(g["open_interest"] > 0) & (g["implied_volatility"] > 0) & (g["implied_volatility"] < 3)]
    if g.empty:
        return None
    typ = g["type"].astype(str).str.lower().to_numpy()
    valid = np.isin(typ, ["call", "put"])
    g = g[valid]
    if g.empty:
        return None
    typ = typ[valid]
    K = g["strike"].to_numpy(float)
    oi = g["open_interest"].to_numpy(float)
    iv = g["implied_volatility"].to_numpy(float)
    exp = pd.to_datetime(g["expiration"]).to_numpy("datetime64[D]")
    dte = (exp - np.datetime64(day.date(), "D")).astype("timedelta64[D]").astype(float)
    dte = np.maximum(1.0, dte)
    T = dte / 365.0
    sign = np.where(typ == "call", 1.0, -1.0)
    good = (K > 0) & np.isfinite(K) & np.isfinite(iv) & (iv > 0) & np.isfinite(oi) & (oi > 0)
    K, oi, iv, T, sign = K[good], oi[good], iv[good], T[good], sign[good]
    if len(K) == 0:
        return None
    spots = []
    s = spot * 0.85
    while s <= spot * 1.15 + 1e-9:
        spots.append(round(s, 4))
        s += spot * 0.0025
    spots_arr = np.asarray(spots, dtype=float)
    # S * BS_gamma(S,K,T,iv) = phi(d1)/(iv*sqrt(T))，S 在乘积中约掉
    sqt = np.sqrt(T)[:, None]
    ivm = iv[:, None]
    lnS_K = np.log(spots_arr[None, :] / K[:, None])
    d1 = (lnS_K + (RISK_FREE_RATE + 0.5 * ivm * ivm) * T[:, None]) / (ivm * sqt)
    w = sign * oi * 100.0 / (iv * np.sqrt(2.0 * np.pi * T))
    net = (w[:, None] * np.exp(-0.5 * d1 * d1)).sum(axis=0)
    net = np.round(net, 2)
    net_by_spot = [{"spot": float(sp), "net_gex": float(v)} for sp, v in zip(spots, net)]
    flips = _zero_crossings(net_by_spot)
    current = next((p for p in net_by_spot if p["spot"] == round(spot, 4)), None)
    current_net = current["net_gex"] if current is not None else None
    primary_flip = None
    if flips and current_net is not None:
        if current_net > 0:
            below = [f for f in flips if f < spot]
            primary_flip = max(below) if below else None
        elif current_net < 0:
            above = [f for f in flips if f > spot]
            primary_flip = min(above) if above else None
    # 简化 walls（与旧 replay gamma 层一致：最大 OI 行权价）
    call_wall = put_wall = None
    try:
        is_call = sign > 0
        c_oi = pd.Series(oi[is_call]).groupby(K[is_call]).sum()
        p_oi = pd.Series(oi[~is_call]).groupby(K[~is_call]).sum()
        if not c_oi.empty:
            call_wall = float(c_oi.idxmax())
        if not p_oi.empty:
            put_wall = float(p_oi.idxmax())
    except Exception:  # noqa: BLE001
        pass
    return {
        "net_gex": round(float(net.sum()), 0),
        "net_gex_at_spot": current_net,
        "flip_levels": flips,
        "primary_flip": round(primary_flip, 4) if primary_flip is not None else None,
        "call_wall": call_wall,
        "put_wall": put_wall,
        "spot_zone": "NEGATIVE" if (current_net or 0) < 0 else ("POSITIVE" if (current_net or 0) > 0 else "ZERO"),
    }


def build_ticker(ticker: str, out_lines: list):
    parquet = LAMBDA_DIR / f"{ticker}_options.parquet"
    if not parquet.exists():
        print(f"[skip] {ticker}: 无 {parquet}")
        return 0
    closes = closes_for_ticker(ROOT, ticker)
    if not closes:
        print(f"[skip] {ticker}: 无 closes")
        return 0
    cdates = [r["date"] for r in closes]
    close_idx = {d: i for i, d in enumerate(cdates)}
    df = pd.read_parquet(parquet, columns=[
        "date", "expiration", "strike", "type", "open_interest", "implied_volatility",
    ])
    df["date"] = pd.to_datetime(df["date"])
    n_rows = 0
    for day, grp in df.groupby("date", sort=True):
        d = day.strftime("%Y-%m-%d")
        if d not in close_idx:
            continue
        idx = close_idx[d]
        oc = _outcome(closes, idx)
        if oc is None:
            continue
        spot = float(closes[idx]["close"])
        feat = _repriced_day_features(grp, spot, day)
        if feat is None:
            continue
        cond = [f"GAMMA_{'NEGATIVE' if (feat['net_gex_at_spot'] or 0) < 0 else 'POSITIVE'}"]
        if feat["primary_flip"] is not None:
            cond.append("BELOW_PRIMARY_FLIP" if spot < feat["primary_flip"] else "ABOVE_PRIMARY_FLIP")
        out_lines.append({
            "schema_version": "replay_v1",
            "ticker": ticker,
            "date": d,
            "layer": "gamma_repriced",
            "conditions": cond,
            "inputs": {
                "spot": round(spot, 2),
                "net_gex": feat["net_gex"],
                "net_gex_at_spot": feat["net_gex_at_spot"],
                "flip_levels": feat["flip_levels"],
                "primary_flip": feat["primary_flip"],
                "call_wall": feat["call_wall"],
                "put_wall": feat["put_wall"],
                "spot_zone": feat["spot_zone"],
            },
            "outcome": oc,
        })
        n_rows += 1
    print(f"[ok] {ticker}: {n_rows} 行")
    return n_rows


def main():
    out = OUT_DEFAULT
    for i, a in enumerate(sys.argv):
        if a == "--out" and i + 1 < len(sys.argv):
            out = Path(sys.argv[i + 1])
    tickers = ["SPY", "QQQ"]
    if "--tickers" in sys.argv:
        j = sys.argv.index("--tickers")
        tickers = [x.upper() for x in sys.argv[j + 1:] if not x.startswith("--")]
    lines = []
    for t in tickers:
        build_ticker(t, lines)
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", encoding="utf-8", newline="\n") as f:
        for r in lines:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(f"写入 {len(lines)} 行 → {out}")


if __name__ == "__main__":
    main()
