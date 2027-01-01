# -*- coding: utf-8 -*-
"""可视化报告（report.visual）基础测试：渲染不崩、P0 关键信息出现、流量去噪。"""
from __future__ import annotations

from report.visual import _radar_inner, delta_bars, render_visual


def _snap(spot=735.76, created="2026-12-30T10:20:43-05:00"):
    return {
        "ticker": "SPY",
        "session": "morning",
        "created_at": created,
        "data_source": "CBOE",
        "spot": spot,
        "regime": {"trend": "RANGE", "gamma": "POSITIVE", "iv_level": "NORMAL", "age": 3},
        "location": {
            "price_location": "near_call_concentration",
            "flip_primary": 732.3024,
            "flip_source": "full_chain",
            "call_wall": 750.0,
            "put_wall": None,
            "call_wall_class": "PRIMARY",
            "put_wall_class": "REMOTE",
            "walls_v1": {
                "call": {"strike": 750.0, "oi": 357136.0, "dominance": 1.82, "strength": "HIGH", "classification": "PRIMARY"},
                "put": {"strike": 700.0, "oi": 136162.0, "dominance": 1.11, "strength": "HIGH", "classification": "REMOTE"},
            },
            "concentration": [
                {"strike": 750.0, "type": "call", "oi": 357136.0},
                {"strike": 755.0, "type": "call", "oi": 194161.0},
            ],
        },
        "p3": {
            "gex": {"net_gex": 962126325.18},
            "coverage": {"effective_gex_coverage_pct": 92.6, "oi_coverage_pct": 99.7},
            "iv_rv": {"atm_iv_near": 0.1168, "rv_5d": 0.084, "rv_20d": 0.2168, "ratio_5d": 1.391, "ratio_20d": 0.539},
            "confluence": {"families_in_band": 2, "levels": [{"type": "gamma_flip", "price": 732.3}, {"type": "call_wall", "price": 750.0}]},
            "flip_context": {"flip_distance_pct_15y": 42.7, "stability_5d": {"range_pct": 0.772, "label": "MEDIUM"}},
            "event_flag": {"flags": ["CLEAN"], "window_days": 5},
        },
        "momentum": {"iv_rank": 36.5, "skew": 0.965, "skew_momentum": 0.2, "term_ratio": 1.084, "iv_momentum": -0.445},
        "confirmation": {"iv_surge": False, "skew_surge": True},
        "context": {"vix": 15.56, "day_low": 735.59, "day_high": 736.98, "day_open": 736.42, "max_pain": 735.0},
        "data_quality": {"market_data": "A", "options_structure": "A", "flow": "C", "dealer_mechanism": "C"},
        "forward": {
            "expirations": [
                {
                    "expiration": "2026-12-31", "dte": 1, "call_oi": 1079149.0, "put_oi": 1216074.0,
                    "call_delta_oi": 14876.0, "put_delta_oi": 42469.0, "atm_strike": 736.0,
                    "atm_iv": 0.1258, "expmove_pct": 0.59, "max_pain": 730.0,
                    "call_wall": {"strike": 745.0, "oi": 63703.0, "class": "WEAK"},
                    "put_wall": {"strike": 730.0, "oi": 43672.0, "class": "WEAK"},
                    "top_delta_oi": [
                        {"strike": 755.0, "type": "call", "delta_oi": -26040, "last_price": 0.01, "volume": 364.0, "notional": -26040.0},
                        {"strike": 730.0, "type": "put", "delta_oi": 10580, "last_price": 0.58, "volume": 7215.0, "notional": 613640.0},
                    ],
                    "roll_candidates": [{"type": "call", "from_strike": 745.0, "to_strike": 747.0, "to_delta_oi": 1238, "confidence": "MEDIUM"}],
                    "activity": "HIGH", "delta_exposure": 225339.0, "delta_confidence": "HIGH",
                }
            ]
        },
        "zero_dte": {
            "expiration": "2026-12-30", "call_oi": 214892, "put_oi": 209257,
            "call_volume": 475875, "put_volume": 522814, "atm_strike": 736.0,
            "atm_iv": 0.1168, "expected_move_pct": 0.254, "max_pain": 735.0, "top_delta_oi": [],
        },
    }


