#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Forward ΔOI 补算（backfill）：用链存档重算某个交易日的 Forward Expiration Structure。

用途：当日报告因数据源冻结/基线判定问题没有输出 ΔOI（整块 N/A），而链存档本身齐全时，
用"上一交易日链 → 当日链"重算出当时的增量。

纪律（重要）：
  - **只读链存档，只写新文件**：绝不修改已发送的报告、已入库的快照、以及 OI 环比基线；
  - 输出一律带 `backfill` 标记与所依据的两份存档日期，禁止与当日实时输出混用或混入回测样本；
  - OI 一天只发布一次（美东约 21:05），下午跑的报告里当天的 OI 其实尚未发布。所以补算得到的是
    "上一次已发布 OI → 当日可见的最新已发布 OI"的**一个完整交易日变化**，不是日内资金流。

用法：
  python scripts/backfill_forward.py --date 2026-12-08
  python scripts/backfill_forward.py --date 2026-12-08 --prev 2026-12-07 --tickers SPY,QQQ
  python scripts/backfill_forward.py --date 2026-12-08 --json

输出：
  data/reports/<date>_backfill_forward.md     （补算段落）
  data/reports/<date>_backfill_forward.json   （--json 时额外输出结构化结果）
"""

from __future__ import annotations

import argparse
import datetime
import gzip
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "src"))

CHAIN_DIR = ROOT / "data" / "chain_history"
REPORT_DIR = ROOT / "data" / "reports"
DAILY_DIR = ROOT / "analytics" / "daily"

POLICY_TXT = {
    "same_source": "同源日环比（HIGH）",
    "cross_source": "跨源衔接（LOW，仅参考）",
    "gap": "缺口，不出数",
    "same_day": "同日重复，不出数",
    "non_trading_day": "非交易日，不出数",
    "no_baseline": "无基线，不出数",
    "recovery": "恢复首日，不出数",
}


def _archive_dates(ticker):
    d = CHAIN_DIR / ticker
    if not d.is_dir():
        return []
    return sorted(p.name[:10] for p in d.glob("*.csv.gz"))


def _load_archive(ticker, date):
    path = CHAIN_DIR / ticker / f"{date}.csv.gz"
    if not path.exists():
        return None
    import pandas as pd

    try:
        return pd.read_csv(path)
    except Exception as e:  # noqa: BLE001
        print(f"[警告] {ticker} {date} 存档读取失败: {e}")
        return None


def _source_of(df):
    if df is None or "data_source" not in df.columns:
        return "cboe", False
    vals = df["data_source"].dropna().unique()
    if not len(vals):
        return "cboe", False
    return str(vals[0]).lower(), True


def _to_contracts(df):
    out = []
    for r in df.itertuples(index=False):
        out.append({
            "contract_symbol": getattr(r, "contractSymbol", None),
            "expiration": getattr(r, "expiration", None),
            "type": getattr(r, "right", None),
            "strike": getattr(r, "strike", None),
            "last": getattr(r, "last", None),
            "volume": getattr(r, "volume", 0),
            "open_interest": getattr(r, "openInterest", 0),
            "iv": getattr(r, "iv", None),
            "delta": getattr(r, "delta", None),
        })
    return out


def _to_prev(df):
    return [{
        "contractSymbol": getattr(r, "contractSymbol", None),
        "openInterest": getattr(r, "openInterest", 0),
        "volume": getattr(r, "volume", 0),
    } for r in df.itertuples(index=False)]


def _spot_from_snapshot(ticker, date):
    """从当日快照 JSON 取现价；缺失返回 None（ΔOI 不依赖现价）。"""
    for sess in ("evening", "morning"):
        p = DAILY_DIR / date / f"{ticker}_{sess}.json"
        if p.exists():
            try:
                with open(p, encoding="utf-8") as f:
                    d = json.load(f)
                v = d.get("spot") or d.get("price")
                if v:
                    return float(v)
            except Exception:  # noqa: BLE001
                pass
    return None


def _label(src):
    """来源展示名：CBOE / YAHOO。"""
    from src.source_switch import source_label

    return source_label(src)


def _fmt_k(v, signed=True):
    if v is None:
        return "N/A"
    a = abs(float(v))
    if a >= 100:
        sign = "+" if signed and float(v) >= 0 else ""
        return f"{sign}{float(v) / 1000.0:.1f}k"
    sign = "+" if signed and float(v) >= 0 else ""
    return f"{sign}{float(v):.0f}"


def backfill_one(ticker, date, prev_date, spot=None):
    from src import source_switch
    from src.forward_structure import build_forward_structure

    today_df = _load_archive(ticker, date)
    prev_df = _load_archive(ticker, prev_date)
    if today_df is None or prev_df is None or not len(today_df) or not len(prev_df):
        return None

    today_src, has_src_today = _source_of(today_df)
    prev_src, has_src_prev = _source_of(prev_df)
    pol = source_switch.classify_baseline(
        {"date": prev_date, "data_source": prev_src},
        date, today_src, fresh_streak=99, just_recovered=False,
    )
    fwd = build_forward_structure(
        _to_contracts(today_df), _to_prev(prev_df), spot,
        as_of_date=datetime.date.fromisoformat(date),
        ticker=ticker, delta_policy=pol,
    )
    return {
        "ticker": ticker,
        "date": date,
        "prev_date": prev_date,
        "prev_source": prev_src,
        "today_source": today_src,
        "source_is_tagged": bool(has_src_today and has_src_prev),
        "policy": pol,
        "expirations": fwd.get("expirations") or [],
    }


def render_md(rows, date, prev_dates, generated_at):
    lines = [
        f"# Forward ΔOI 补算（backfill） — {date}",
        "",
        f"- 生成时间：{generated_at}",
        "- 标记：**backfill（事后补算）** —— 与当日实时输出不是同一性质，不得混入回测样本",
        "- 依据：`data/chain_history/<ticker>/<上一交易日>.csv.gz`（基线） → "
        "`data/chain_history/<ticker>/" + date + ".csv.gz`（当日链）",
        "- 口径说明：OI 一天只发布一次（美东约 21:05）。补算得到的是"
        "「上一次已发布 OI → 当日可见的最新已发布 OI」的完整交易日变化，不是日内资金流。",
        "",
        f"| 标的 | 基线日 | 来源 | 口径 | 置信度 |",
        "|---|---|---|---|---|",
    ]
    for r in rows:
        pol = r["policy"]
        lines.append(
            f"| {r['ticker']} | {r['prev_date']} | "
            f"{_label(r['prev_source'])} → {_label(r['today_source'])} | "
            f"{POLICY_TXT.get(pol.get('policy'), pol.get('policy'))} | "
            f"{pol.get('confidence')} |"
        )
    lines.append("")

    for r in rows:
        pol = r["policy"]
        lines.append(f"## {r['ticker']}---{_label(r['today_source'])}  "
                     f"（{POLICY_TXT.get(pol.get('policy'), pol.get('policy'))}）")
        if not pol.get("note") == "同源、隔 1 个交易日":
            lines.append(f"※ {pol.get('note') or ''}")
        for e in r["expirations"]:
            lines.append(
                f"{e['expiration'][5:]}  C {_fmt_k(e.get('call_delta_oi'))} / "
                f"P {_fmt_k(e.get('put_delta_oi'))} ｜ Activity {e.get('activity')} ｜ "
                f"{e.get('dte', '?')}D"
            )
        lines.append("")
    lines.append("⚠️ 以上为事后补算，仅用于核对当日数据是否齐全；不代表当日推送的实际内容。")
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser(description="Forward ΔOI 补算（防篡改：只写新文件）")
    ap.add_argument("--date", help="补齐哪一天（YYYY-MM-DD），默认取链存档中最新可用的日期")
    ap.add_argument("--prev", help="显式指定基线日；默认取该标的 < date 的最近一份存档")
    ap.add_argument("--tickers", help="逗号分隔；默认取 chain_history 下全部标的")
    ap.add_argument("--out", help="输出 md 路径；默认 data/reports/<date>_backfill_forward.md")
    ap.add_argument("--json", action="store_true", help="额外输出结构化 JSON")
    args = ap.parse_args()

    if args.tickers:
        tickers = [t.strip().upper() for t in args.tickers.split(",") if t.strip()]
    else:
        tickers = sorted(p.name for p in CHAIN_DIR.iterdir() if p.is_dir()) if CHAIN_DIR.is_dir() else []

    if not tickers:
        print("chain_history 下没有任何标的存档，退出。")
        return 1

    date = args.date
    if not date:
        dated = {}
        for t in tickers:
            ds = _archive_dates(t)
            if ds:
                dated[t] = ds[-1]
        if not dated:
            print("找不到任何链存档，退出。")
            return 1
        date = max(dated.values())
    try:
        datetime.date.fromisoformat(date)
    except ValueError:
        print(f"--date 格式不对: {date}")
        return 1

    rows = []
    prev_dates = set()
    skipped = []
    for t in tickers:
        dates = _archive_dates(t)
        prev_date = args.prev
        if not prev_date:
            earlier = [d for d in dates if d < date]
            if not earlier:
                skipped.append(f"{t}(无更早存档)")
                continue
            prev_date = earlier[-1]
        if date not in dates:
            skipped.append(f"{t}(当日无存档)")
            continue
        spot = _spot_from_snapshot(t, date)
        r = backfill_one(t, date, prev_date, spot=spot)
        if r is None:
            skipped.append(f"{t}(存档为空/读取失败)")
            continue
        rows.append(r)
        prev_dates.add(prev_date)

    if not rows:
        print("没有可补算的标的。跳过的原因：" + "，".join(skipped))
        return 1

    out = Path(args.out) if args.out else REPORT_DIR / f"{date}_backfill_forward.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    generated_at = datetime.datetime.now().isoformat(timespec="seconds")
    out.write_text(render_md(rows, date, sorted(prev_dates), generated_at), encoding="utf-8")
    print(f"[backfill] 已写出 {out}（{len(rows)} 个标的）")
    if skipped:
        print("[backfill] 跳过：" + "，".join(skipped))

    if args.json:
        jout = out.with_suffix(".json")
        payload = {
            "backfill": True,
            "date": date,
            "prev_dates": sorted(prev_dates),
            "generated_at": generated_at,
            "note": "事后补算，非当日实时输出；OI 为按交易日发布的口径",
            "tickers": rows,
        }
        jout.write_text(json.dumps(payload, ensure_ascii=False, indent=1, default=str),
                        encoding="utf-8")
        print(f"[backfill] 已写出 {jout}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
