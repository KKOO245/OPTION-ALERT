# -*- coding: utf-8 -*-
"""晨报渲染（P0.3 规格 v1）：对比区 + 每标的展开块 + 注解 + Setup/Gate 状态。"""

from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, List, Optional

from engine.annotations import event_card, options_annotation
from engine.gate import gate_pipeline
from report.format import fmt, ticker_heading


def _trading_gap(a_date: str, b_date: str) -> int:
    """两个日期之间的工作日数（不含两端），与 Episode 聚类口径一致。"""
    from datetime import date, timedelta

    try:
        a = date.fromisoformat(a_date[:10])
        b = date.fromisoformat(b_date[:10])
    except (TypeError, ValueError):
        return 0
    if b <= a:
        return 0
    n = 0
    d = a
    while True:
        d += timedelta(days=1)
        if d >= b:
            break
        if d.weekday() < 5:
            n += 1
    return n


def _distance(spot: float, level: Optional[float]) -> Optional[float]:
    if spot is None or level is None:
        return None
    return (spot / level - 1.0) * 100.0


def _pct_rank(value: Any, series: Any) -> Optional[float]:
    """百分位：序列中小于等于 value 的比例 ×100；value/序列缺失返回 None。"""
    if value is None or series is None:
        return None
    try:
        v = float(value)
        vals = [float(x) for x in series if x is not None and x == x]
    except (TypeError, ValueError):
        return None
    if not vals:
        return None
    return sum(1 for x in vals if x <= v) / len(vals) * 100.0


def _load_oi_history(ticker: str) -> Optional[Any]:
    """加载 15 年 OI 结构历史（lambdaclass 口径）；缺失/损坏返回 None，不阻塞报告。"""
    try:
        import pandas as pd
        from pathlib import Path

        p = Path(__file__).resolve().parent.parent / "data" / "oi_history" / f"{ticker}.csv"
        if not p.exists():
            return None
        df = pd.read_csv(p)
        return df if not df.empty else None
    except Exception:  # noqa: BLE001
        return None


def _oi_percentile_line(snapshot: Dict[str, Any]) -> Optional[str]:
    """SPY/QQQ 的 15 年 OI 历史分位（lambdaclass 全链口径）：净 GEX + 近端 P/C OI。

    - GEX 为带符号美元口径，分位反映"当前 GEX 相对 2008-2025 分布的位置"；
    - 近端 P/C OI 与报告 OI比 同口径（≤7D）；
    - 快照缺失对应字段（如旧版无 p3.gex）时只显示有数据的那部分，不编造。
    """
    ticker = (snapshot.get("ticker") or "").upper()
    if ticker not in ("SPY", "QQQ"):
        return None
    df = _load_oi_history(ticker)
    if df is None:
        return None
    p3 = snapshot.get("p3") or {}
    gex = (p3.get("gex") or {}).get("net_gex")
    pc = (snapshot.get("momentum") or {}).get("pc_oi_ratio")
    gex_pct = _pct_rank(gex, df.get("net_gex")) if "net_gex" in df.columns else None
    pc_pct = _pct_rank(pc, df.get("pcr_oi_near")) if "pcr_oi_near" in df.columns else None
    parts = []
    if gex_pct is not None:
        parts.append(f"GEX {gex_pct:.0f}%")
    if pc_pct is not None:
        parts.append(f"P/C OI(近端) {pc_pct:.0f}%")
    if not parts:
        return None
    return "   ⇒ 历史分位（15年 lambdaclass 全链口径）: " + " ｜ ".join(parts)


def _pcr_side_txt(v: float) -> str:
    """P/C OI 存量方向描述（与注解口径一致：低=Call 重，高=Put 重）。"""
    if v <= 0.80:
        return "Call 侧明显更重"
    if v < 1.0:
        return "接近均衡略偏 Call"
    if v <= 1.20:
        return "接近均衡略偏 Put"
    return "Put 侧明显更重"


def _pct_zone_txt(pct: float) -> str:
    if pct <= 25:
        return "低位"
    if pct >= 75:
        return "高位"
    return "中位"


def _occ_macro_lines() -> List[str]:
    """全市场 P/C OI（OCC 结算口径，前一交易日）：主行 + 下方量化解读行。
    解读只复述主行的数值/分位（方向描述 + 历史区间），不添加主行之外的信息。"""
    try:
        import pandas as pd
        from pathlib import Path

        p = Path(__file__).resolve().parent.parent / "data" / "oi_history" / "OCC_DAILY.csv"
        if not p.exists():
            return []
        df = pd.read_csv(p)
        if df.empty or "equity_pcr_oi" not in df.columns:
            return []
        df = df.dropna(subset=["equity_pcr_oi"]).reset_index(drop=True)
        if df.empty:
            return []
        last = df.iloc[-1]
        date = str(last["date"])[5:]  # YYYY-MM-DD → MM-DD
        eq = float(last["equity_pcr_oi"])
        eq_pct = _pct_rank(eq, df["equity_pcr_oi"])
        parts = [
            f"Equity {eq:.2f}（分位 {eq_pct:.0f}%）"
            if eq_pct is not None else f"Equity {eq:.2f}"
        ]
        quant = []
        if eq_pct is not None:
            quant.append(
                f"⇒ 全市场个股期权存量 Put/Call = {eq:.2f}，{_pcr_side_txt(eq)}，"
                f"{len(df)} 个结算日中只高于 {eq_pct:.0f}% 的交易日，处于历史{_pct_zone_txt(eq_pct)}区间"
            )
        if "index_pcr_oi" in df.columns:
            idx = last.get("index_pcr_oi")
            if idx is not None and idx == idx:
                idx = float(idx)
                idx_pct = _pct_rank(idx, df["index_pcr_oi"])
                parts.append(
                    f"Index {idx:.2f}（分位 {idx_pct:.0f}%）"
                    if idx_pct is not None else f"Index {idx:.2f}"
                )
                if idx_pct is not None:
                    quant.append(
                        f"⇒ 全市场指数期权存量 Put/Call = {idx:.2f}，{_pcr_side_txt(idx)}，"
                        f"{len(df)} 个结算日中只高于 {idx_pct:.0f}% 的交易日，处于历史{_pct_zone_txt(idx_pct)}区间"
                    )
        return [f"全市场 P/C OI（OCC 结算 {date}，2023-06 以来）: " + " ｜ ".join(parts)] + quant
    except Exception:  # noqa: BLE001
        return []


