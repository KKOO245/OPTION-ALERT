# -*- coding: utf-8 -*-
"""0 成本方向性流量代理研究（2026-12-30）。

数据源（全部已在本地，无需付费）：
  A. D:/git/EXTERNAL DATA/IAMBDCLASS 的 SPY/QQQ/IWM 全链日频
     （2008–2025，含 bid/ask/bid_size/ask_size/last/volume/OI/IV/delta）
  输出特征（单标的-单日）：
     net_flow_ratio        : (call_ask + put_bid - put_ask - call_bid) / 报价位置可分类成交量
     put_call_vol_ratio    : Put 成交量 / Call 成交量
     vol_oi_ratio          : 总成交量 / 总 OI
     delta_vol_imbalance   : Σ(volume×delta) / 总成交量（Put delta 为负）
     put_call_oi_ratio     : Put OI / Call OI
     quote_size_imbalance  : OI 加权的 (bid_size−ask_size)/(bid_size+ask_size)
     put_iv_change_w       : Put 成交量加权的合约 IV 日变化（前一日同合约）
     call_iv_change_w      : Call 成交量加权的合约 IV 日变化
     delta_doi_imbalance   : Σ(ΔOI×delta) / 总 OI
  B. D:/git/EXTERNAL DATA/OPTION-ALERT-RAW/thetadata 的 23 标的 2023-06~2026-12 EOD 报价
     （created 报价时间、last_trade 成交时间、bid/ask 及尺寸、OHLC、volume、count）
     特征：net_flow_ratio、put_call_vol_ratio、avg_trade_size、put_avg_trade_size、
           quote_size_imbalance
  验证方式：每标的第一半时间定 20%/80% 分位阈值，第二半时间（样本外）看高/低分组
  未来 3 日收盘收益均值、跌≥2%/涨≥2% 命中率与全样本基率差；并附全样本结果。
  纪律：日频 EOD 报价位置代理 ≠ 成交时 NBBO 主动方向；所有结果只作候选/观察级，
  未经 Episode 级独立检验与聚类置信区间前不得进入方向 Gate。
"""

from __future__ import annotations

import glob
import json
import math
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from engine.eval_data import closes_for_ticker  # noqa: E402

LAMBDA_DIR = Path(r"D:\git\EXTERNAL DATA\IAMBDCLASS")
THETA_DIR = Path(r"D:\git\EXTERNAL DATA\OPTION-ALERT-RAW\thetadata")
OUT_MD = ROOT / "thesis" / "flow_proxy_report.md"
OUT_JSON = ROOT / "thesis" / "flow_proxy_report.json"

LAMBDA_TICKERS = ["SPY", "QQQ", "IWM"]
FEATURES_LAMBDA = [
    "net_flow_ratio", "put_call_vol_ratio", "vol_oi_ratio", "delta_vol_imbalance",
    "put_call_oi_ratio", "quote_size_imbalance", "put_iv_change_w", "call_iv_change_w",
    "delta_doi_imbalance",
]
FEATURES_THETA = [
    "net_flow_ratio", "put_call_vol_ratio", "avg_trade_size",
    "put_avg_trade_size", "quote_size_imbalance",
]


def _bincount(codes, weights, n):
    return np.bincount(codes, weights=weights, minlength=n).astype(float)


def _forward_returns(ticker: str):
    closes = closes_for_ticker(ROOT, ticker)
    if len(closes) < 5:
        return {}, {}
    ds = [r["date"] for r in closes]
    cs = [r["close"] for r in closes]
    idx = {d: i for i, d in enumerate(ds)}
    fwd = {}
    for i, d in enumerate(ds):
        if i + 3 < len(ds) and cs[i] > 0:
            fwd[d] = cs[i + 3] / cs[i] - 1.0
    prev_map = {ds[i]: ds[i - 1] for i in range(1, len(ds))}
    return fwd, prev_map


