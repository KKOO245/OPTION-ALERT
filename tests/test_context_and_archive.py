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