def _options_block(snapshot: Dict[str, Any]) -> List[str]:
    m = snapshot.get("momentum") or {}
    rank = m.get("iv_rank")
    if rank is None:
        rank_txt = "— (历史不足)"
    else:
        rank_txt = f"{rank * 100:.0f}%" if rank <= 1 else f"{rank:.0f}%"
    expmove = m.get("expected_move_pct")
    expmove_txt = f"±{fmt(expmove, 1)}%" if expmove is not None else "N/A"
    fwd = snapshot.get("forward") or {}
    exps = fwd.get("expirations") or []
    if exps:
        # 与 ExpMove 期限化行同源：用最近期限的期限化值，避免"近端"双口径打架
        ev0 = exps[0].get("expmove_pct")
        if ev0 is None:
            cp, pp = exps[0].get("atm_call_price"), exps[0].get("atm_put_price")
            if cp is not None and pp is not None and snapshot.get("spot"):
                ev0 = round((float(cp) + float(pp)) / float(snapshot["spot"]) * 100.0, 2)
        if ev0 is not None:
            expmove_txt = f"±{ev0:.1f}%（近端）"
        elif expmove is not None:
            expmove_txt = f"±{fmt(expmove, 1)}%"
    skew = m.get("skew")
    skew_txt = f"{fmt(skew, 1)}pp" if skew is not None else "N/A"
    line = (
        f"Options: P/C成交量 {fmt(m.get('pc_ratio'), 2)} | OI比 {fmt(m.get('pc_oi_ratio'), 2)} | "
        f"ATM IV {fmt_pct_safe(m.get('atm_iv'))} | Skew {skew_txt} | "
        f"Term {fmt(m.get('term_ratio'), 2)} | ExpMove {expmove_txt} | Rank {rank_txt}"
    )
    lines = [line]
    # 量化视角综合解读（Options 行后）：纯规则、可溯源、不输出方向
    try:
        from src.quant_summary import hist_quant_line, options_quant

        _root = Path(__file__).resolve().parent.parent
        q = options_quant(m)
        if q:
            lines.append(q)
    except Exception:  # noqa: BLE001
        pass
    for a in options_annotation(m.get("pc_ratio"), m.get("pc_oi_ratio")):
        lines.append("   ⇒ " + a)
    hist = _oi_percentile_line(snapshot)
    if hist:
        lines.append(hist)
    try:
        hq = hist_quant_line(snapshot, _root)
        if hq:
            lines.append(hq)
    except Exception:  # noqa: BLE001
        pass
    # ExpMove 期限化（expmove_v1）：逐结算日独立计算，杜绝单值混用期限
    exp_parts = []
    for e in exps:
        ev = e.get("expmove_pct")
        if ev is None:
            # 旧快照兜底：用 ATM C/P 与 spot 现算（与 expmove_v1 同公式）
            cp, pp = e.get("atm_call_price"), e.get("atm_put_price")
            if cp is not None and pp is not None and snapshot.get("spot"):
                ev = round((float(cp) + float(pp)) / float(snapshot["spot"]) * 100.0, 2)
        if ev is not None:
            exp_parts.append(f"{e['expiration'][5:]}（{e.get('dte', '?')}D）±{ev:.1f}%")
    if exp_parts:
        lines.append("   ExpMove 期限化（expmove_v1）: " + " ｜ ".join(exp_parts))
    return lines


def fmt_pct_safe(v: Any) -> str:
    if v is None:
        return "N/A"
    return f"{v * 100:.1f}%"


def _structure_block(
    snapshot: Dict[str, Any],
    gex: Optional[float] = None,
    gex_change: Optional[float] = None,
    prev_snapshot: Optional[Dict[str, Any]] = None,
) -> List[str]:
    loc = snapshot.get("location") or {}
    spot = snapshot.get("spot")
    # GEX 数值优先用调用方传入；未传时从快照 p3.gex 兜底（全链重定价结果）
    p3g = ((snapshot.get("p3") or {}).get("gex") or {})
    if gex is None:
        gex = p3g.get("net_gex")
    # GEX Change vs 上次快照：前快照也有 p3.gex 时计算
    if gex_change is None and gex is not None and prev_snapshot is not None:
        prev_gex = ((prev_snapshot.get("p3") or {}).get("gex") or {}).get("net_gex")
        if prev_gex is not None:
            gex_change = gex - prev_gex
    lines = ["🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）"]
    gamma = (snapshot.get("regime") or {}).get("gamma", "UNKNOWN")
    gex_txt = f"GEX(存量) {fmt(gex, 0)}" if gex is not None else "GEX(存量) N/A"
    chg_txt = f"GEX Change vs 上次快照 {fmt(gex_change, 0)}" if gex_change is not None else "GEX Change N/A"
    flip_status = loc.get("flip_status")
    flip_reason = loc.get("flip_reason")
    flip_candidates = loc.get("flip_candidates") or loc.get("flip_levels") or []
    flip_primary = loc.get("flip_primary")
    if flip_candidates:
        shown = flip_candidates[:5]
        cand_txt = " / ".join(f"{f:.2f}" for f in shown)
        if len(flip_candidates) > 5:
            cand_txt += f" …共{len(flip_candidates)}个"
        if flip_primary is not None and flip_status == "PRIMARY":
            flip_txt = f"Primary Flip: {flip_primary:.2f}（PRIMARY，全链重定价 + 覆盖达标）"
        else:
            status_txt = flip_status or "CONDITIONAL"
            flip_txt = f"Candidates {cand_txt} ｜ Primary: N/A（{status_txt}）"
    else:
        flip_txt = flip_status or "N/A"
    lines.append(f"Gamma Regime: {gamma}（模型分类） | {gex_txt} | {chg_txt} | Flip: {flip_txt}")
    p3 = snapshot.get("p3") or {}
    cov = p3.get("coverage") or {}
    eff = cov.get("effective_gex_coverage_pct")
    ivv = cov.get("iv_valid") or {}
    eff_txt = f"{eff:.0f}%（带内）" if eff is not None else "待盘点"
    if ivv:
        iv_txt = (
            f"VALID {ivv.get('VALID', 0)} / LOW {ivv.get('LOW_LIQUIDITY', 0)} / "
            f"INVALID {ivv.get('INVALID', 0)}"
        )
    else:
        iv_txt = "待审计"
    gamma_calc = "全链重定价" if loc.get("flip_source") == "full_chain" else "Top-3 近似"
    lines.append(
        "🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ "
        f"Gamma 口径 {gamma_calc} ｜ Effective GEX 覆盖: {eff_txt} ｜ IV 有效性: {iv_txt}"
    )
    if gamma == "NEGATIVE":
        if gex is not None:
            lines.append("   ⇒ 全链负Gamma，波动易被放大（模型层）")
        else:
            lines.append("   ⇒ Gamma Regime 判定为 NEGATIVE；GEX 数值不可用，不对 Gamma 强度做判断。")
    flips = loc.get("flip_levels") or []
    if loc.get("flip_source") == "full_chain":
        # 全链口径：不再出现 Top-3 近似文案
        cov_short = f"覆盖 {eff:.0f}%" if eff is not None else "覆盖待盘点"
        if flip_primary is not None and flip_status == "PRIMARY":
            lines.append(f"结构观察区: Primary Flip {flip_primary:.2f}（全链重定价，{cov_short}）")
        elif len(flips) >= 2:
            lines.append(f"结构观察区: {flips[0]:.0f}–{flips[1]:.0f}（全链重定价，{cov_short}，CONDITIONAL）")
        elif len(flips) == 1:
            lines.append(f"结构观察区: ≈{flips[0]:.0f}（全链重定价，{cov_short}，CONDITIONAL）")
        else:
            lines.append(f"结构观察区: {flip_status or 'N/A'}")
    elif len(flips) >= 2:
        lines.append(
            f"结构观察区: {flips[0]:.0f}–{flips[1]:.0f}"
            "（局部 Gamma 切换，低置信；Top-3 近似，需全链重定价验证）"
        )
    elif len(flips) == 1:
        lines.append(
            f"结构观察区: ≈{flips[0]:.0f}"
            "（局部 Gamma 切换，低置信；Top-3 近似，需全链重定价验证）"
        )
    else:
        lines.append(f"结构观察区: {flip_status or 'N/A'}")
    cw, pw = loc.get("call_wall"), loc.get("put_wall")
    cw_cls, pw_cls = loc.get("call_wall_class"), loc.get("put_wall_class")
    if cw or pw:
        parts = []
        if pw:
            parts.append(f"Put Wall {fmt(pw, 0)}（{_wall_label(spot, pw, pw_cls)}）")
        if cw:
            parts.append(f"Call Wall {fmt(cw, 0)}（{_wall_label(spot, cw, cw_cls)}）")
        lines.append(" | ".join(parts))
    # 最近结构参考：离现价最近的结构位（Wall / Flip 候选），一行给结论
    cands = []
    if pw:
        cands.append(("Put Wall", pw))
    if cw:
        cands.append(("Call Wall", cw))
    for f in flip_candidates:
        cands.append(("Flip", f))
    if cands and spot is not None:
        name, lvl = min(cands, key=lambda x: abs(spot / float(x[1]) - 1.0))
        lines.append(f"最近结构参考: {name} {lvl:.0f}（{_dist_label(spot, lvl)}）")
    # 量化视角（结构区块底部）：GEX 程度 × 日内变化 × 相对 Flip
    try:
        from src.quant_summary import gex_quant_line

        _root = Path(__file__).resolve().parent.parent
        gq = gex_quant_line(snapshot, prev_snapshot, _root)
        if gq:
            lines.append(gq)
    except Exception:  # noqa: BLE001
        pass
    return [l for l in lines if l]


