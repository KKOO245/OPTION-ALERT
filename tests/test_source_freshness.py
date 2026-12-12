# -*- coding: utf-8 -*-
"""数据源新鲜度闸门 + 源切换基准分档（2026-12-08）。

覆盖：
  - judge_freshness：相对滞后判据 / 无时间戳 / 行情参照缺失时的绝对年龄判据
  - classify_baseline：同源、跨源、缺口、同日重复、恢复首日、无基线
  - build_forward_structure：基准不可用时 ΔOI 置 None、Activity=N/A
  - 报告层：ticker 标签 ---CBOE/---YAHOO、数据来源行、旧快照兼容
"""

import datetime
import json
import os
import shutil
import tempfile

from src import data_fetcher as df
from src import forward_structure as fs
from src import source_switch as ss


def _c(symbol, exp, typ, strike, oi, vol):
    return {
        "contract_symbol": symbol,
        "expiration": exp,
        "type": typ,
        "strike": strike,
        "open_interest": oi,
        "volume": vol,
    }


def _contracts():
    return [
        _c("XBI261218C00160000", "2026-12-18", "call", 160, 1000, 500),
        _c("XBI261218P00160000", "2026-12-18", "put", 160, 800, 300),
    ]


def _prev_rows():
    return [
        {"contract_symbol": "XBI261218C00160000", "open_interest": 900, "volume": 400},
        {"contract_symbol": "XBI261218P00160000", "open_interest": 700, "volume": 200},
    ]


# ---------- 新鲜度判定 ----------
def test_freshness_marks_stale_when_lag_large():
    old = df._parse_doc_ts("2026-11-26 01:05:09")
    orig = df.fetch_quotes_timestamp
    df.fetch_quotes_timestamp = lambda t: df._parse_doc_ts("2026-12-08 17:00:00")
    try:
        r = df.judge_freshness("XBI", old)
    finally:
        df.fetch_quotes_timestamp = orig
    assert r["stale"] is True
    assert r["lag_hours"] > 100


def test_freshness_ok_when_lag_zero():
    doc = df._parse_doc_ts("2026-12-08 17:00:00")
    orig = df.fetch_quotes_timestamp
    df.fetch_quotes_timestamp = lambda t: df._parse_doc_ts("2026-12-08 17:00:05")
    try:
        r = df.judge_freshness("SPY", doc)
    finally:
        df.fetch_quotes_timestamp = orig
    assert r["stale"] is False


def test_freshness_no_timestamp_is_stale():
    r = df.judge_freshness("XBI", None)
    assert r["stale"] is True


def test_freshness_falls_back_to_age_without_quotes():
    old = datetime.datetime.utcnow() - datetime.timedelta(hours=200)
    orig = df.fetch_quotes_timestamp
    df.fetch_quotes_timestamp = lambda t: None
    try:
        r = df.judge_freshness("XBI", old)
    finally:
        df.fetch_quotes_timestamp = orig
    assert r["stale"] is True
    assert r["lag_hours"] is None


# ---------- 基准分档 ----------
def test_policy_same_source_high():
    p = ss.classify_baseline({"date": "2026-12-07", "data_source": "cboe"},
                             "2026-12-08", "cboe", fresh_streak=3)
    assert p["policy"] == "same_source" and p["confidence"] == "HIGH"
    assert p["gap_days"] == 1


def test_policy_cross_source_low():
    p = ss.classify_baseline({"date": "2026-12-07", "data_source": "cboe"},
                             "2026-12-08", "yfinance")
    assert p["policy"] == "cross_source" and p["confidence"] == "LOW"


def test_policy_gap_when_multiple_days():
    p = ss.classify_baseline({"date": "2026-11-27", "data_source": "cboe"},
                             "2026-12-08", "yfinance")
    assert p["policy"] == "gap" and p["confidence"] == "NONE"
    assert p["gap_days"] == 7


def test_policy_same_day_blocked():
    p = ss.classify_baseline({"date": "2026-12-08", "data_source": "cboe"},
                             "2026-12-08", "cboe")
    assert p["policy"] == "same_day" and p["confidence"] == "NONE"


def test_policy_recovery_needs_two_fresh_runs():
    """真实恢复（上一次确实是冻结）→ 恢复首日不出数；连续 2 次新鲜后恢复出数。"""
    base = {"date": "2026-12-07", "data_source": "cboe"}
    p1 = ss.classify_baseline(base, "2026-12-08", "cboe", fresh_streak=1, just_recovered=True)
    p2 = ss.classify_baseline(base, "2026-12-08", "cboe", fresh_streak=2, just_recovered=True)
    assert p1["policy"] == "recovery" and p1["confidence"] == "NONE"
    assert p2["policy"] == "same_source" and p2["confidence"] == "HIGH"


