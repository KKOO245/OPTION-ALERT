# -*- coding: utf-8 -*-
import gzip
import json
import tempfile
from pathlib import Path

import pandas as pd

from scripts import intraday_snapshot as iis


def test_write_snapshot_local_only_with_timestamp_and_meta():
    contract = {
        "contractSymbol": "SPY261231C00700000", "strike": 700.0,
        "expiration": "2026-12-31", "right": "call", "openInterest": 10,
        "volume": 5, "bid": 1.0, "ask": 1.2, "last": 1.1, "mid": 1.1,
        "iv": 0.2, "delta": 0.5, "gamma": 0.01, "theta": -0.01,
        "vega": 0.05, "rho": 0.01, "dte": 1,
    }
    with tempfile.TemporaryDirectory() as tmp:
        ts = "2026-12-31T12:30:05-05:00"
        p = iis.write_snapshot(tmp, "SPY", [contract], 700.0, "cboe", captured_at=ts)
        assert p.exists()
        assert str(Path(tmp) / "chain_intraday" / "2026-12-31") in str(p)
        with gzip.open(p, "rt") as f:
            df = pd.read_csv(f)
        assert df["captured_at"].iloc[0] == ts
        assert df["session_label"].iloc[0] == "intraday"
        meta = json.loads((p.parent / "meta.json").read_text(encoding="utf-8"))
        assert meta["tickers"]["SPY"]["captured_at"] == ts
        assert meta["tickers"]["SPY"]["n_contracts"] == 1
        assert meta["tickers"]["SPY"]["spot"] == 700.0