def test_visual_render_p0_blocks():
    snap = _snap()
    prev = _snap(spot=736.27, created="2026-12-29T21:01:00-05:00")
    html = render_visual(snap, ticker="SPY", history=[prev, snap], radar={
        "checked": ["A", "B1", "B2", "C"], "triggered": [],
        "event_window": {"flags": ["CLEAN"], "window_days": 5},
    })
    for key in ("时间对比", "波动定价", "×EM", "GEX 质量", "汇合位", "机会雷达：空", "已滤低价/低量", "移仓候选"):
        assert key in html, key
    # 噪音合约应被过滤、保留 730P
    assert "755C" not in html.split("已过滤")[0][-2000:]
    assert "730P" in html


def test_delta_bars_filters_noise():
    bars, n_drop, dropped = delta_bars([
        {"strike": 755.0, "type": "call", "delta_oi": -26040, "last_price": 0.01, "volume": 364.0, "notional": -26040.0},
        {"strike": 730.0, "type": "put", "delta_oi": 10580, "last_price": 0.58, "volume": 7215.0, "notional": 613640.0},
    ])
    assert n_drop == 1 and dropped == ["755C"]
    assert "730P" in bars and "成交 7,215" in bars


def test_radar_states():
    title, sub, cls, trig = _radar_inner(None)
    assert "未接入" in title and not trig
    title, sub, cls, trig = _radar_inner({"error": "boom"})
    assert "检测失败" in title and not trig
    title, sub, cls, trig = _radar_inner({
        "checked": ["A", "B1", "B2", "C"], "triggered": [],
        "event_window": {"flags": ["CLEAN"], "window_days": 5},
    })
    assert title == "机会雷达：空" and "CLEAN" in sub and not trig
    title, sub, cls, trig = _radar_inner({
        "checked": ["A", "B1", "B2", "C"],
        "triggered": [{"setup_id": "B1", "card": {"n": 135, "rate": 0.3111, "ci": (0.2209, 0.4012), "matched_base_rate": 0.235, "lift_pp": 7.6, "evidence": "观察级（不可作为信号）"}}],
        "event_window": {"flags": ["CLEAN"], "window_days": 5},
    })
    assert "观察" in title and trig and "B1" in sub and "31.1%" in sub


def test_visual_empty_snapshot_does_not_crash():
    html = render_visual({}, ticker="EMPTY", history=[], radar=None)
    assert "EMPTY" in html and "机会雷达" in html


def test_env_section_with_new_context_fields():
    snap = _snap()
    snap["context"].update({
        "spy_return": -0.0088, "qqq_return": -0.0114, "vix_return_1d": 0.085,
        "vix": 18.25, "vix9d": 16.56, "vix3m": 19.9, "vix6m": 21.82,
        "vix_term_ratio_3m": 0.917, "vix_term_structure": "CONTANGO",
        "vix_term_percentile_1y": 68.7, "vix_percentile_1y": 57.1,
        "vvix": 88.13, "vvix_percentile_1y": 17.5,
        "skew_index": 149.14, "skew_percentile_1y": 74.2,
        "us10y": 5.18, "us5y": 5.0, "us3m": 4.29, "dxy": 107.26, "dxy_return_1d": 0.0024,
        "sector_mapping_status": "PROXY", "sector_etf": "SMH",
        "sector_relative": "WEAK", "sector_relative_pp": -0.90,
        "sector_relative_5d": "STRONG", "sector_relative_5d_pp": 2.80,
        "sector_relative_20d": "WEAK", "sector_relative_20d_pp": -6.35,
        "ticker_return": -0.0246, "sector_return": -0.0108,
        "context_as_of": "2026-12-31", "context_source": "data_closes+free_eod_cache(5y)",
    })
    hist = {
        "VIX": [("2026-12-30", 18.0), ("2026-12-31", 18.25)],
        "VIX3M": [("2026-12-30", 19.5), ("2026-12-31", 19.9)],
        "VVIX": [("2026-12-30", 88.0), ("2026-12-31", 88.13)],
        "SKEW": [("2026-12-30", 149.14)],
    }
    html = render_visual(snap, ticker="NVDA", history=[snap], radar=None, context_history=hist)
    for key in ("市场环境背景", "CONTANGO", "近1年分位", "相对 SMH", "-0.90pp", "+2.80pp",
                "-6.35pp", "不预测涨跌方向", "本标的相对板块"):
        assert key in html, key