def test_policy_fresh_state_is_not_recovery():
    """全新状态（状态文件清空/首次上线）不得被当成"刚恢复"，否则全链 ΔOI 集体 N/A。"""
    base = {"date": "2026-12-07", "data_source": "cboe"}
    p = ss.classify_baseline(base, "2026-12-08", "cboe", fresh_streak=1, just_recovered=False)
    assert p["policy"] == "same_source" and p["confidence"] == "HIGH"


def test_record_probe_flags_only_real_recovery():
    tmp = tempfile.mkdtemp()
    try:
        t1 = ss.record_probe(tmp, "SPY", cboe_fresh=True, today="2026-12-08")
        assert t1["just_recovered"] is False  # 第一次见到，不算恢复
        t2 = ss.record_probe(tmp, "SPY", cboe_fresh=False, today="2026-12-08")
        assert t2["just_recovered"] is False
        t3 = ss.record_probe(tmp, "SPY", cboe_fresh=True, today="2026-12-09")
        assert t3["just_recovered"] is True   # 冻结 → 新鲜，才是真恢复
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def test_policy_no_baseline():
    p = ss.classify_baseline({}, "2026-12-08", "cboe")
    assert p["policy"] == "no_baseline" and p["confidence"] == "NONE"


def test_trading_gap_skips_weekend():
    assert ss.trading_gap("2026-12-04", "2026-12-07") == 1
    assert ss.trading_gap("2026-12-04", "2026-12-08") == 2
    assert ss.trading_gap("2026-12-08", "2026-12-08") == 0


# ---------- Forward 在基准不可用时不出增量 ----------
def test_forward_gap_policy_nulls_delta():
    out = fs.build_forward_structure(
        _contracts(), _prev_rows(), 160.0,
        as_of_date=datetime.date(2026, 12, 8),
        delta_policy={"policy": "gap", "gap_days": 7, "confidence": "NONE", "note": "缺口 6 天"},
    )
    e = out["expirations"][0]
    assert e["call_delta_oi"] is None and e["put_delta_oi"] is None
    assert e["activity"] == "N/A"
    assert e["delta_available"] is False
    assert out["delta_policy"]["policy"] == "gap"


def test_forward_cross_source_keeps_delta_low():
    out = fs.build_forward_structure(
        _contracts(), _prev_rows(), 160.0,
        as_of_date=datetime.date(2026, 12, 8),
        delta_policy={"policy": "cross_source", "gap_days": 1, "confidence": "LOW"},
    )
    e = out["expirations"][0]
    assert e["call_delta_oi"] == 100
    assert e["delta_available"] is True
    assert e["delta_confidence"] == "LOW"


def test_forward_default_policy_unchanged():
    out = fs.build_forward_structure(
        _contracts(), _prev_rows(), 160.0,
        as_of_date=datetime.date(2026, 12, 8),
    )
    e = out["expirations"][0]
    assert e["call_delta_oi"] == 100
    assert out["delta_policy"]["policy"] == "same_source"


# ---------- 快照元信息 ----------
def test_snapshot_meta_roundtrip():
    from src import storage

    tmp = tempfile.mkdtemp()
    orig = storage.HISTORY_DIR, storage.BASE_DIR
    storage.HISTORY_DIR = tmp
    storage.BASE_DIR = tmp
    try:
        contracts = [{"contract_symbol": "XBI261218C00160000", "open_interest": 10, "volume": 1}]
        storage.save_snapshot("XBI", contracts, data_source="yfinance", doc_ts="2026-12-08 15:00:00")
        meta = storage.load_snapshot_meta("XBI")
        assert meta["data_source"] == "yfinance"
        assert meta["doc_ts"] == "2026-12-08 15:00:00"
        assert meta["date"]
        prev = storage.load_prev_snapshot("XBI")
        assert "data_source" in prev.columns
    finally:
        storage.HISTORY_DIR, storage.BASE_DIR = orig
        shutil.rmtree(tmp, ignore_errors=True)


# ---------- 报告展示 ----------
def test_ticker_section_shows_source_tag():
    from src import analysis

    text = analysis.build_ticker_section(
        "PLTR", 100.0, 99.0, {}, 50, "早报", show_surge=False,
        data_source="yfinance", data_stale=True, data_note="CBOE 文档冻结",
    )
    assert "## PLTR---YAHOO" in text
    assert "CBOE 文档冻结" in text


def test_ticker_heading_carries_source_tag():
    from report.format import ticker_heading

    assert "## PLTR---YAHOO" in ticker_heading("PLTR", "yfinance")
    assert "## XBI---CBOE" in ticker_heading("XBI", "cboe")
    assert ticker_heading("QQQ") == "\n## QQQ\n"  # 无来源时保持原样