def _lambda_year_features(df: pd.DataFrame, prev_map: dict, date_int_to_str: dict):
    """单年 chunk → 日频特征（np.bincount 聚合）。"""
    if df.empty:
        return pd.DataFrame()
    typ = df["type"].astype(str).str.lower().str.startswith("c").to_numpy()
    vol = df["volume"].to_numpy(float)
    oi = df["open_interest"].to_numpy(float)
    bid = df["bid"].to_numpy(float)
    ask = df["ask"].to_numpy(float)
    last = df["last"].to_numpy(float)
    bs = df["bid_size"].to_numpy(float)
    asz = df["ask_size"].to_numpy(float)
    delta = df["delta"].to_numpy(float)
    iv = df["implied_volatility"].to_numpy(float)
    exp_days = (pd.to_datetime(df["expiration"]).astype("datetime64[ns]").astype("int64") // (10 ** 9 * 86400)).to_numpy()
    date_days = (pd.to_datetime(df["date"]).astype("datetime64[ns]").astype("int64") // (10 ** 9 * 86400)).to_numpy()
    strike_int = np.round(df["strike"].to_numpy(float) * 1000.0).astype(np.int64)
    key = exp_days * 10 ** 9 + strike_int * 10 + typ.astype(np.int64)

    # 同合约前一交易日 OI/IV（只认相邻交易日；跨年边界损失 1 天/年，可忽略）
    tmp = pd.DataFrame({"key": key, "date_days": date_days, "oi": oi, "iv": iv})
    tmp = tmp.sort_values(["key", "date_days"])
    g = tmp.groupby("key", sort=False)
    tmp["prev_date"] = g["date_days"].shift(1)
    tmp["prev_oi"] = g["oi"].shift(1)
    tmp["prev_iv"] = g["iv"].shift(1)
    tmp = tmp.sort_index()
    # prev_map: date_str -> prev_date_str；转成 day_int -> prev_day_int
    inv = {pd.Timestamp(k).value // (10 ** 9 * 86400): pd.Timestamp(v).value // (10 ** 9 * 86400) for k, v in prev_map.items()}
    prev_int = pd.Series(date_days).map(inv).to_numpy()
    gap_ok = (tmp["prev_date"].to_numpy() == prev_int)
    prev_oi = tmp["prev_oi"].to_numpy()
    prev_iv = tmp["prev_iv"].to_numpy()

    codes, uniques = pd.factorize(date_days, sort=True)
    n = len(uniques)
    valid_q = (vol > 0) & (bid > 0) & (ask > bid) & (last > 0)
    pos = np.clip((last - bid) / np.where(ask > bid, ask - bid, np.nan), 0.0, 1.0)
    pos = np.nan_to_num(pos, nan=0.5)
    ask_flag = valid_q & (pos >= 0.75)
    bid_flag = valid_q & (pos <= 0.25)
    call = typ
    put = ~typ
    call_ask = _bincount(codes, np.where(ask_flag & call, vol, 0.0), n)
    call_bid = _bincount(codes, np.where(bid_flag & call, vol, 0.0), n)
    put_ask = _bincount(codes, np.where(ask_flag & put, vol, 0.0), n)
    put_bid = _bincount(codes, np.where(bid_flag & put, vol, 0.0), n)
    call_vol = _bincount(codes, np.where(call, vol, 0.0), n)
    put_vol = _bincount(codes, np.where(put, vol, 0.0), n)
    total_vol = call_vol + put_vol
    call_oi = _bincount(codes, np.where(call, oi, 0.0), n)
    put_oi = _bincount(codes, np.where(put, oi, 0.0), n)
    total_oi = call_oi + put_oi
    classified = call_ask + call_bid + put_ask + put_bid
    net_flow = (call_ask + put_bid - put_ask - call_bid) / np.maximum(classified, 1.0)
    pc_vol = put_vol / np.maximum(call_vol, 1.0)
    vol_oi = total_vol / np.maximum(total_oi, 1.0)
    delta_vol = _bincount(codes, np.nan_to_num(vol * delta, nan=0.0), n)
    delta_vol_imb = delta_vol / np.maximum(total_vol, 1.0)
    pc_oi = put_oi / np.maximum(call_oi, 1.0)
    bs_f = np.nan_to_num(bs, nan=0.0)
    as_f = np.nan_to_num(asz, nan=0.0)
    denom_sz = bs_f + as_f
    qimb_w = np.where((oi > 0) & (denom_sz > 0), oi * (bs_f - as_f) / np.where(denom_sz > 0, denom_sz, 1.0), 0.0)
    qimb_oi = _bincount(codes, np.where((oi > 0) & (denom_sz > 0), oi, 0.0), n)
    qimb = _bincount(codes, qimb_w, n) / np.maximum(qimb_oi, 1.0)
    # IV 日变化（成交量加权，仅前一日同合约有效）
    ok_iv = gap_ok & np.isfinite(iv) & np.isfinite(prev_iv) & (iv > 0) & (iv < 5) & (prev_iv > 0) & (prev_iv < 5) & (vol > 0)
    d_iv = np.where(ok_iv, iv - prev_iv, 0.0)
    iv_w = np.where(ok_iv, vol, 0.0)
    put_ivchg = _bincount(codes, np.where(put, d_iv * iv_w, 0.0), n) / np.maximum(_bincount(codes, np.where(put, iv_w, 0.0), n), 1.0)
    call_ivchg = _bincount(codes, np.where(call, d_iv * iv_w, 0.0), n) / np.maximum(_bincount(codes, np.where(call, iv_w, 0.0), n), 1.0)
    # ΔOI×delta（只认相邻交易日同合约）
    ok_oi = gap_ok & np.isfinite(oi) & np.isfinite(prev_oi) & (oi >= 0) & (prev_oi >= 0) & (vol > 0)
    d_oi = np.where(ok_oi, oi - prev_oi, 0.0)
    delta_doi = _bincount(codes, np.nan_to_num(d_oi * delta, nan=0.0), n) / np.maximum(total_oi, 1.0)

    dates = [date_int_to_str.get(int(u), str(u)) for u in uniques]
    return pd.DataFrame({
        "date": dates,
        "net_flow_ratio": net_flow,
        "put_call_vol_ratio": pc_vol,
        "vol_oi_ratio": vol_oi,
        "delta_vol_imbalance": delta_vol_imb,
        "put_call_oi_ratio": pc_oi,
        "quote_size_imbalance": qimb,
        "put_iv_change_w": put_ivchg,
        "call_iv_change_w": call_ivchg,
        "delta_doi_imbalance": delta_doi,
    })


def build_lambda_features(ticker: str) -> pd.DataFrame:
    p = LAMBDA_DIR / f"{ticker}_options.parquet"
    if not p.exists():
        return pd.DataFrame()
    clos = closes_for_ticker(ROOT, ticker)
    dates = [r["date"] for r in clos]
    date_int_to_str = {pd.Timestamp(d).value // (10 ** 9 * 86400): d for d in dates}
    fwd, prev_map = _forward_returns(ticker)
    d = pd.read_parquet(p, columns=["date"])
    years = sorted(d["date"].dt.year.unique())
    del d
    out = []
    cols = ["date", "expiration", "strike", "type", "volume", "open_interest",
            "bid", "ask", "last", "bid_size", "ask_size", "delta", "implied_volatility"]
    for y in years:
        df = pd.read_parquet(
            p, columns=cols,
            filters=[("date", ">=", pd.Timestamp(f"{y}-01-01")), ("date", "<", pd.Timestamp(f"{y + 1}-01-01"))],
        )
        if df.empty:
            continue
        f = _lambda_year_features(df, prev_map, date_int_to_str)
        if not f.empty:
            out.append(f)
    if not out:
        return pd.DataFrame()
    feat = pd.concat(out, ignore_index=True)
    feat["ret3"] = feat["date"].map(fwd)
    feat["ticker"] = ticker
    return feat.dropna(subset=["ret3"])


def build_theta_features(ticker: str) -> pd.DataFrame:
    files = sorted(glob.glob(str(THETA_DIR / ticker / "*.parquet")))
    if not files:
        return pd.DataFrame()
    fwd, _ = _forward_returns(ticker)
    rows = []
    for fp in files:
        try:
            df = pd.read_parquet(fp, columns=[
                "created", "last_trade", "close", "volume", "count", "bid", "ask",
                "bid_size", "ask_size", "right",
            ])
        except Exception:
            continue
        if df.empty:
            continue
        # 字符串切片比 to_datetime 快很多（created 形如 2025-01-02 17:15:03.204-05:00）
        date_s = df["created"].astype(str).str.slice(0, 10)
        last_s = df["last_trade"].astype(str).str.slice(0, 10)
        vol = df["volume"].to_numpy(dtype=float, na_value=0.0)
        cnt = df["count"].to_numpy(dtype=float, na_value=0.0)
        px = df["close"].to_numpy(dtype=float, na_value=0.0)
        bid = df["bid"].to_numpy(dtype=float, na_value=0.0)
        ask = df["ask"].to_numpy(dtype=float, na_value=0.0)
        bs = df["bid_size"].to_numpy(dtype=float, na_value=0.0)
        asz = df["ask_size"].to_numpy(dtype=float, na_value=0.0)
        right = df["right"].astype(str).str.upper().str.startswith("C").to_numpy()
        same_day = (date_s == last_s).to_numpy()
        valid_q = (vol > 0) & (px > 0) & (bid > 0) & (ask > bid) & same_day
        pos = np.clip((px - bid) / np.where(ask > bid, ask - bid, np.nan), 0.0, 1.0)
        pos = np.nan_to_num(pos, nan=0.5)
        ask_flag = valid_q & (pos >= 0.75)
        bid_flag = valid_q & (pos <= 0.25)
        codes, uniques = pd.factorize(date_s.to_numpy(), sort=True)
        n = len(uniques)
        call = right
        put = ~right
        call_ask = _bincount(codes, np.where(ask_flag & call, vol, 0.0), n)
        call_bid = _bincount(codes, np.where(bid_flag & call, vol, 0.0), n)
        put_ask = _bincount(codes, np.where(ask_flag & put, vol, 0.0), n)
        put_bid = _bincount(codes, np.where(bid_flag & put, vol, 0.0), n)
        call_vol = _bincount(codes, np.where(call, vol, 0.0), n)
        put_vol = _bincount(codes, np.where(put, vol, 0.0), n)
        call_cnt = _bincount(codes, np.where(call, cnt, 0.0), n)
        put_cnt = _bincount(codes, np.where(put, cnt, 0.0), n)
        classified = call_ask + call_bid + put_ask + put_bid
        denom_sz = bs + asz
        qimb_w = np.where((vol > 0) & (denom_sz > 0), vol * (bs - asz) / np.where(denom_sz > 0, denom_sz, 1.0), 0.0)
        qimb_v = _bincount(codes, np.where((vol > 0) & (denom_sz > 0), vol, 0.0), n)
        qimb_daily = _bincount(codes, qimb_w, n)
        for i, day in enumerate(uniques):
            rows.append({
                "date": str(day),
                "net_flow_ratio": (call_ask[i] + put_bid[i] - put_ask[i] - call_bid[i]) / max(classified[i], 1.0),
                "put_call_vol_ratio": put_vol[i] / max(call_vol[i], 1.0),
                "avg_trade_size": (call_vol[i] + put_vol[i]) / max(call_cnt[i] + put_cnt[i], 1.0),
                "put_avg_trade_size": put_vol[i] / max(put_cnt[i], 1.0),
                "quote_size_imbalance": qimb_daily[i] / max(qimb_v[i], 1.0),
            })
    if not rows:
        return pd.DataFrame()
    feat = pd.DataFrame(rows)
    feat = feat.groupby("date", as_index=False).mean(numeric_only=True)
    feat["ret3"] = feat["date"].map(fwd)
    feat["ticker"] = ticker
    return feat.dropna(subset=["ret3"])


def _eval_features(df: pd.DataFrame, features: list, label: str):
    """按标的时序切两半：前半定 20/80 分位，后半作为样本外。"""
    df = df.copy()
    df["date"] = df["date"].astype(str)
    summary = {}
    pooled_by_split = {"train": {}, "test": {}, "all": {}}
    for f in features:
        per_ticker_rows = []
        for tk, g in df.groupby("ticker"):
            g = g.sort_values("date").dropna(subset=[f, "ret3"])
            if len(g) < 200:
                continue
            mid = len(g) // 2
            train = g.iloc[:mid]
            q20, q80 = np.quantile(train[f], [0.2, 0.8])
            g = g.assign(split=np.where(np.arange(len(g)) < mid, "train", "test"))
            g["bucket"] = np.where(g[f] >= q80, "high", np.where(g[f] <= q20, "low", "mid"))
            g["ticker"] = tk
            per_ticker_rows.append((tk, len(g), float(q20), float(q80), g))
        if not per_ticker_rows:
            continue
        res = {"features": f}
        for split in ("train", "test", "all"):
            sub = pd.concat([g[g["split"] == split] if split != "all" else g for _, _, _, _, g in per_ticker_rows])
            allr = sub["ret3"]
            out = {
                "all_n": int(len(sub)),
                "all_mean_ret3_pct": float(allr.mean() * 100.0),
                "all_hit_down_pct": float((allr <= -0.02).mean() * 100.0),
                "all_hit_up_pct": float((allr >= 0.02).mean() * 100.0),
            }
            for b in ("high", "low"):
                s = sub[sub["bucket"] == b]["ret3"]
                out[f"{b}_n"] = int(len(s))
                out[f"{b}_mean_ret3_pct"] = float(s.mean() * 100.0) if len(s) else None
                out[f"{b}_hit_down_pct"] = float((s <= -0.02).mean() * 100.0) if len(s) else None
                out[f"{b}_hit_up_pct"] = float((s >= 0.02).mean() * 100.0) if len(s) else None
            if out["high_mean_ret3_pct"] is not None and out["low_mean_ret3_pct"] is not None:
                out["high_minus_low_mean_pct"] = out["high_mean_ret3_pct"] - out["low_mean_ret3_pct"]
            if out["high_hit_down_pct"] is not None and out["low_hit_down_pct"] is not None:
                out["high_minus_low_hit_down_pp"] = out["high_hit_down_pct"] - out["low_hit_down_pct"]
            out["high_minus_all_hit_down_pp"] = (
                out["high_hit_down_pct"] - out["all_hit_down_pct"] if out["high_hit_down_pct"] is not None else None
            )
            out["low_minus_all_hit_down_pp"] = (
                out["low_hit_down_pct"] - out["all_hit_down_pct"] if out["low_hit_down_pct"] is not None else None
            )
            res[split] = out
        res["n_tickers"] = len(per_ticker_rows)
        summary[f] = res
    return {"label": label, "summary": summary}


def _fmt_pct(x):
    return "N/A" if x is None else f"{x:+.2f}%"


def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", choices=["lambda", "theta", "all"], default="all")
    ap.add_argument("--tickers", nargs="*", help="限制 ticker（调试用）")
    args = ap.parse_args()
    report = {"lambda": None, "theta": None}
    md = ["# 免费方向性流量代理研究报告", "",
          "> 数据：本地 IAMBDCLASS 全链（SPY/QQQ/IWM，2008–2025）与 ThetaData 原始 EOD 报价（23 标的，2023-06~2026-12）",
          "> 口径：日频报价位置代理（last 相对 bid/ask 位置）+ 成交量/OI/ΔOI×delta/IV 日变化/挂单尺寸失衡。",
          "> 纪律：代理 ≠ 成交时 NBBO 主动方向；以下结果均为候选/观察级，未做 Episode 独立性与聚类置信区间，不构成信号。", ""]

    if args.only in ("lambda", "all"):
        tks = args.tickers or LAMBDA_TICKERS
        frames = []
        for t in tks:
            f = build_lambda_features(t)
            print(f"[lambda] {t}: {len(f)} 天特征", flush=True)
            if not f.empty:
                frames.append(f)
        if frames:
            big = pd.concat(frames, ignore_index=True)
            res = _eval_features(big, FEATURES_LAMBDA, "IAMBDCLASS SPY/QQQ/IWM 2008–2025")
            report["lambda"] = res
            md += ["## A. IAMBDCLASS 三只 ETF（2008–2025）", ""]
            md += _md_table(res["summary"], FEATURES_LAMBDA)
            md += [""]

    if args.only in ("theta", "all"):
        tks = args.tickers or sorted(p.name for p in THETA_DIR.iterdir() if p.is_dir())
        frames = []
        try:
            from concurrent.futures import ProcessPoolExecutor

            with ProcessPoolExecutor(max_workers=4) as ex:
                results = list(ex.map(build_theta_features, tks))
            for i, (t, f) in enumerate(zip(tks, results)):
                print(f"[theta] {i+1}/{len(tks)} {t}: {len(f)} 天特征", flush=True)
                if not f.empty:
                    frames.append(f)
        except Exception as e:  # noqa: BLE001
            print(f"[theta] 并行失败，退回串行: {e}", flush=True)
            for i, t in enumerate(tks):
                f = build_theta_features(t)
                print(f"[theta] {i+1}/{len(tks)} {t}: {len(f)} 天特征", flush=True)
                if not f.empty:
                    frames.append(f)
        if frames:
            big = pd.concat(frames, ignore_index=True)
            res = _eval_features(big, FEATURES_THETA, "ThetaData 23 标的 2023-06~2026-12")
            report["theta"] = res
            md += ["## B. ThetaData 23 标的 EOD 报价（2023-06~2026-12）", ""]
            md += _md_table(res["summary"], FEATURES_THETA)
            md += [""]

    md += ["## 读表说明", "",
           "- 每个特征按标的前半段样本定 20%/80% 分位阈值，`test` 为后半段样本外结果；`all` 为全样本参考。",
           "- `high` = 特征高分组（≥80 分位），`low` = 低分组（≤20 分位）。",
           "- 关注：`test` 中 high/low 的 `收益均值` 与 `跌≥2%命中率` 是否相对全样本基率稳定分化；若正负号与 train 一致且幅度合理才进入下一步 Episode 级检验。",
           "- 样本为日频、3 日收益窗口重叠，命中率差异未做聚类校正，不能直接当统计显著结论。"]
    OUT_MD.write_text("\n".join(md) + "\n", encoding="utf-8")
    OUT_JSON.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"写入 {OUT_MD} / {OUT_JSON}")


def _md_table(summary, features):
    lines = [
        "| 特征 | 分组 | split | n | 3日均值% | 跌≥2%命中% | 涨≥2%命中% | 相对全样本跌命中pp |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for f in features:
        r = summary.get(f)
        if not r:
            continue
        for b in ("high", "low"):
            for split in ("test", "train"):
                o = r[split]
                n = o.get(f"{b}_n", 0)
                if not n:
                    continue
                hd = o.get(f"{b}_hit_down_pct")
                hu = o.get(f"{b}_hit_up_pct")
                mr = o.get(f"{b}_mean_ret3_pct")
                ref = (hd - o["all_hit_down_pct"]) if hd is not None else None
                lines.append(
                    "| {} | {} | {} | {} | {} | {} | {} | {} |".format(
                        f, b, split, n, _fmt_pct(mr),
                        "N/A" if hd is None else f"{hd:.1f}",
                        "N/A" if hu is None else f"{hu:.1f}",
                        "N/A" if ref is None else f"{ref:+.1f}",
                    )
                )
    base = next((r for r in summary.values() if r), None)
    if base:
        o = base["test"]
        lines.append("")
        lines.append(
            "（test 全样本基率：跌≥2% {:.1f}% ｜ 涨≥2% {:.1f}% ｜ 3日均值 {} ｜ n={}）".format(
                o["all_hit_down_pct"], o["all_hit_up_pct"], _fmt_pct(o["all_mean_ret3_pct"]), o["all_n"]
            )
        )
    return lines


if __name__ == "__main__":
    main()