def test_overview_page():
    from report.visual import render_overview
    snap1, snap2 = _snap(), _snap(spot=728.0)
    snap2["ticker"] = "QQQ"
    html = render_overview([
        {"ticker": "SPY", "snap": snap1, "radar": {"triggered": [], "event_window": {"flags": ["CLEAN"], "window_days": 5}, "checked": ["A", "B1", "B2", "C"]}, "href": "tickers/SPY.html"},
        {"ticker": "QQQ", "snap": snap2, "radar": {"triggered": [{"setup_id": "B1"}], "event_window": {"flags": ["CLEAN"]}}, "href": "tickers/QQQ.html"},
    ], date_label="2026-12-31")
    assert "多标的总览" in html and "tickers/SPY.html" in html and "tickers/QQQ.html" in html
    assert "机会雷达：空" in html and "观察 B1" in html
    assert "快照时点" in html and "ov-ts" not in html


def test_prev_close_line():
    snap = _snap()
    html = render_visual(snap, ticker="SPY", history=[snap], radar=None, prev_close=729.61)
    assert "前收 729.61" in html and "较前收" in html
    assert "较开盘" not in html


def test_overview_priority_order():
    from report.visual import PRIORITY_TICKERS, render_overview
    assert PRIORITY_TICKERS == ["SPY", "QQQ", "IWM", "SOXX", "GDX", "SLV"]
    names = ["ZZZZ", "SLV", "GDX", "AAPL", "SOXX", "IWM", "QQQ", "SPY", "MSTR"]
    entries = [{"ticker": t, "snap": _snap(), "radar": None, "href": f"tickers/{t}.html"} for t in names]
    html = render_overview(entries, date_label="2026-12-31")
    pos = [html.index(f'data-ticker="{t}"') for t in ["SPY", "QQQ", "IWM", "SOXX", "GDX", "SLV", "AAPL", "MSTR", "ZZZZ"]]
    assert pos == sorted(pos), pos


def test_env_section_sector_na_states():
    snap = _snap()
    snap["context"].update({
        "vix_percentile_1y": 57.1, "vix_term_structure": "CONTANGO",
        "sector_mapping_status": "NO_SECTOR_PROXY",
    })
    html = render_visual(snap, ticker="SPY", history=[snap], radar=None)
    assert "N/A（无可靠板块代理）" in html
    snap["context"]["sector_mapping_status"] = "INSUFFICIENT_DATA"
    html2 = render_visual(snap, ticker="SPY", history=[snap], radar=None)
    assert "N/A（数据不足）" in html2
    html3 = render_visual(_snap(), ticker="SPY", history=[], radar=None)
    assert "本快照未提供新增字段（N/A）" in html3


def _fake_chain_stats(cw_premium=0.01, cw_vol=50.0, pw_premium=0.5, pw_vol=5000.0):
    return {
        "contracts": {
            "2026-12-31|750.0000|call": {"oi": 1000.0, "vol": cw_vol, "mid": cw_premium},
            "2026-12-31|745.0000|call": {"oi": 1000.0, "vol": 1401.0, "mid": 0.045},
            "2026-12-31|730.0000|put": {"oi": 1000.0, "vol": pw_vol, "mid": pw_premium},
        },
        "strikes": {
            "750.0000|call": {"oi": 353580.0, "vol": cw_vol, "wmid": cw_premium, "near": ("2026-12-31", 40000.0, cw_vol, cw_premium)},
            "730.0000|put": {"oi": 40000.0, "vol": pw_vol, "wmid": pw_premium, "near": ("2026-12-31", 1000.0, pw_vol, pw_premium)},
        },
    }


def test_lottery_noise_flag_in_visual():
    snap = _snap()
    snap["location"]["call_wall"] = 750.0
    snap["location"]["call_wall_class"] = "WEAK"
    snap["location"]["walls_v1"]["call"]["classification"] = "WEAK"
    cs = _fake_chain_stats(cw_premium=0.01, cw_vol=50.0)
    html = render_visual(snap, ticker="SPY", history=[snap], radar=None, chain_stats=cs)
    assert "彩票/噪音" in html and "不计入有效墙位" in html
    assert "成交 50" in html and "权利金 $0.01" in html