def test_appendix_line_shows_source_tag():
    from src import analysis

    text = analysis.appendix_line("XBI", {}, 40, data_source="cboe")
    assert text.startswith("XBI---CBOE")


def test_data_as_of_line_reports_source_and_policy():
    from report import morning as m

    lines = m._data_as_of_line({
        "data_source": "YAHOO",
        "data_doc_ts": "2026-11-26 01:05:09",
        "data_stale": True,
        "delta_policy": {"policy": "gap"},
    })
    text = "\n".join(lines)
    assert "YAHOO" in text and "冻结" in text and "基准重建" in text


def test_data_as_of_line_backward_compatible():
    from report import morning as m

    lines = m._data_as_of_line({
        "data_as_of": "2026-12-04",
        "created_at": "2026-12-04T10:00:00",
    })
    assert "全部更新自 2026-12-04" in "\n".join(lines)


# ---------- 基线写入闸门（同日只认第一次 / 只读模式 / 留痕） ----------
def _tmp_storage():
    from src import storage

    tmp = tempfile.mkdtemp()
    orig = storage.HISTORY_DIR, storage.BASE_DIR
    storage.HISTORY_DIR = os.path.join(tmp, "history")
    storage.BASE_DIR = tmp
    return storage, tmp, orig


def test_same_day_second_write_blocked():
    storage, tmp, orig = _tmp_storage()
    try:
        c1 = [{"contract_symbol": "XBI261218C00160000", "open_interest": 100, "volume": 5}]
        c2 = [{"contract_symbol": "XBI261218C00160000", "open_interest": 999, "volume": 5}]
        assert storage.save_snapshot("XBI", c1, data_source="cboe", as_of_date="2026-12-08") is True
        # 同一天、晚报第二次运行：不允许覆盖
        assert storage.save_snapshot("XBI", c2, data_source="cboe", as_of_date="2026-12-08") is False
        prev = storage.load_prev_snapshot("XBI")
        assert int(prev["openInterest"].iloc[0]) == 100  # 仍是第一次的值
    finally:
        storage.HISTORY_DIR, storage.BASE_DIR = orig
        shutil.rmtree(tmp, ignore_errors=True)


def test_next_day_write_allowed():
    storage, tmp, orig = _tmp_storage()
    try:
        c1 = [{"contract_symbol": "XBI261218C00160000", "open_interest": 100, "volume": 5}]
        c2 = [{"contract_symbol": "XBI261218C00160000", "open_interest": 999, "volume": 5}]
        storage.save_snapshot("XBI", c1, data_source="cboe", as_of_date="2026-12-08")
        assert storage.save_snapshot("XBI", c2, data_source="cboe", as_of_date="2026-12-09") is True
        prev = storage.load_prev_snapshot("XBI")
        assert int(prev["openInterest"].iloc[0]) == 999
    finally:
        storage.HISTORY_DIR, storage.BASE_DIR = orig
        shutil.rmtree(tmp, ignore_errors=True)


def test_readonly_mode_skips_write():
    storage, tmp, orig = _tmp_storage()
    os.environ["BASELINE_READONLY"] = "true"
    try:
        c = [{"contract_symbol": "XBI261218C00160000", "open_interest": 7, "volume": 1}]
        assert storage.save_snapshot("XBI", c, data_source="yfinance", as_of_date="2026-12-08") is False
        assert storage.load_prev_snapshot("XBI") is None  # 一个文件都没写
    finally:
        os.environ.pop("BASELINE_READONLY", None)
        storage.HISTORY_DIR, storage.BASE_DIR = orig
        shutil.rmtree(tmp, ignore_errors=True)


def test_force_rebuild_overrides_guard():
    storage, tmp, orig = _tmp_storage()
    try:
        c1 = [{"contract_symbol": "XBI261218C00160000", "open_interest": 100, "volume": 5}]
        c2 = [{"contract_symbol": "XBI261218C00160000", "open_interest": 999, "volume": 5}]
        storage.save_snapshot("XBI", c1, data_source="cboe", as_of_date="2026-12-08")
        assert storage.save_snapshot("XBI", c2, force=True, as_of_date="2026-12-08") is True
        assert int(storage.load_prev_snapshot("XBI")["openInterest"].iloc[0]) == 999
    finally:
        storage.HISTORY_DIR, storage.BASE_DIR = orig
        shutil.rmtree(tmp, ignore_errors=True)


