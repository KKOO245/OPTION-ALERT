# -*- coding: utf-8 -*-
import argparse
import csv
import datetime
import tempfile
from pathlib import Path

import main
from engine.eval_data import closes_for_ticker, rv_rows_from_closes, trading_calendar_from_closes
from engine.outcome import OutcomeEngine
from engine.snapshot_builder import trend_regime
from engine.thesis_logger import EventStore
from tests._helpers import valid_event


def _bdays(start="2026-06-01", end="2026-09-15"):
    d = datetime.date.fromisoformat(start)
    e = datetime.date.fromisoformat(end)
    out = []
    while d <= e:
        if d.weekday() < 5:
            out.append(d.isoformat())
        d += datetime.timedelta(days=1)
    return out


def _write_closes(path: Path, dates, closes):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["date", "open", "high", "low", "close", "adj_close", "volume"])
        for d, c in zip(dates, closes):
            w.writerow([d, c, c, c, c, c, 1000])


def _make_root(tmp: str):
    root = Path(tmp)
    dates = _bdays()
    anchor = dates.index("2026-08-21")
    closes = []
    px = 100.0
    for i, _ in enumerate(dates):
        if anchor < i <= anchor + 5:
            # 5 个大波动日 → rv5d 明显高于 rv20d
            px *= 1.06 if i % 2 == 0 else 0.94
        elif i <= anchor:
            px *= 1.001 if i % 2 == 0 else 0.999
        else:
            px *= 1.002
        closes.append(px)
    _write_closes(root / "data" / "closes" / "SOXX.csv", dates, closes)
    _write_closes(root / "data" / "closes" / "SPY.csv", dates, [400.0 + i for i in range(len(dates))])
    # 故意放一份日期错位的 analytics，验证自动评价用的是 closes 而不是 analytics
    adir = root / "data" / "analytics"
    adir.mkdir(parents=True, exist_ok=True)
    with (adir / "SOXX.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["date", "session", "source", "price", "atm_iv_near", "atm_iv_monthly",
                    "term_ratio", "iv_skew_25", "net_gamma_oi", "net_delta_oi",
                    "pcr_vol_near", "pcr_vol_all", "expected_move_pct",
                    "max_pain_near", "max_pain_monthly"])
        for i, d in enumerate(dates[:-1]):
            w.writerow([d, "早报" if i % 2 == 0 else "晚报", "cboe", 1.0, "", "", "", "", "", "", "", "", "", "", ""])
    return root, dates


def _rv_event():
    return valid_event(
        event_id="SOXX_20260821_B1_001",
        setup_id="B1",
        created_at="2026-08-21T10:15:00-04:00",
        primary_target={
            "metric": "5D_rv_expansion", "direction": ">=", "threshold": 1.25,
            "horizon": "5D", "evaluation_rule": "rv_ratio",
        },
    )


def test_rv_rows_match_definition():
    dates = _bdays("2026-01-01", "2026-03-01")
    closes = [{"date": d, "close": 100.0 * (1.001 if i % 3 else 0.998) ** i} for i, d in enumerate(dates)]
    rows = rv_rows_from_closes(closes)
    assert rows and rows[0]["date"] == dates[20]  # 20 个收益后才可用
    assert all(r["rv5d"] > 0 and r["rv20d"] > 0 for r in rows)


def test_calendar_from_closes_uses_spy_dates():
    with tempfile.TemporaryDirectory() as tmp:
        root, dates = _make_root(tmp)
        cal = trading_calendar_from_closes(root)
        assert cal == dates
        assert closes_for_ticker(root, "SOXX")


def test_evaluate_autoloads_rv_and_true_closes():
    with tempfile.TemporaryDirectory() as tmp:
        root, dates = _make_root(tmp)
        store = EventStore(root)
        ev = store.append_event(_rv_event())
        args = argparse.Namespace(
            data_root=str(root), config_root="config", prices=None, rv=None, path=None,
            calendar=None, as_of="2026-12-28T10:00:00-05:00", event_id=None, ticker=None,
            reevaluate=False,
        )
        rc = main.cmd_evaluate(args)
        assert rc == 0
        revs = store.load_revisions()
        assert len(revs) == 1
        r = revs[0]
        assert r["result"] in ("CONFIRMED", "REJECTED")
        assert r["evaluation_status"] == "EVALUABLE"
        assert r["evaluation_horizon_days"] == 5
        assert r["metric_value"] is not None and r["metric_value"] >= 1.25
        # 终点应为 anchor + 5 个交易日（用交易日历，而非自然工作日）
        idx = dates.index("2026-08-21")
        assert r["evaluation_end_date"] == dates[idx + 5]