def _dist_str(v: Optional[float]) -> str:
    return "N/A" if v is None else f"{v:+.1f}%"


def _dist_label(spot: Optional[float], level: Optional[float]) -> str:
    """结构位相对现价的明确方向标签：口径 (spot/level - 1) × 100。"""
    dist = _distance(spot, level)
    if dist is None:
        return "N/A"
    if dist >= 0:
        return f"现价高于该位 {dist:.1f}%"
    return f"现价低于该位 {abs(dist):.1f}%"


def _wall_label(spot: Optional[float], level: Optional[float], cls: Optional[str]) -> str:
    """Wall 显示标签：WEAK 结构标注"弱结构｜"，PRIMARY/REMOTE 不加（REMOTE 已不在显示值里）。"""
    base = _dist_label(spot, level)
    return ("弱结构｜" + base) if cls == "WEAK" else base


def _structure_interpretation(snapshot: Dict[str, Any]) -> List[str]:
    loc = snapshot.get("location") or {}
    spot = snapshot.get("spot")
    mp = (snapshot.get("context") or {}).get("max_pain")
    cw, pw = loc.get("call_wall"), loc.get("put_wall")
    cw_cls, pw_cls = loc.get("call_wall_class"), loc.get("put_wall_class")
    lines = ["🧭 结构解读（全部依赖上方假设）"]

    def _side(level) -> str:
        """按现价相对位置定上/下：level ≤ spot → 下方（支撑侧），否则上方（压力侧）。"""
        try:
            return "下方" if float(level) <= float(spot) else "上方"
        except (TypeError, ValueError):
            return "上方"

    downs, ups = [], []
    if pw:
        (downs if (spot is None or _side(pw) == "下方") else ups).append(
            f"{fmt(pw, 0)}（Put Wall{('，弱结构' if pw_cls == 'WEAK' else '')}）"
        )
    if mp:
        (downs if (spot is not None and _side(mp) == "下方") else ups).append(
            f"{fmt(mp, 0)}（MaxPain，仅结算参考）"
        )
    if cw:
        (downs if (spot is not None and _side(cw) == "下方") else ups).append(
            f"{fmt(cw, 0)}（Call Wall{('，弱结构' if cw_cls == 'WEAK' else '')}）"
        )
    # Max Pain 独立显示：任一参考位存在即渲染整行（不再被 Put Wall 是否存在绑架）
    if downs or ups:
        parts = []
        if downs:
            parts.append("下方 " + " / ".join(downs))
        if ups:
            parts.append("上方 " + " / ".join(ups))
        lines.append("• 支撑/压力参考：" + "；".join(parts) + "。")
    flips = loc.get("flip_levels") or []
    if flips:
        ref = (loc.get("flip_primary") or flips[0])
        if loc.get("flip_source") == "full_chain":
            p3 = snapshot.get("p3") or {}
            cov = p3.get("coverage") or {}
            eff = cov.get("effective_gex_coverage_pct")
            cov_txt = f"覆盖 {eff:.0f}%" if eff is not None else "覆盖待盘点"
            lines.append(f"• Gamma 区域：切换参考 {ref:.0f}（全链重定价，{cov_txt}）。")
        else:
            lines.append(f"• Gamma 区域：切换参考 {ref:.0f}（Top-3 近似，需全链重定价验证）。")
    lines.append(
        "• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；"
        "实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。"
    )
    lines.append("• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。")
    return lines