def test_baseline_write_is_logged():
    storage, tmp, orig = _tmp_storage()
    try:
        c = [{"contract_symbol": "XBI261218C00160000", "open_interest": 5, "volume": 1}]
        storage.save_snapshot("XBI", c, data_source="cboe", as_of_date="2026-12-08")
        storage.save_snapshot("XBI", c, data_source="cboe", as_of_date="2026-12-08")
        log_path = os.path.join(tmp, "state", "baseline_writes.jsonl")
        with open(log_path, encoding="utf-8") as f:
            recs = [json.loads(x) for x in f if x.strip()]
        actions = [r["action"] for r in recs]
        assert actions == ["written", "skipped_same_day"]
    finally:
        storage.HISTORY_DIR, storage.BASE_DIR = orig
        shutil.rmtree(tmp, ignore_errors=True)


def test_delta_baseline_falls_back_to_chain_history_on_same_day():
    """当天基线已写时，重跑要用上一交易日的链存档做对比，而不是当天的基线。"""
    from src import storage

    tmp = tempfile.mkdtemp()
    orig = storage.HISTORY_DIR, storage.BASE_DIR, storage.CHAIN_HISTORY_DIR
    storage.HISTORY_DIR = os.path.join(tmp, "history")
    storage.BASE_DIR = tmp
    storage.CHAIN_HISTORY_DIR = os.path.join(tmp, "chain_history")
    try:
        import pandas as pd

        d = os.path.join(storage.CHAIN_HISTORY_DIR, "XBI")
        os.makedirs(d)
        pd.DataFrame([{
            "contractSymbol": "XBI261218C00160000", "openInterest": 777,
            "volume": 3, "snapshot_date": "2026-12-07",
        }]).to_csv(os.path.join(d, "2026-12-07.csv.gz"), index=False, compression="gzip")
        # 当天基线（12-08）
        storage.save_snapshot("XBI", [{"contract_symbol": "XBI261218C00160000",
                                       "open_interest": 100, "volume": 1}],
                              data_source="cboe", as_of_date="2026-12-08")
        df, meta = storage.load_delta_baseline("XBI", "2026-12-08")
        assert meta["date"] == "2026-12-07", meta
        assert int(df["openInterest"].iloc[0]) == 777
        pol = ss.classify_baseline(meta, "2026-12-08", "cboe", fresh_streak=3)
        assert pol["policy"] == "same_source" and pol["confidence"] == "HIGH"
    finally:
        storage.HISTORY_DIR, storage.BASE_DIR, storage.CHAIN_HISTORY_DIR = orig
        shutil.rmtree(tmp, ignore_errors=True)


# ---------- 交易日闸门（2026-12-12 周末误发事故） ----------
def test_market_calendar_trading_day():
    from src.market_calendar import is_trading_day, trading_day_reason

    assert is_trading_day("2026-12-11") is True      # 周五
    assert is_trading_day("2026-12-12") is False     # 周六
    assert is_trading_day("2026-12-13") is False     # 周日
    assert is_trading_day("2026-11-26") is False     # 感恩节
    assert is_trading_day("2026-07-03") is False     # 独立日前移
    assert is_trading_day("2026-12-14") is True      # 普通周一
    assert "周六" in trading_day_reason("2026-12-12")
    assert "休市日" in trading_day_reason("2026-11-26")


def test_policy_non_trading_day_wording():
    """日期不同但交易日差为 0 → 必须说"非交易日"，不能说成"同一交易日"。"""
    base = {"date": "2026-12-11", "data_source": "cboe"}
    p = ss.classify_baseline(base, "2026-12-12", "cboe", fresh_streak=9)
    assert p["policy"] == "non_trading_day" and p["confidence"] == "NONE"
    assert "非交易日" in p["note"] and "同一交易日" not in p["note"]


def test_report_policy_text_has_non_trading_day():
    from report.morning import _DELTA_POLICY_TXT

    assert "non_trading_day" in _DELTA_POLICY_TXT
    assert "非交易日" in _DELTA_POLICY_TXT["non_trading_day"]


def test_workflow_inline_python_compiles():
    """两个工作流里的内联 python 必须能编译（改坏了会整条流水线失效）。"""
    import re
    from pathlib import Path

    root = Path(__file__).resolve().parent.parent
    for name in ("daily-brief.yml", "daily-options-report.yml"):
        text = (root / ".github" / "workflows" / name).read_text(encoding="utf-8")
        blocks = re.findall(r"<<'PY'\n(.*?)\n\s*PY\n", text, re.S)
        assert blocks, f"{name} 里没找到内联 python"
        for i, b in enumerate(blocks):
            src = "\n".join(line[10:] if line.startswith(" " * 10) else line for line in b.splitlines())
            compile(src, f"{name}#{i}", "exec")