def test_reevaluate_supersedes_expired_and_is_idempotent():
    with tempfile.TemporaryDirectory() as tmp:
        root, dates = _make_root(tmp)
        store = EventStore(root)
        ev = store.append_event(_rv_event())
        # 先写入一条旧的 EXPIRED（模拟修复前“缺 rv 序列”）
        old = {
            "revision_id": f"REV_{ev['event_id']}_1",
            "event_id": ev["event_id"],
            "result": "EXPIRED",
            "target_status": "EXPIRED",
            "evaluation_status": "INSUFFICIENT_DATA",
            "evaluation_rule_version": "targets_v1",
            "snapshot_hash": ev["snapshot_hash"],
            "data_timestamp": "2026-08-21",
            "ts": "2026-09-01",
            "evaluation_anchor_date": "2026-08-21",
            "evaluation_end_date": "2026-08-21",
            "evaluation_horizon_days": 0,
            "metric_value": None,
            "reason": "缺少 rv 序列",
        }
        assert store.append_revision(old) is not None

        args = argparse.Namespace(
            data_root=str(root), config_root="config", prices=None, rv=None, path=None,
            calendar=None, as_of="2026-12-28T10:00:00-05:00", event_id=None, ticker=None,
            reevaluate=True,
        )
        assert main.cmd_evaluate(args) == 0
        revs = store.load_revisions()
        assert len(revs) == 2
        assert revs[-1]["result"] in ("CONFIRMED", "REJECTED")
        assert revs[-1]["supersedes_revision_id"] == old["revision_id"]
        model = store.read_model()
        assert model["events"][0]["outcome"] == revs[-1]["result"]

        # 再跑一次：结果不变，应跳过，不追加
        assert main.cmd_evaluate(args) == 0
        assert len(store.load_revisions()) == 2


def test_pending_when_calendar_ends_before_horizon():
    with tempfile.TemporaryDirectory() as tmp:
        root, dates = _make_root(tmp)
        anchor = dates.index("2026-08-21")
        truncated = dates[: anchor + 3]  # 日历只到 anchor+2，未覆盖 3D 终点
        store = EventStore(root)
        ev = store.append_event(valid_event(created_at="2026-08-21T10:15:00-04:00"))
        prices = [{"date": d, "close": 100.0} for d in truncated]
        rev = OutcomeEngine(store).evaluate(
            ev, prices, trading_days=truncated, now="2026-12-28T10:00:00-05:00"
        )
        assert rev is None
        assert store.load_revisions() == []


def test_trend_regime_thresholds():
    assert trend_regime(-0.01) == "DOWN"
    assert trend_regime(0.0) == "RANGE"
    assert trend_regime(0.01) == "UP"


def test_evening_event_enters_next_trading_day():
    """盘后（>=16:00）信号顺延到下一交易日收盘作为入场；早报不受影响。"""
    dates = _bdays()
    anchor = dates.index("2026-08-21")  # 周五
    prices = [{"date": d, "close": 100.0} for d in dates]
    # D 收盘 100 → D+3 收盘 95（早报 3D 跌 5% → CONFIRMED）
    prices[anchor + 3]["close"] = 95.0
    # 盘后入场基准 = D+1（下一交易日，周一）；D+1 收盘设为 100，终点 D+4=101 → REJECTED
    prices[anchor + 1]["close"] = 100.0
    prices[anchor + 4]["close"] = 101.0
    with tempfile.TemporaryDirectory() as tmp:
        store = EventStore(tmp)
        morning = store.append_event(valid_event(
            event_id="SOXX_20260821_A_001", created_at="2026-08-21T10:15:00-04:00"
        ))
        evening = store.append_event(valid_event(
            event_id="SOXX_20260821_A_002", created_at="2026-08-21T21:00:00-04:00"
        ))
        eng = OutcomeEngine(store)
        r_m = eng.evaluate(morning, prices, trading_days=dates, now="2026-12-28T10:00:00-05:00", write=False)
        r_e = eng.evaluate(evening, prices, trading_days=dates, now="2026-12-28T10:00:00-05:00", write=False)
        assert r_m["result"] == "CONFIRMED"
        assert r_e["result"] == "REJECTED"
        assert r_e["evaluation_rule_version"].endswith("+exec_close_v2")


def test_repriced_location_can_be_below_flip():
    """重定价网格（net_gex<0、primary flip 在现价上方）应产出 below_flip 位置。"""
    from engine.regime_map import _zero_crossings
    net = [{"spot": 100.0, "net_gex": -5.0}, {"spot": 105.0, "net_gex": 5.0}]
    flips = _zero_crossings(net)
    assert flips == [102.5]
