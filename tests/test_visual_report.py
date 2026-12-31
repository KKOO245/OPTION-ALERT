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