def _setup_block(setup_status: Optional[Dict[str, Any]], vol_env: Optional[Dict[str, Any]] = None) -> List[str]:
    if not setup_status:
        return ["Setup: 今日无 Setup 触发（机械检查全部 Setup）"]
    core = setup_status.get("core", {})
    conf = setup_status.get("confirmation", {})
    lines = [
        f"Setup {setup_status.get('setup_id')} {setup_status.get('version', '')} — Core Conditions",
        f"Price Regime {core.get('trend', '?')} | Location {core.get('location', '?')} | Gamma Regime {core.get('gamma', '?')}",
        f"Confirmation: ✓ {conf.get('satisfied', 0)} ｜ ✗ {conf.get('rejected', 0)} ｜ ? {conf.get('unknown', 0)}"
        + (f"（? {', '.join(conf.get('unknown_fields', []))}）" if conf.get("unknown_fields") else ""),
    ]
    q = setup_status.get("qualification")
    if q:
        lift = q.get("oos_lift_pp")
        lift_txt = f"{fmt(lift, 1)}pp" if lift is not None else "N/A"
        lines.append(f"验证状态: N={q.get('n_episodes', 'N/A')} ｜ OOS Lift {lift_txt} ｜ CI 下界 {fmt(q.get('ci_lower'), 2)}")
    card = setup_status.get("validation_card")
    if card and card.get("n"):
        rate_txt = f"{card['rate']*100:.1f}%" if card.get("rate") is not None else "N/A"
        ci = card.get("ci") or (None, None)
        ci_txt = f"（95% CI {ci[0]*100:.1f}%-{ci[1]*100:.1f}%）" if ci[0] is not None else ""
        base_txt = f"{card['matched_base_rate']*100:.1f}%" if card.get("matched_base_rate") is not None else "N/A"
        lift = card.get("lift_pp")
        lift_txt2 = f"{lift:+.1f}pp" if lift is not None else "N/A"
        lines.append(
            f"历史验证卡（独立Episode）: 命中率 {rate_txt}{ci_txt} ｜ 同标的×月基率 {base_txt} ｜ 超额 {lift_txt2}"
        )
        lines.append(f"证据等级: {card.get('evidence', '观察级')}")
    pt = setup_status.get("primary_target")
    if pt:
        lines.append(f"Target: {pt.get('metric')} {pt.get('direction')} {pt.get('threshold')} — PENDING（evaluation date 待窗口结束）")
    st = setup_status.get("status")
    if st:
        lines.append(f"Status: {st}")
    label = None
    if isinstance(vol_env, dict):
        label = (vol_env.get("regime") or {}).get("label")
    if label and label != "INSUFFICIENT_DATA":
        lines.append(f"环境: Vol {label}（仅环境标签，不参与计票）")
    return lines


def _activity_block(
    events: Optional[List[Dict[str, Any]]],
    stale_note: Optional[str] = None,
    snapshot: Optional[Dict[str, Any]] = None,
) -> List[str]:
    lines = ["🔺 Activity（事实层，方向 Unknown）"]
    if stale_note:
        lines.append(f"- ⚠️ {stale_note}")
    if events is None:
        lines.append("- Activity 数据缺失（analytics 未提供），不猜测")
        return lines
    if not events:
        lines.append("- 无中高变动事件（全部低等级）")
        return lines
    for ev in events:
        exp = ev.get("expiration") or "?"
        exp_txt = exp[5:] if isinstance(exp, str) and len(exp) >= 10 else str(exp)
        side = "P" if ev.get("type") == "put" else "C"
        lines.extend(
            event_card(
                f"{exp_txt} {ev.get('strike', '?')}{side}",
                ev.get("volume"),
                ev.get("oi_prev"),
                ev.get("open_interest"),
                has_prev_vol=ev.get("volume_prev") is not None,
                last_price=ev.get("last_price"),
                vol_source=ev.get("volume_source"),
            )
        )
    # 量化视角（Activity 底部）：事件模式汇总/分层/尾部对冲特征
    try:
        from src.quant_summary import activity_quant

        aq = activity_quant(events, (snapshot or {}).get("spot"))
        if aq:
            lines.append(aq)
    except Exception:  # noqa: BLE001
        pass
    return lines


def _event_differential_lines(
    snapshot: Dict[str, Any],
    event_dates: Optional[List[Dict[str, Any]]],
) -> List[str]:
    from report.highlight import event_differential

    diff = event_differential(snapshot, event_dates)
    if diff is None:
        return []
    return [
        f"📅 事件差分（观察，非因果）: {diff['expiration'][5:]}（{diff['dte']}D）ATM IV "
        f"{diff['covered_iv_pct']:.1f}% vs {diff['control_expiration'][5:]} "
        f"{diff['control_iv_pct']:.1f}%（差 {diff['diff_pp']:+.1f}pp）——覆盖 {diff['events']}",
        "   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）",
        "",
    ]


def _data_quality_line(snapshot: Dict[str, Any]) -> Optional[str]:
    dq = snapshot.get("data_quality") or {}
    if not dq:
        return None
    parts = []
    for k, label in (
        ("market_data", "行情"),
        ("options_structure", "期权结构"),
        ("flow", "流向"),
        ("dealer_mechanism", "做市商机制"),
    ):
        if dq.get(k):
            parts.append(f"{label} {dq[k]}")
    if not parts:
        return None
    return (
        "数据质量: " + " ｜ ".join(parts)
        + " —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。"
    )


_TERM_ZH = {
    "CONTANGO": "正向（近月低于远月）",
    "BACKWARDATION": "倒挂（近月高于远月）",
    "FLAT": "平坦",
}


def _env_background_lines(market: Dict[str, Any]) -> List[str]:
    """免费环境背景字段（仅描述波动/风险状态，不判方向）。"""
    parts: List[str] = []
    sr = market.get("spy_return")
    qr = market.get("qqq_return")
    if sr is not None or qr is not None:
        rets = []
        if sr is not None:
            rets.append(f"SPY {float(sr) * 100:+.2f}%")
        if qr is not None:
            rets.append(f"QQQ {float(qr) * 100:+.2f}%")
        parts.append("1D " + " / ".join(rets))
    term = market.get("vix_term_structure")
    ratio = market.get("vix_term_ratio_3m")
    if term or ratio is not None:
        t = f"VIX期限 {_TERM_ZH.get(term, term or 'N/A')}"
        if ratio is not None:
            t += f"（VIX/VIX3M {float(ratio):.3f}"
            pct = market.get("vix_term_percentile_1y")
            if pct is not None:
                t += f"，近1年分位 {float(pct):.0f}%"
            t += "）"
        parts.append(t)
    if market.get("vix9d") is not None and market.get("vix3m") is not None:
        parts.append(f"VIX9D {float(market['vix9d']):.2f} / VIX3M {float(market['vix3m']):.2f}")
    if market.get("vvix") is not None:
        t = f"VVIX {float(market['vvix']):.1f}"
        pct = market.get("vvix_percentile_1y")
        if pct is not None:
            t += f"（近1年分位 {float(pct):.0f}%）"
        parts.append(t)
    if market.get("skew_index") is not None:
        t = f"SKEW {float(market['skew_index']):.1f}"
        pct = market.get("skew_percentile_1y")
        if pct is not None:
            t += f"（近1年分位 {float(pct):.0f}%）"
        parts.append(t)
    if market.get("us10y") is not None:
        parts.append(f"10Y {float(market['us10y']):.2f}%")
    if market.get("dxy") is not None:
        t = f"DXY {float(market['dxy']):.2f}"
        dr = market.get("dxy_return_1d")
        if dr is not None:
            t += f"（1D {float(dr) * 100:+.2f}%）"
        parts.append(t)
    if not parts:
        return []
    return [
        "环境背景（描述性，不判方向）: " + " ｜ ".join(parts),
        "⇒ 以上仅描述波动/风险状态，不预测涨跌方向，不进入 Direction Edge。",
    ]


