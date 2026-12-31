# -*- coding: utf-8 -*-
import pandas as pd

from scripts.flow_proxy_research import _lambda_year_features


def test_lambda_feature_quote_position_and_changes():
    rows = []
    for d, iv, oi in (("2026-01-02", 0.20, 100.0), ("2026-01-05", 0.25, 120.0)):
        rows.append({
            "date": pd.Timestamp(d), "expiration": pd.Timestamp("2026-02-20"),
            "strike": 100.0, "type": "call", "volume": 10.0, "open_interest": oi,
            "bid": 1.00, "ask": 1.20, "last": 1.18, "bid_size": 10.0,
            "ask_size": 30.0, "delta": 0.5, "implied_volatility": iv,
        })
        rows.append({
            "date": pd.Timestamp(d), "expiration": pd.Timestamp("2026-02-20"),
            "strike": 100.0, "type": "put", "volume": 20.0, "open_interest": oi,
            "bid": 1.00, "ask": 1.50, "last": 1.02, "bid_size": 40.0,
            "ask_size": 10.0, "delta": -0.4, "implied_volatility": iv,
        })
    df = pd.DataFrame(rows)
    day_int = lambda d: pd.Timestamp(d).value // (10 ** 9 * 86400)
    dmap = {day_int("2026-01-02"): "2026-01-02", day_int("2026-01-05"): "2026-01-05"}
    out = _lambda_year_features(df, {"2026-01-05": "2026-01-02"}, dmap).set_index("date")
    assert set(out.index) == {"2026-01-02", "2026-01-05"}
    row = out.loc["2026-01-05"]
    # 第一日：call 成交近 ask（+10），put 成交近 bid？last 1.02 距 bid 0.02/0.5=0.04 → bid 侧 −20
    # net_flow = (call_ask 10 + put_bid 20 - put_ask 0 - call_bid 0) / 30
    assert abs(row["net_flow_ratio"] - 1.0) < 1e-9
    assert abs(row["put_call_vol_ratio"] - 2.0) < 1e-9
    assert abs(row["call_iv_change_w"] - 0.05) < 1e-9
    assert abs(row["put_iv_change_w"] - 0.05) < 1e-9
    assert row["delta_doi_imbalance"] != 0.0
    assert out.loc["2026-01-02", "call_iv_change_w"] == 0.0  # 首日无前值 → 0
