# -*- coding: utf-8 -*-
"""analytics 行日期口径（ET 交易日）回归测试。

背景：GitHub Actions runner 为 UTC，晚报 21:00 ET = 次日 02:00 UTC，
旧实现用 date.today() 把晚报行记成次日，导致 snapshot_builder 选错“上一场”。
"""
from __future__ import annotations

import datetime
import tempfile
from pathlib import Path
from zoneinfo import ZoneInfo

from engine.snapshot_builder import _history_before, load_analytics_rows
from src import storage

from tests._helpers import ROOT


def test_today_is_toronto_date():
    et = datetime.datetime.now(ZoneInfo("America/Toronto")).date().isoformat()
    assert storage._today() == et


def test_append_analytics_uses_explicit_trade_date_and_dedupes():
    old_dir = storage.ANALYTICS_DIR
    with tempfile.TemporaryDirectory() as tmp:
        storage.ANALYTICS_DIR = tmp
        try:
            storage.append_analytics("TESTX", "晚报", "cboe", {"atm_iv_near": 0.1}, date="2026-12-31")
            # 同交易日同场次重复调用 → 跳过
            storage.append_analytics("TESTX", "晚报", "cboe", {"atm_iv_near": 0.2}, date="2026-12-31")
            storage.append_analytics("TESTX", "早报", "cboe", {"atm_iv_near": 0.3}, date="2027-01-01")
            import pandas as pd

            df = pd.read_csv(Path(tmp) / "TESTX.csv")
            assert list(df["date"]) == ["2026-12-31", "2027-01-01"], df
            assert list(df["session"]) == ["晚报", "早报"]
            assert abs(float(df.iloc[0]["atm_iv_near"]) - 0.1) < 1e-9
        finally:
            storage.ANALYTICS_DIR = old_dir


def test_analytics_rows_are_et_aligned_for_prev_session():
    """真实数据：2026-12-31 晚报的“上一场晚报”应是 12-30 晚报，而不是被 UTC 日期挤到更早。"""
    real = ROOT / "data" / "analytics" / "SPY.csv"
    if not real.exists():
        return
    rows = load_analytics_rows(str(real))
    assert rows
    keys = [(r["date"], r["session"]) for r in rows]
    assert len(keys) == len(set(keys)), "analytics 行存在重复 (date, session)"
    if ("2026-12-31", "evening") not in keys:
        return
    hist = _history_before(rows, "2026-12-31", "evening")
    prev_same = next(r for r in reversed(hist) if r["session"] == "evening")
    assert prev_same["date"] == "2026-12-30", prev_same
    # 末尾日期不应再出现 UTC 次日（2027-01-01）的晚报行
    assert ("2027-01-01", "evening") not in keys