def _context_background_line(snapshot: Dict[str, Any]) -> List[str]:
    """单标的相对板块强弱（多窗口描述；无可靠代理明确 N/A，不作方向信号）。"""
    ctx = snapshot.get("context") or {}
    status = ctx.get("sector_mapping_status")
    parts: List[str] = []
    if status == "NO_SECTOR_PROXY":
        parts.append("相对板块 N/A（无可靠板块代理）")
    elif ctx.get("sector_etf") and ctx.get("sector_relative_pp") is not None:
        wins = [f"1D {float(ctx['sector_relative_pp']):+.2f}pp"]
        if ctx.get("sector_relative_5d_pp") is not None:
            wins.append(f"5D {float(ctx['sector_relative_5d_pp']):+.2f}pp")
        if ctx.get("sector_relative_20d_pp") is not None:
            wins.append(f"20D {float(ctx['sector_relative_20d_pp']):+.2f}pp")
        parts.append(f"相对 {ctx['sector_etf']} " + " / ".join(wins))
    if not parts:
        return []
    return ["环境背景（描述性，不判方向）: " + " ｜ ".join(parts)]


def market_block(market: Optional[Dict[str, Any]]) -> List[str]:
    """市场环境块（整份报告只出现一次）。"""
    if not market:
        return []
    ve = market.get("vol_environment")
    if isinstance(ve, dict) and (ve.get("vix") or {}).get("value") is not None:
        lines = ["📊 市场环境", ""]
        parts = []
        if market.get("spy") is not None:
            parts.append(f"SPY ${market['spy']:,.2f}")
        if market.get("qqq") is not None:
            parts.append(f"QQQ ${market['qqq']:,.2f}")
        if parts:
            lines.append(" ｜ ".join(parts))
        v = ve["vix"]
        vix_txt = f"VIX {v['value']:.2f}"
        c1 = v.get("change_1d_pct")
        if c1 is not None:
            arrow = "↑" if c1 >= 0 else "↓"
            vix_txt += f" {arrow}{abs(c1):.1f}%"
        c5 = v.get("change_5d_pct")
        if c5 is not None:
            vix_txt += f"（5D {c5:+.1f}%）"
        label = (ve.get("regime") or {}).get("label")
        if label:
            if label == "INSUFFICIENT_DATA":
                vix_txt += " ｜ Vol Regime: INSUFFICIENT_DATA ⚠️"
            else:
                vix_txt += f" ｜ Vol Regime: {label}"
        lines.append(vix_txt)
        fg = market.get("fg_score")
        fg_rating = market.get("fg_rating")
        if fg is not None:
            lines.append(f"CNN 恐惧贪婪 {fg}{'（' + str(fg_rating) + '）' if fg_rating else ''}")
        lines.extend(_occ_macro_lines())
        lines.append("")
        lines.append("⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。")
        lines.extend(_env_background_lines(market))
        if label == "INSUFFICIENT_DATA":
            lines.append("⚠️ Vol Regime unavailable: rule evaluation incomplete.")
        lines.append("")
        return lines
    m = []
    if market.get("spy") is not None:
        m.append(f"SPY ${market['spy']:,.2f}")
    if market.get("vix") is not None:
        m.append(f"VIX {market['vix']:.2f}")
    fg = market.get("fg_score")
    fg_rating = market.get("fg_rating")
    if fg is not None:
        m.append(f"CNN 恐惧贪婪 {fg}{'（' + str(fg_rating) + '）' if fg_rating else ''}")
    out = ["市场背景： " + " ｜ ".join(m)] if m else []
    out.extend(_env_background_lines(market))
    out.extend(_occ_macro_lines())
    if out:
        out.append("")
    return out


_DELTA_POLICY_TXT = {
    "same_source": "同源日环比（HIGH，可作观察依据）",
    "cross_source": "跨源衔接（LOW，仅作参考，不进 Activity）",
    "recovery": "基准重建（CBOE 恢复首日，ΔOI 不计算）",
    "gap": "基准重建（中间有数据缺口，ΔOI 不计算）",
    "same_day": "基准重建（同一交易日重复对比，ΔOI 不计算）",
    "non_trading_day": "非交易日（ΔOI 不计算）",
    "no_baseline": "无基线（ΔOI 不计算）",
}


def _data_as_of_line(snapshot: Dict[str, Any]) -> List[str]:
    """数据来源行：写明数据源 + 源文档时间戳 + ΔOI 口径，供一眼判断可信度。"""
    src = snapshot.get("data_source")
    doc_ts = snapshot.get("data_doc_ts")
    stale = snapshot.get("data_stale")
    pol = (snapshot.get("delta_policy") or {}).get("policy")
    if src or doc_ts:
        if stale:
            ts_txt = f"（CBOE 源文档冻结于 {str(doc_ts)[:16]}）" if doc_ts else "（CBOE 文档冻结）"
            line = f"📌 数据源：{src or '?'}{ts_txt} —— 已自动降级"
        else:
            ts_txt = f"（源文档 {str(doc_ts)[:16]}）" if doc_ts else ""
            line = f"📌 数据源：{src or 'CBOE'}{ts_txt}"
        if pol:
            line += f" ｜ ΔOI 口径：{_DELTA_POLICY_TXT.get(pol, pol)}"
        return [line, ""]
    # 旧快照兼容（无来源字段）
    v = snapshot.get("data_as_of")
    if not v:
        return []
    snap_day = (snapshot.get("created_at") or "")[:10]
    if str(v) == snap_day:
        return [f"📌 数据来源：全部更新自 {v}", ""]
    return [f"📌 数据来源：无更新，来源自 {v}", ""]


def calendar_block(calendar: Optional[List[str]]) -> List[str]:
    """宏观日历块（整份报告只出现一次）。"""
    if not calendar:
        return []
    return ["## 📅 本周重要美国宏观日历（仅【高】，美东时间）"] + list(calendar) + [""]


