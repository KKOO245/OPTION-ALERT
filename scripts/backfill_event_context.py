# -*- coding: utf-8 -*-
"""为历史事件补齐免费市场上下文特征（派生文件，不改不可变事件本体）。

输出：thesis/event_context_features.jsonl
每条：event_id, ticker, setup_id, created_at, as_of（使用的数据截止日）, 以及
spy_return / qqq_return / sector_relative(1D/5D/20D 多窗口) / sector_relative_pp /
sector_mapping_status / sector_etf / sector_return / ticker_return /
vix / vix9d / vix3m / vix6m / vix_term_ratio_3m / vix_term_structure /
vix_term_percentile_1y / vvix / skew_index / us10y / us5y / us3m / dxy / dxy_return_1d。

时间纪律：早报（本地 <16:00）用上一交易日及之前的收盘数据（as_of=前一交易日），
晚报（>=16:00）用当日收盘数据（as_of=当日）。只读本地 closes + context_history 缓存。
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from engine.eval_data import closes_for_ticker  # noqa: E402
from engine.thesis_logger import EventStore  # noqa: E402
from src.market_context import build_market_context  # noqa: E402

FIELDS = [
    "spy_return", "qqq_return", "sector_relative", "sector_relative_pp",
    "sector_relative_5d", "sector_relative_5d_pp",
    "sector_relative_20d", "sector_relative_20d_pp",
    "sector_mapping_status", "sector_etf", "sector_return", "ticker_return",
    "vix", "vix_return_1d", "vix9d", "vix3m", "vix6m",
    "vix_term_ratio_3m", "vix_term_structure",
    "vix_term_percentile_1y", "vix_percentile_1y",
    "vvix", "vvix_percentile_1y",
    "skew_index", "skew_percentile_1y", "us10y", "us5y", "us3m", "dxy", "dxy_return_1d",
]


def main() -> int:
    root = Path(".")
    store = EventStore(root)
    model = store.read_model()
    events = model["events"]
    cal = [r["date"] for r in closes_for_ticker(root, "SPY")]
    cal_set = set(cal)
    out_path = root / "thesis" / "event_context_features.jsonl"
    n_ok = 0
    with out_path.open("w", encoding="utf-8", newline="\n") as f:
        for i, e in enumerate(events):
            anchor = str(e.get("created_at") or "")[:10]
            try:
                hour = int(str(e.get("created_at"))[11:13])
            except (TypeError, ValueError):
                hour = 10
            # as_of：早报用 anchor 之前最近交易日；晚报沿用 anchor（若 anchor 非交易日则向前取）
            if hour < 16 and anchor in cal_set:
                idx = cal.index(anchor)
                as_of = cal[idx - 1] if idx > 0 else None
            elif anchor in cal_set:
                as_of = anchor
            else:
                prev = [d for d in cal if d < anchor]
                as_of = prev[-1] if prev else None
            ctx = build_market_context(
                e.get("ticker", ""), root, as_of=as_of, allow_network=(i == 0)
            )
            rec = {
                "event_id": e.get("event_id"),
                "ticker": e.get("ticker"),
                "setup_id": e.get("setup_id"),
                "created_at": e.get("created_at"),
                "as_of": ctx.get("context_as_of") or as_of,
            }
            for k in FIELDS:
                rec[k] = ctx.get(k)
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
            if rec.get("spy_return") is not None:
                n_ok += 1
    print(f"写入 {len(events)} 条事件上下文 → {out_path}（spy_return 非空 {n_ok} 条）")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
