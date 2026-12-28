# -*- coding: utf-8 -*-
import json
import tempfile
from pathlib import Path

from validation.setup_eval import daily_hit_rows, group_breakdown, matched_base_rate, summarize_outcomes
from validation.oos_replay import build_gamma_features, setup_a_replay_oos


def _closes(values):
    return [{"date": d, "close": c} for d, c in values]


def test_daily_hit_rows_close_return():
    rows = _closes([
        ("2026-01-02", 100.0), ("2026-01-05", 99.0), ("2026-01-06", 98.0),
        ("2026-01-07", 97.0), ("2026-01-08", 99.0),
    ])
    hits = daily_hit_rows(rows, "3D_close_return", "<=", -0.02, 3)
    # i=0: 97/100-1=-3% hit; i=1: 99/99-1=0 miss
    assert hits == [("2026-01-02", True), ("2026-01-05", False)]


def test_daily_hit_rows_rv_and_mdd():
    rows = _closes([("2026-01-0%d" % i, 100.0 - i) for i in range(1, 10)])
    rv = [{"date": r["date"], "rv5d": 1.5, "rv20d": 1.0} for r in rows]
    hits = daily_hit_rows(rows, "5D_rv_expansion", ">=", 1.25, 2, rv_rows=rv)
    assert len(hits) == 7 and all(h for _, h in hits)
    mdd_hits = daily_hit_rows(rows, "3D_mdd", ">=", 0.02, 3)
    # 每天跌 1，3 日窗口回撤约 3/100 起 → 覆盖阈值
    assert len(mdd_hits) == 6 and all(h for _, h in mdd_hits)


def test_matched_base_rate_same_window_and_weighting():
    hits_by_ticker = {
        "AAA": [("2026-01-02", True), ("2026-01-05", False), ("2026-02-01", False)],
        "BBB": [("2026-01-02", False), ("2026-01-05", True), ("2026-01-06", True)],
    }
    anchors = [("AAA", "2026-01-02"), ("AAA", "2026-01-06"), ("BBB", "2026-01-02")]
    # AAA 窗口 01-02..01-06 → 1/2；BBB 窗口 01-02..01-02 → 0/1
    res = matched_base_rate(anchors, hits_by_ticker)
    assert abs(res["rate"] - ((1 / 2) * 2 + 0.0 * 1) / 3) < 1e-9
    assert res["n_events"] == 3
    assert res["n_samples"] == 3
    long = matched_base_rate(anchors, hits_by_ticker, full_history=True)
    assert abs(long["rate"] - (1 / 3 * 2 + 2 / 3 * 1) / 3) < 1e-9


def test_summarize_and_breakdown():
    rows = [
        {"outcome": "CONFIRMED", "k": "x", "m": "2026-01"},
        {"outcome": "REJECTED", "k": "x", "m": "2026-01"},
        {"outcome": "CONFIRMED", "k": "y", "m": "2026-02"},
        {"outcome": "EXPIRED", "k": "y", "m": "2026-02"},
        {"outcome": "PENDING", "k": "x", "m": "2026-02"},
    ]
    s = summarize_outcomes(rows)
    assert (s["confirmed"], s["rejected"], s["n"]) == (2, 1, 3)
    assert s["ci"] is not None
    grp = group_breakdown(rows, lambda r: r["k"])
    assert [g["group"] for g in grp] == ["x", "y"]
    assert grp[0]["n"] == 2 and grp[1]["n"] == 1


def test_replay_oos_selects_a_proxy_and_matches_base():
    rows = [
        {"layer": "gamma", "ticker": "SPY", "date": "2020-01-02",
         "inputs": {"spot": 100.0, "net_gex": -1.0, "flip": None, "call_wall": 110.0, "put_wall": 100.0},
         "outcome": {"ret_3d": 0.01}},
        {"layer": "gamma", "ticker": "SPY", "date": "2020-01-03",
         "inputs": {"spot": 98.0, "net_gex": -1.0, "flip": None, "call_wall": 110.0, "put_wall": 98.0},
         "outcome": {"ret_3d": -0.03}},
        {"layer": "gamma", "ticker": "SPY", "date": "2020-01-06",
         "inputs": {"spot": 97.0, "net_gex": -1.0, "flip": None, "call_wall": 110.0, "put_wall": 97.0},
         "outcome": {"ret_3d": 0.01}},
        {"layer": "gamma", "ticker": "SPY", "date": "2020-01-07",
         "inputs": {"spot": 96.0, "net_gex": 1.0, "flip": None, "call_wall": 110.0, "put_wall": 96.0},
         "outcome": {"ret_3d": -0.03}},
        {"layer": "iv", "ticker": "SPY", "date": "2020-01-07",
         "inputs": {}, "outcome": {"ret_3d": -0.03}},
    ]
    feats = build_gamma_features(rows)
    assert len(feats) == 4
    assert [f["trend"] for f in feats] == ["UNKNOWN", "DOWN", "DOWN", "DOWN"]
    assert all(f["location"] == "near_put_concentration" for f in feats)
    with tempfile.TemporaryDirectory() as tmp:
        p = Path(tmp) / "replay.jsonl"
        p.write_text("\n".join(json.dumps(r) for r in rows) + "\n", encoding="utf-8")
        res = setup_a_replay_oos(p)
    ap = res["variants"]["a_proxy"]
    assert ap["summary"]["n"] == 2
    assert ap["summary"]["confirmed"] == 1
    assert abs(ap["summary"]["rate"] - 0.5) < 1e-9
    # 同层（SPY, 2020-2025）全部 4 行基率 = 2/4 = 0.5
    assert abs(ap["matched_base_rate"] - 0.5) < 1e-9
    assert abs(ap["lift_pp"]) < 1e-9
    assert res["below_flip_negative_gamma_rows"] == 0


def test_matched_base_rate_by_month():
    hits = {
        "AAA": [("2026-01-02", True), ("2026-02-02", False), ("2026-02-03", False)],
    }
    anchors = [("AAA", "2026-01-05"), ("AAA", "2026-02-10")]
    assert abs(matched_base_rate(anchors, hits, by_month=True)["rate"] - 0.5) < 1e-9
    # 未按月：窗口 01-05..02-10 内只有 2 月两行，0/2
    assert abs(matched_base_rate(anchors, hits)["rate"] - 0.0) < 1e-9


def test_weekly_cluster_ci_conservative():
    from validation.setup_eval import weekly_cluster_ci
    rows = []
    for w in range(6):
        d = f"2026-0{w+1}-01"
        rows.append({"anchor": d, "outcome": "CONFIRMED" if w < 4 else "REJECTED"})
    res = weekly_cluster_ci(rows)
    assert res["clusters"] == 6 and res["ci"] is not None
    assert res["ci"][0] < 4 / 6 < res["ci"][1]