def test_valid_wall_shows_volume_and_premium():
    snap = _snap()
    snap["location"]["call_wall"] = 750.0
    snap["location"]["walls_v1"]["call"]["classification"] = "PRIMARY"
    cs = _fake_chain_stats(cw_premium=2.5, cw_vol=50000.0)
    html = render_visual(snap, ticker="SPY", history=[snap], radar=None, chain_stats=cs)
    assert "成交 50,000" in html and "权利金 $2.50" in html
    assert "750 为彩票/噪音" not in html


def test_no_chain_stats_shows_na():
    snap = _snap()
    html = render_visual(snap, ticker="SPY", history=[snap], radar=None, chain_stats=None)
    assert "无链快照可读" in html


def test_state_narrative_in_state_card():
    import re
    from report.visual import _state_narrative
    snap = _snap()
    html = render_visual(snap, ticker="SPY", history=[snap], radar=None)
    assert "state-story" in html and "解读 · 规则合成" in html
    assert "IV Rank" in html and "结构上" in html
    narr = _state_narrative(snap)
    assert narr["tone"] in ("warn", "watch", "calm")
    assert "方向倾向" in narr["text"]
    # 解读段是解释性文字，正文不出现数字（数字留给五问行）
    assert not re.search(r"\d", narr["text"]), narr["text"]


def test_state_narrative_warn_when_vol_signals_align():
    from report.visual import _state_narrative
    snap = _snap()
    snap["regime"].update({"trend": "DOWN", "gamma": "NEGATIVE", "age": 1, "transition": "SWITCH"})
    snap["momentum"].update({
        "iv_momentum_1d": 3.2, "atm_iv": 0.301, "iv_rank": 82.0, "skew": 3.4,
        "skew_momentum": 1.8, "term_ratio": 1.42, "term_structure_momentum": -0.12,
        "price_momentum": -0.012,
    })
    snap["confirmation"].update({"price_break": True, "iv_surge": True, "skew_surge": True})
    snap["location"]["flip_primary"] = 740.0
    snap["zero_dte"]["expected_move_pct"] = 1.6
    snap["forward"]["expirations"][0].update({"expmove_pct": 3.2, "dte": 1, "atm_iv": 0.30})
    narr = _state_narrative(snap)
    assert narr["tone"] == "warn", narr
    for key in ("波动率定价正在升温", "值得警惕的波动率环境", "价格破位", "Skew", "期限比", "方向倾向中性偏 bear"):
        assert key in narr["text"], key


def test_state_narrative_evening_has_no_0dte_and_flags_roll():
    """晚报快照没有 zero_dte：解读不能冒充 0DTE，且要承认换月对环比读数的干扰。"""
    from report.visual import _state_narrative, _vol_metrics
    cur = _snap()
    cur["session"] = "evening"
    cur["zero_dte"] = None
    cur["momentum"].update({
        "iv_momentum_1d": -2.1, "atm_iv": 0.094, "iv_rank": 19.0, "skew_momentum": -0.3,
        "term_ratio": 1.56, "term_structure_momentum": 0.45, "price_momentum": -0.006,
    })
    cur["confirmation"]["price_break"] = False
    cur["p3"]["iv_rv"].update({"ratio_5d": 1.227, "ratio_20d": 0.426})
    cur["forward"]["expirations"][0].update({"expiration": "2027-01-04", "dte": 4, "expmove_pct": 0.8, "atm_iv": 0.094})
    prev = _snap()  # 上一场（晨报）首档是当日 0DTE
    prev["zero_dte"]["expiration"] = "2026-12-31"
    narr = _state_narrative(cur, history=[prev, cur])
    mt = _vol_metrics(cur)
    assert mt["has_0dte"] is False and mt["label0"].startswith("下一档")
    assert "0DTE" not in narr["text"], narr["text"]
    assert "换" in narr["text"] and ("到期" in narr["text"] or "换月" in narr["text"])
    assert "值得警惕" not in narr["text"] or narr["tone"] == "warn"
    # 同期限比较用 ratio_5d/ratio_20d（1.227 → 略高于；0.426 → 明显低于）
    assert "过去二十日" in narr["text"]
    # 此前误写的“短端贵、远端不贵”不应再出现
    assert "短端贵" not in narr["text"] and "远端不贵" not in narr["text"]


def test_state_narrative_event_window_caveat():
    from report.visual import _state_narrative
    snap = _snap()
    snap["p3"]["event_flag"] = {"flags": ["FOMC"], "window_days": 5}
    narr = _state_narrative(snap)
    assert "不可直接比较" in narr["text"]