def _vol_env(snapshot: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    return (snapshot.get("context") or {}).get("vol_environment")


def _day_range(snapshot: Dict[str, Any]) -> Optional[str]:
    """当日高/低（真实数据，随快照保存；缺失则返回 None，不猜测）。"""
    ctx = snapshot.get("context") or {}
    hi = ctx.get("day_high")
    lo = ctx.get("day_low")
    if hi is None or lo is None:
        return None
    try:
        return f" ｜ 今日高 {float(hi):.2f} ｜ 低 {float(lo):.2f}"
    except (TypeError, ValueError):
        return None


def _vix_spread_line(snapshot: Dict[str, Any]) -> Optional[str]:
    """IV–VIX Spread（Proxy）：近月 ATM IV − VIX，只在 Setup 触发时显示。"""
    ctx = snapshot.get("context") or {}
    ve = ctx.get("vol_environment") or {}
    vix = (ve.get("vix") or {}).get("value")
    if vix is None:
        vix = ctx.get("vix")
    atm_iv = (snapshot.get("momentum") or {}).get("atm_iv")
    if atm_iv is None or vix is None:
        return None
    try:
        spread_pp = (float(atm_iv) - float(vix) / 100.0) * 100.0
    except (TypeError, ValueError):
        return None
    return (
        f"   ⇒ IV–VIX Spread: {spread_pp:+.1f}pp*"
        "（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）"
    )


def _fwd_k(v, signed: bool = True) -> str:
    if v is None:
        return "N/A"
    a = abs(float(v))
    if a >= 100:
        sign = "+" if signed and float(v) >= 0 else ""
        return f"{sign}{float(v) / 1000.0:.1f}k"
    sign = "+" if signed and float(v) >= 0 else ""
    return f"{sign}{float(v):.0f}"


def _fwd_money(v) -> str:
    if v is None:
        return "N/A"
    a = abs(float(v))
    if a >= 1e6:
        return f"${float(v) / 1e6:.2f}M"
    if a >= 1e3:
        return f"${float(v) / 1e3:.1f}k"
    return f"${float(v):.0f}"


def _fwd_shares(v) -> str:
    if v is None:
        return "N/A"
    a = abs(float(v))
    if a >= 1e6:
        return f"{float(v) / 1e6:.1f}M shares"
    if a >= 1e3:
        return f"{float(v) / 1e3:.0f}k shares"
    return f"{float(v):.0f} shares"


def _fnum(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


def _rankpct(rank):
    r = _fnum(rank)
    if r is None:
        return None
    return r * 100.0 if r <= 1.0 else r


def _is_low_relevance(t: Dict[str, Any]) -> bool:
    """低相关性/彩票（AND 判据，实证校准 2026-09-01）：权利金名义 <$50k 且 距现价 >10%。
    必须两者同时成立才判彩票：近月档价格低是"标的便宜"不是彩票（不误伤低价股）；
    大额累计名义超阈值 → 不误杀。旧快照 relevance 字段口径不同，一律按行内数据现算。"""
    try:
        from engine.yaml_mini import load

        qs = (load(Path(__file__).resolve().parent.parent / "config" / "thresholds.yaml")
              or {}).get("quant_summary_v1") or {}
        low_k = float(qs.get("notional_low_k", 50.0))
        far_pct = float(qs.get("dist_far_pct", 10.0))
    except Exception:  # noqa: BLE001
        low_k, far_pct = 50.0, 10.0
    notional = t.get("notional")
    dist = t.get("distance_pct")
    return (
        notional is not None and abs(float(notional)) < low_k * 1000.0
        and dist is not None and abs(float(dist)) > far_pct
    )


def _relevant_top(top: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Top ΔOI 只保留有经济相关性的行（彩票/低信息价值不进展示，避免污染排名）。"""
    return [t for t in top if not _is_low_relevance(t)]


def _forward_quant(e: Dict[str, Any], snapshot: Dict[str, Any]) -> Optional[str]:
    """每个 Forward Structure 期限底部的量化解读（只用该期限自身数据 + 快照整体 IV 参照）。"""
    m = snapshot.get("momentum") or {}
    p3 = snapshot.get("p3") or {}
    clauses: List[str] = []
    ci, pi = _fnum(e.get("call_oi")), _fnum(e.get("put_oi"))
    cd, pd_ = _fnum(e.get("call_delta_oi")), _fnum(e.get("put_delta_oi"))
    if ci and pi and ci > 0:
        r = pi / ci
        if r <= 0.85:
            clauses.append("存量 Call 重")
        elif r >= 1.18:
            clauses.append("存量 Put 重")
        else:
            clauses.append("存量两侧均衡")
        if cd is not None and pd_ is not None:
            if r <= 1.0 and pd_ > cd:
                clauses.append("⚠️ 背离：存量 Call 重但当日 Put 增仓更多")
            elif r >= 1.0 and cd > pd_:
                clauses.append("⚠️ 背离：存量 Put 重但当日 Call 增仓更多")
    iv = _fnum(e.get("atm_iv"))
    if iv:
        parts = [f"ATM IV {iv * 100:.1f}%"]
        rank = _rankpct(m.get("iv_rank"))
        if rank is not None:
            parts.append(f"历史 Rank {rank:.0f}%（近端代理）")
        rv20 = _fnum((p3.get("iv_rv") or {}).get("rv_20d"))
        if rv20 and rv20 > 0:
            parts.append(f"IV/RV {iv / rv20:.2f}×（近似）")
        clauses.append("｜".join(parts))
    # 跨期限斜率：该期限 vs 最远有 IV 的期限
    exps = ((snapshot.get("forward") or {}).get("expirations")) or []
    far_iv = None
    for x in exps:
        xiv = _fnum(x.get("atm_iv"))
        if xiv:
            far_iv = xiv
    if iv and far_iv and far_iv > 0 and abs(far_iv - iv) > 1e-9:
        if iv > far_iv:
            clauses.append("期限倒挂（近端 IV > 远月）")
        elif far_iv > iv * 1.05:
            clauses.append("期限正常（远月高于近端）")
    de = _fnum(e.get("delta_exposure"))
    if de is not None:
        clauses.append(f"净 delta 敞口 {'正' if de >= 0 else '负'} {abs(de):,.0f} 股")
    if not clauses:
        return None
    return "量化解读： " + "｜".join(clauses)


def _fwd_l2(e: Dict[str, Any], snapshot: Dict[str, Any]) -> List[str]:
    lines = [f"📆 {e['expiration'][5:]} Forward Structure"]
    parts = [
        f"存量OI: C {_fwd_k(e.get('call_oi'), signed=False)} / P {_fwd_k(e.get('put_oi'), signed=False)}"
    ]
    if e.get("delta_available") is False:
        dpart = "今日变化ΔOI: 不计算（基准重建，见上方口径说明）"
    else:
        dpart = f"今日变化ΔOI: C {_fwd_k(e.get('call_delta_oi'))} / P {_fwd_k(e.get('put_delta_oi'))}"
    new_txt = []
    if e.get("call_new_oi"):
        new_txt.append(f"C {_fwd_k(e['call_new_oi'], signed=False)}")
    if e.get("put_new_oi"):
        new_txt.append(f"P {_fwd_k(e['put_new_oi'], signed=False)}")
    if new_txt:
        dpart += "（新行权价 " + " / ".join(new_txt) + "）"
    parts.append(dpart)
    if e.get("atm_call_price") is not None and e.get("atm_put_price") is not None:
        ap = f"平值价格ATM: C ${fmt(e['atm_call_price'], 2)} / P ${fmt(e['atm_put_price'], 2)}"
        if e.get("atm_iv") is not None:
            ap += f" ｜ ATM IV {e['atm_iv'] * 100:.1f}%"
        parts.append(ap)
    elif e.get("atm_iv") is not None:
        parts.append(f"ATM IV {e['atm_iv'] * 100:.1f}%")
    if e.get("delta_exposure") is not None:
        parts.append(f"净 delta 敞口 {_fwd_shares(e['delta_exposure'])}")
    lines.append("，".join(parts))
    top = _relevant_top(e.get("top_delta_oi") or [])
    if top:
        top_parts = [
            f"{t['type'][0].upper()} {int(t['strike'])} {t['delta_oi']:+,}" for t in top
        ]
        lines.append("Top ΔOI: " + " ｜ ".join(top_parts))
    refs = _fwd_exp_refs(e, snapshot)
    if refs:
        lines.append("仓位参考: " + refs)
    fq = _forward_quant(e, snapshot)
    if fq:
        lines.append(fq)
    lines.append("")
    return lines


def _fwd_structure_ref(top: List[Dict[str, Any]]) -> Optional[str]:
    """从 Top ΔOI 提取支撑/压力参考：上方（距现价>0）与下方（<0）各取 ΔOI 最大的正变化行。"""
    pos = [t for t in top if (t.get("delta_oi") or 0) > 0 and t.get("distance_pct") is not None]
    if not pos:
        return None
    above = max((t for t in pos if t["distance_pct"] > 0), key=lambda t: t["delta_oi"], default=None)
    below = max((t for t in pos if t["distance_pct"] < 0), key=lambda t: t["delta_oi"], default=None)
    parts = []
    if above is not None:
        parts.append(f"{int(above['strike'])}（{above['distance_pct']:+.1f}%）")
    if below is not None:
        parts.append(f"{int(below['strike'])}（{below['distance_pct']:+.1f}%）")
    if not parts:
        return None
    if len(parts) == 1:
        return parts[0] + "附近形成 OI 变化集中"
    return " / ".join(parts) + "形成 OI 变化集中区"


def _fwd_medium_top(e: Dict[str, Any]) -> Optional[str]:
    """Medium 结算日一行紧凑 Top ΔOI（跨两侧 |ΔOI| 排序，取前 2；带日期标签防孤儿行）。"""
    top = _relevant_top(e.get("top_delta_oi") or [])[:2]
    if not top:
        return None
    parts = [f"{int(t['strike'])}{t['type'][0].upper()} {t['delta_oi']:+,}" for t in top]
    return f"{e['expiration'][5:]}（MEDIUM △）Top ΔOI: " + " ｜ ".join(parts)


def _fwd_exp_refs(e: Dict[str, Any], snapshot: Dict[str, Any]) -> Optional[str]:
    """该期限 Max Pain + Call/Put Wall（OI 峰值口径），返回"｜"连接串；无有效数据返回 None。"""
    parts = []
    mp = e.get("max_pain")
    if mp is not None:
        parts.append(f"Max Pain {fmt(mp, 0)}")
    spot = snapshot.get("spot")
    for zh, key in (("Call Wall", "call_wall"), ("Put Wall", "put_wall")):
        pk = e.get(key)
        if pk and pk.get("strike") is not None:
            dist = ""
            if spot:
                try:
                    d = (float(pk["strike"]) / float(spot) - 1.0) * 100.0
                    weak = "，弱" if pk.get("class") == "WEAK" else ""
                    dist = f"（{d:+.1f}%{weak}）"
                except (TypeError, ValueError):
                    dist = ""
            strike_txt = f"{float(pk['strike']):g}"  # 525 → '525'，462.5 → '462.5'
            parts.append(f"{zh} {strike_txt}{dist}（OI {_fwd_k(pk.get('oi'), signed=False)}）")
    return " ｜ ".join(parts) if parts else None


def _fwd_l3(e: Dict[str, Any], sig: Dict[str, Any]) -> List[str]:
    lines = ["⚠️ Significant Forward Positioning"]
    lines.append(
        f"{e['expiration'][5:]} / {int(sig['strike'])}{sig['type'][0].upper()}"
    )
    dist_txt = f"{sig['distance_pct']:+.1f}%" if sig.get("distance_pct") is not None else "N/A"
    r1_txt = f"{sig['r1']:.0f}%" if sig.get("r1") is not None else "N/A"
    lines.append(
        f"ΔOI {sig['delta_oi']:+,} ｜ 距现价 {dist_txt} ｜ OI 集中 Top3 ｜ ΔOI/Volume {r1_txt}"
    )
    lines.append("⇒ 该期限/行权价出现显著 OI 变化集中。")
    lines.append("")
    return lines


def _forward_block(snapshot: Dict[str, Any]) -> List[str]:
    """Forward Expiration Structure（独立观察层）：L1 固定 4 行；最近到期日强制完整展开，
    其余期限 L2 仅 High 展开、Medium 一行紧凑 Top ΔOI，L3 极端（当前不渲染）。"""
    fwd = snapshot.get("forward")
    if not isinstance(fwd, dict) or not fwd.get("expirations"):
        return []
    lines = ["📆 Forward Expiration Structure", ""]
    for e in fwd["expirations"]:
        c_txt = _fwd_k(e.get("call_delta_oi"))
        p_txt = _fwd_k(e.get("put_delta_oi"))
        act = e.get("activity") or "LOW"
        mark = " △" if act == "MEDIUM" else ""
        line = (
            f"{e['expiration'][5:]}  C {c_txt} / P {p_txt} ｜ "
            f"Activity {act}{mark} ｜ {e.get('dte', '?')}D"
        )
        if e.get("new_listing"):
            line += "（新上架）"
        else:
            new_txt = []
            if e.get("call_new_oi"):
                new_txt.append(f"C {_fwd_k(e['call_new_oi'], signed=False)}")
            if e.get("put_new_oi"):
                new_txt.append(f"P {_fwd_k(e['put_new_oi'], signed=False)}")
            if new_txt:
                line += "（新行权价 " + " / ".join(new_txt) + "）"
        lines.append(line)
    pol = fwd.get("delta_policy") or {}
    if pol and pol.get("policy") not in (None, "same_source"):
        txt = _DELTA_POLICY_TXT.get(pol.get("policy"), pol.get("policy"))
        note = pol.get("note") or ""
        lines.append(f"※ ΔOI 口径：{txt}" + (f" —— {note}" if note else ""))
    lines.append("")
    exps = fwd["expirations"]
    nearest_dte = min((e.get("dte") for e in exps if e.get("dte") is not None), default=None)
    for e in exps:
        is_nearest = nearest_dte is not None and e.get("dte") == nearest_dte
        if is_nearest or e.get("activity") == "HIGH":
            lines += _fwd_l2(e, snapshot)
        elif e.get("activity") == "MEDIUM":
            compact = _fwd_medium_top(e)
            refs = _fwd_exp_refs(e, snapshot)
            if compact:
                lines.append(compact)
            if refs:
                lines.append(f"{e['expiration'][5:]}（MEDIUM △）仓位参考: {refs}")
            if compact or refs:
                lines.append("")
        else:  # LOW：也给出该期限 Max Pain + Call/Put Wall（OI 事实，不因低活动而省略）
            refs = _fwd_exp_refs(e, snapshot)
            if refs:
                lines.append(f"{e['expiration'][5:]}（Activity LOW）仓位参考: {refs}")
                lines.append("")
    return lines


def _zero_dte_block(snapshot: Dict[str, Any]) -> List[str]:
    """今日到期（0DTE）独立小节：主数据横排一行 + 可选 Top ΔOI 一行。"""
    z = snapshot.get("zero_dte")
    if not isinstance(z, dict) or not z.get("expiration"):
        return []
    parts = [
        f"存量OI: C {_fwd_k(z.get('call_oi'), signed=False)} / P {_fwd_k(z.get('put_oi'), signed=False)}",
        f"今日成交量: C {_fwd_k(z.get('call_volume'), signed=False)} / P {_fwd_k(z.get('put_volume'), signed=False)}",
    ]
    if z.get("atm_strike") is not None:
        c = z.get("atm_call_price")
        p = z.get("atm_put_price")
        c_txt = f"${fmt(c, 2)}" if c is not None else "N/A"
        p_txt = f"${fmt(p, 2)}" if p is not None else "N/A"
        atm_part = f"平值价格ATM: C {c_txt} / P {p_txt}"
        if z.get("atm_iv") is not None:
            atm_part += f" ｜ ATM IV {z['atm_iv'] * 100:.1f}%"
        parts.append(atm_part)
    if z.get("expected_move_pct") is not None:
        parts.append(f"预期波动 ±{z['expected_move_pct']:.1f}%")
    if z.get("max_pain") is not None:
        parts.append(f"Max Pain {fmt(z['max_pain'], 0)}")
    lines = ["🎯 今日到期（0DTE）", "，".join(parts)]
    top = z.get("top_delta_oi") or []
    if top:
        top_parts = []
        for t in top:
            strike_txt = int(t["strike"]) if t.get("strike") is not None else "?"
            top_parts.append(f"{t['type'][0].upper()} {strike_txt} {t['delta_oi']:+,}")
        lines.append("Top ΔOI: " + " ｜ ".join(top_parts))
    lines.append("")
    return lines


def ticker_morning(
    snapshot: Dict[str, Any],
    prev_snapshot: Optional[Dict[str, Any]] = None,
    activity: Optional[List[Dict[str, Any]]] = None,
    setup_status: Optional[Dict[str, Any]] = None,
    gex: Optional[float] = None,
    gex_change: Optional[float] = None,
    event_dates: Optional[List[Dict[str, Any]]] = None,
) -> str:
    """单个标的的晨报区块（不含标题/市场/日历）。"""
    ticker = snapshot.get("ticker", "?")
    lines: List[str] = [ticker_heading(ticker, snapshot.get("data_source"))]
    stale_note = None
    if prev_snapshot:
        p = prev_snapshot.get("spot")
        day_open = snapshot.get("day_open")
        if day_open is None:
            # 实际数据在 context.day_open（build_snapshot 落点）；顶层兜底
            day_open = ((snapshot.get("context") or {}).get("day_open"))
        c = day_open or snapshot.get("spot")
        ref_label = "今开" if day_open else "今晨"
        chg = (c / p - 1.0) * 100 if (p and c) else None
        lines.append("📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）")
        lines.append(
            f"{ticker}  昨收 {fmt(p, 2)} → {ref_label} {fmt(c, 2)}"
            + (f"（{chg:+.1f}%）" if chg is not None else "")
            + " | 较昨收变动（含盘初走势）"
            + (_day_range(snapshot) or "")
        )
        gap = _trading_gap(prev_snapshot.get("created_at", "")[:10], snapshot.get("created_at", "")[:10])
        if gap >= 1:
            prev_date = prev_snapshot.get("created_at", "")[:10]
            stale_note = (
                f"OI 增仓/异动基于 {prev_date} 快照对比（标的停更 {gap} 个交易日），"
                "前几日数据可能失真，请谨慎解读"
            )
            lines.append(
                f"⚠️ 标的停更 {gap} 个交易日：以下对比基于 {prev_date} 晚报，"
                f"趋势与 OI 增仓指标需 {gap} 个交易日数据恢复"
            )
        lines.append("")
    lines += _options_block(snapshot)
    lines += _context_background_line(snapshot)
    if setup_status:
        spread = _vix_spread_line(snapshot)
        if spread:
            lines.append(spread)
    lines += _structure_block(snapshot, gex=gex, gex_change=gex_change, prev_snapshot=prev_snapshot)
    lines += _structure_interpretation(snapshot)
    lines += _activity_block(activity, stale_note=stale_note, snapshot=snapshot)
    lines += _zero_dte_block(snapshot)
    lines += _forward_block(snapshot)
    lines += _event_differential_lines(snapshot, event_dates)
    dq_line = _data_quality_line(snapshot)
    if dq_line:
        lines.append(dq_line)
    lines += _setup_block(setup_status, _vol_env(snapshot))
    lines.append("")
    lines.append(f"数据溯源：完整表见附录 / thesis / analytics/daily/{snapshot.get('created_at', '')[:10]}/{ticker}_morning.json")
    return "\n".join(lines)


def render_morning(
    snapshot: Dict[str, Any],
    prev_snapshot: Optional[Dict[str, Any]] = None,
    activity: Optional[List[Dict[str, Any]]] = None,
    setup_status: Optional[Dict[str, Any]] = None,
    gex: Optional[float] = None,
    gex_change: Optional[float] = None,
    reminders: Optional[List[str]] = None,
    calendar: Optional[List[str]] = None,
    market: Optional[Dict[str, Any]] = None,
    event_dates: Optional[List[Dict[str, Any]]] = None,
) -> str:
    date = snapshot.get("created_at", "")[:10]
    hm = (snapshot.get("created_at") or "")[11:16]
    lines = [f"# 期权晨报 {date}" + (f"（快照 {hm} ET）" if hm else ""), ""]
    if market:
        snap_ctx = snapshot.get("context") or {}
        snap_ve = snap_ctx.get("vol_environment")
        if isinstance(snap_ve, dict):
            market = {**market, "vol_environment": snap_ve}
        for k in (
            "spy_return", "qqq_return", "vix_term_structure", "vix_term_ratio_3m",
            "vix_term_percentile_1y", "vix9d", "vix3m", "vvix", "vvix_percentile_1y",
            "skew_index", "skew_percentile_1y", "us10y", "dxy", "dxy_return_1d",
        ):
            if market.get(k) is None and snap_ctx.get(k) is not None:
                market = {**market, k: snap_ctx[k]}
        lines += market_block(market)
        lines += _data_as_of_line(snapshot)
    if calendar:
        lines += calendar_block(calendar)
    from report.highlight import build_highlights, highlights_section

    hl_items = build_highlights(snapshot, activity=activity, prev=prev_snapshot, event_dates=event_dates)
    lines += highlights_section(hl_items)
    if reminders:
        lines += [r for r in reminders if r]
        lines.append("")
    lines.append(
        ticker_morning(
            snapshot, prev_snapshot, activity, setup_status, gex, gex_change, event_dates
        )
    )
    return "\n".join(lines)
