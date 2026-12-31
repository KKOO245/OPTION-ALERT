# -*- coding: utf-8 -*-
import csv
import os
import tempfile
from pathlib import Path

from engine.snapshot_builder import _build_context
from src import storage
from src.market_context import build_market_context


def _write_csv(path: Path, header, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        for r in rows:
            w.writerow(r)


def test_chain_history_keeps_morning_and_evening_copies():
    old = storage.CHAIN_HISTORY_DIR
    with tempfile.TemporaryDirectory() as tmp:
        try:
            storage.CHAIN_HISTORY_DIR = str(Path(tmp) / "chain_history")
            contract = {
                "contractSymbol": "SPY261231C00700000", "strike": 700.0,
                "expiration": "2026-12-31", "right": "call", "openInterest": 10,
                "volume": 5, "bid": 1.0, "ask": 1.2, "last": 1.1, "mid": 1.1,
                "iv": 0.2, "delta": 0.5, "gamma": 0.01, "theta": -0.01,
                "vega": 0.05, "rho": 0.01, "dte": 1,
            }
            storage.append_chain_history("SPY", [contract], date="2026-12-30", session="早报")
            storage.append_chain_history("SPY", [dict(contract, volume=9)], date="2026-12-30", session="晚报")
            base = Path(storage.CHAIN_HISTORY_DIR) / "SPY" / "2026-12-30.csv.gz"
            am = Path(storage.CHAIN_HISTORY_DIR) / "SPY" / "sessions" / "2026-12-30_morning.csv.gz"
            pm = Path(storage.CHAIN_HISTORY_DIR) / "SPY" / "sessions" / "2026-12-30_evening.csv.gz"
            assert base.exists() and am.exists() and pm.exists()
            import pandas as pd

            assert int(pd.read_csv(am)["volume"].iloc[0]) == 5
            assert int(pd.read_csv(pm)["volume"].iloc[0]) == 9
            assert int(pd.read_csv(base)["volume"].iloc[0]) == 9  # 主文件仍为最后一次
            assert "captured_at" in pd.read_csv(am).columns
            assert "session" in pd.read_csv(am).columns
        finally:
            storage.CHAIN_HISTORY_DIR = old


def test_market_context_free_fields_offline():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _write_csv(root / "data" / "closes" / "SPY.csv",
                   ["date", "open", "high", "low", "close", "adj_close", "volume"],
                   [["2026-12-29", 100, 101, 99, 100.0, 100.0, 1],
                    ["2026-12-30", 100, 103, 100, 102.0, 102.0, 1]])
        _write_csv(root / "data" / "closes" / "QQQ.csv",
                   ["date", "open", "high", "low", "close", "adj_close", "volume"],
                   [["2026-12-29", 200, 201, 199, 200.0, 200.0, 1],
                    ["2026-12-30", 200, 202, 200, 201.0, 201.0, 1]])
        _write_csv(root / "data" / "closes" / "NVDA.csv",
                   ["date", "open", "high", "low", "close", "adj_close", "volume"],
                   [["2026-12-29", 100, 101, 99, 100.0, 100.0, 1],
                    ["2026-12-30", 100, 106, 100, 105.0, 105.0, 1]])
        ch = root / "data" / "context_history"
        _write_csv(ch / "SMH.csv", ["date", "close"], [["2026-12-29", 200.0], ["2026-12-30", 202.0]])
        _write_csv(ch / "VIX.csv", ["date", "close"], [["2026-12-29", 16.0], ["2026-12-30", 18.0]])
        _write_csv(ch / "VIX3M.csv", ["date", "close"], [["2026-12-29", 19.0], ["2026-12-30", 20.0]])
        ctx = build_market_context("NVDA", root, as_of="2026-12-30", allow_network=False)
        assert abs(ctx["spy_return"] - 0.02) < 1e-9
        assert ctx["sector_etf"] == "SMH"
        assert abs(ctx["sector_relative_pp"] - ((0.05 - 0.01) * 100)) < 1e-6
        assert ctx["sector_relative"] == "STRONG"
        assert ctx["vix"] == 18.0
        assert ctx["vix_term_ratio_3m"] == 0.9
        assert ctx["vix_term_structure"] == "CONTANGO"
        # _build_context must preserve extra free context fields
        snap_ctx = _build_context(ctx, None)
        assert snap_ctx["spy_return"] == ctx["spy_return"]
        assert snap_ctx["vix_term_structure"] == "CONTANGO"
        assert snap_ctx["sector_relative"] == "STRONG"


def test_market_context_multi_horizon_and_no_proxy():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        dates = [f"2026-11-{d:02d}" for d in range(1, 26)]
        # 只保留工作日近似：直接构造 25 个连续日期，仅验证对齐/窗口计算
        rows_t = [[d, 100 + i, 100 + i, 100 + i, 100.0 + i, 100.0 + i, 1] for i, d in enumerate(dates)]
        rows_s = [[d, 200 + i * 0.5, 200, 200, 200.0 + i * 0.5, 200.0, 1] for i, d in enumerate(dates)]
        _write_csv(root / "data" / "closes" / "NVDA.csv",
                   ["date", "open", "high", "low", "close", "adj_close", "volume"], rows_t)
        _write_csv(root / "data" / "context_history" / "SMH.csv",
                   ["date", "close"], [[d, r[4]] for d, r in zip(dates, rows_s)])
        _write_csv(root / "data" / "closes" / "SPY.csv",
                   ["date", "open", "high", "low", "close", "adj_close", "volume"],
                   [[d, 100, 100, 100, 100.0, 100.0, 1] for d in dates])
        ctx = build_market_context("NVDA", root, as_of=dates[-1], allow_network=False)
        assert ctx["sector_mapping_status"] == "PROXY"
        assert ctx["sector_relative_5d_pp"] is not None
        assert ctx["sector_relative_20d_pp"] is not None
        # SPY 是板块 ETF 自身：不再拿 SPY 冒充板块，应明确 N/A
        spy_ctx = build_market_context("SPY", root, as_of=dates[-1], allow_network=False)
        assert spy_ctx["sector_mapping_status"] == "NO_SECTOR_PROXY"
        assert spy_ctx["sector_relative"] is None
        # SPCX 无可靠板块代理，也必须是 N/A
        _write_csv(root / "data" / "closes" / "SPCX.csv",
                   ["date", "open", "high", "low", "close", "adj_close", "volume"], rows_t)
        spcx = build_market_context("SPCX", root, as_of=dates[-1], allow_network=False)
        assert spcx["sector_mapping_status"] == "NO_SECTOR_PROXY"
        assert spcx["sector_relative"] is None


def test_report_context_lines_are_descriptive_not_directional():
    from report.morning import _context_background_line, market_block

    lines = market_block({
        "spy": 700.0, "qqq": 600.0,
        "vix_term_structure": "BACKWARDATION", "vix_term_ratio_3m": 1.05,
        "vix_term_percentile_1y": 80.0, "vvix": 110.0, "vvix_percentile_1y": 70.0,
        "spy_return": 0.01, "qqq_return": -0.005, "us10y": 4.2, "dxy": 100.0,
    })
    joined = "\n".join(lines)
    assert "环境背景（描述性，不判方向）" in joined
    assert "倒挂（近月高于远月）" in joined
    assert "不预测涨跌方向" in joined
    no_proxy = _context_background_line({"context": {"sector_mapping_status": "NO_SECTOR_PROXY"}})
    assert any("N/A（无可靠板块代理）" in x for x in no_proxy)
    assert any("不判方向" in x for x in no_proxy)
