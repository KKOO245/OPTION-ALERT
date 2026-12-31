# -*- coding: utf-8 -*-
"""可视化报告渲染器（单标的自包含 HTML）。

输入：快照 dict（与简报同源）、可选历史快照序列（时间对比）、机会雷达状态。
纪律：只呈现快照字段与共享分析结果；方向性语句一律标“观察/候选/未验证”。
"""
from __future__ import annotations

import html
import json
import math
from typing import Any, Dict, Iterable, List, Optional, Tuple

# 语义色：Call=蓝，Put=橙；红/绿只给风险与状态；灰只给无数据/未达标
COLORS = {
    "call": "#4aa3ff",
    "put": "#ff9f5a",
    "flip": "#f2c14e",
    "expmove": "#6b7a89",
    "spot": "#ffffff",
}


def esc(v: Any) -> str:
    return html.escape("" if v is None else str(v), quote=True)


def num(v: Any, default: Optional[float] = None) -> Optional[float]:
    try:
        if v is None or v == "":
            return default
        x = float(v)
        return x if math.isfinite(x) else default
    except (TypeError, ValueError):
        return default


def kfmt(v: Any, digits: int = 1) -> str:
    x = num(v)
    if x is None:
        return "—"
    return f"{x / 1000:.{digits}f}k"


def signed_k(v: Any) -> str:
    x = num(v)
    if x is None:
        return "—"
    sign = "+" if x >= 0 else "−"
    return f"{sign}{abs(x) / 1000:.1f}k"


def pct(v: Any, digits: int = 1) -> str:
    x = num(v)
    if x is None:
        return "—"
    return f"{x:+.{digits}f}%"


def _asof(snap: Dict[str, Any]) -> str:
    return str(snap.get("created_at") or "")


# 彩票/噪音显示过滤阈值（候选，未验证；只影响页面标注，不改变快照原始字段）
LOTTERY_PREMIUM = 0.05     # 权利金 < $0.05 视为低权利金彩票
LOW_VOLUME = 100.0         # 成交量 < 100 张视为极低量/噪音


def _strike_stats(chain_stats: Optional[Dict[str, Any]], strike: Any, side: str) -> Optional[Dict[str, Any]]:
    if not chain_stats:
        return None
    s = num(strike)
    if s is None:
        return None
    return (chain_stats.get("strikes") or {}).get(f"{s:.4f}|{str(side).lower()}")


def _contract_stats(chain_stats: Optional[Dict[str, Any]], exp: Any, strike: Any, side: str) -> Optional[Dict[str, Any]]:
    if not chain_stats:
        return None
    s = num(strike)
    if s is None:
        return None
    return (chain_stats.get("contracts") or {}).get(f"{str(exp)[:10]}|{s:.4f}|{str(side).lower()}")


def _lottery_reasons(premium: Optional[float], volume: Optional[float]) -> List[str]:
    """返回彩票/噪音原因列表；空列表 = 未触发（或无数据）。"""
    reasons: List[str] = []
    p = num(premium)
    v = num(volume)
    if p is not None and p < LOTTERY_PREMIUM:
        reasons.append(f"权利金 ${p:.2f} < $0.05")
    if v is not None and v < LOW_VOLUME:
        reasons.append(f"成交 {v:,.0f} 张 < 100")
    return reasons


def _vol_premium_txt(volume: Optional[float], premium: Optional[float]) -> str:
    v = num(volume)
    p = num(premium)
    v_txt = f"成交 {v:,.0f}" if v is not None else "成交 N/A"
    p_txt = f"权利金 ${p:.2f}" if p is not None else "权利金 N/A"
    return f"{v_txt} · {p_txt}"


def _short_ts(snap: Dict[str, Any]) -> str:
    ts = _asof(snap)
    return ts.replace("T", " ")[:16]


# ---------------------------------------------------------------- sparkline

def sparkline_svg(values: List[float], color: str = "#5b9dff", w: int = 124, h: int = 36) -> str:
    if len(values) < 2:
        return '<svg class="spark" viewBox="0 0 124 36"></svg>'
    lo, hi = min(values), max(values)
    span = (hi - lo) or 1.0
    pad = 4
    pts = []
    n = len(values)
    for i, v in enumerate(values):
        x = pad + (w - 2 * pad) * i / (n - 1)
        y = h - pad - (v - lo) / span * (h - 2 * pad)
        pts.append((x, y))
    poly = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    last_x, last_y = pts[-1]
    return (
        f'<svg class="spark" viewBox="0 0 {w} {h}" preserveAspectRatio="none">'
        f'<polyline points="{poly}" fill="none" stroke="{color}" stroke-width="2" '
        f'stroke-linecap="round" stroke-linejoin="round"/>'
        f'<circle cx="{last_x:.1f}" cy="{last_y:.1f}" r="3" fill="{color}"/>'
        f'</svg>'
    )


# ---------------------------------------------------------------- time comparison

def _series(trail: List[Dict[str, Any]], getter) -> List[float]:
    out = []
    for s in trail:
        v = num(getter(s))
        if v is not None:
            out.append(v)
    return out


def _delta_text(cur: Optional[float], prev: Optional[float], kind: str) -> str:
    if cur is None or prev is None:
        return "—"
    d = cur - prev
    if kind == "pct":
        return f"{d:+.2f}%"
    if kind == "pp":
        return f"{d:+.2f}pp"
    if kind == "m":
        return f"{d:+.1f}M"
    return f"{d:+.2f}"


def _wallet_wall_txt(w: Any) -> str:
    if w is None:
        return "无"
    return f"{float(w):.0f}"


def _compare_section(snap: Dict[str, Any], trail: List[Dict[str, Any]]) -> str:
    cur = snap
    prev = trail[-2] if len(trail) >= 2 else None

    vol_env = ((cur.get("context") or {}).get("vol_environment") or {})
    cur_exps = ((cur.get("forward") or {}).get("expirations")) or []
    cur_exp = str(cur_exps[0].get("expiration")) if cur_exps else None

    def exp_iv(s: Dict[str, Any]) -> Optional[float]:
        if not cur_exp:
            return None
        for e in ((s.get("forward") or {}).get("expirations") or []):
            if str(e.get("expiration")) == cur_exp:
                return num(e.get("atm_iv")) * 100 if num(e.get("atm_iv")) is not None else None
        return None

    cards = [
        {
            "key": "spot", "label": "现价 SPOT", "short": "现价", "kind": "num",
            "cur": num(cur.get("spot")),
            "vals": _series(trail, lambda s: s.get("spot")),
            "fmt": lambda v: f"{v:.2f}" if v is not None else "—",
            "color": "#ffffff",
        },
        {
            "key": "flip", "label": "PRIMARY FLIP", "short": "Flip", "kind": "num",
            "cur": num((cur.get("location") or {}).get("flip_primary")),
            "vals": _series(trail, lambda s: (s.get("location") or {}).get("flip_primary")),
            "fmt": lambda v: f"{v:.2f}" if v is not None else "—",
            "color": COLORS["flip"],
        },
        {
            "key": "gex", "label": "GEX（存量）", "short": "GEX", "kind": "m",
            "cur": num(((cur.get("p3") or {}).get("gex") or {}).get("net_gex")),
            "vals": [v / 1e6 for v in _series(trail, lambda s: ((s.get("p3") or {}).get("gex") or {}).get("net_gex"))],
            "fmt": lambda v: f"{v / 1e6:+.0f}M" if v is not None else "—",
            "color": "#5b9dff",
        },
        {
            "key": "iv", "label": f"{cur_exp[5:] if cur_exp else '近端'} ATM IV（同到期）",
            "short": f"{cur_exp[5:] if cur_exp else '近端'} IV", "kind": "pp",
            "cur": exp_iv(cur),
            "vals": [exp_iv(s) for s in trail if exp_iv(s) is not None],
            "fmt": lambda v: f"{v:.1f}%" if v is not None else "—",
            "color": "#5b9dff",
        },
        {
            "key": "vix", "label": "VIX", "short": "VIX", "kind": "num",
            "cur": num((cur.get("context") or {}).get("vix")),
            "vals": _series(trail, lambda s: (s.get("context") or {}).get("vix")),
            "fmt": lambda v: f"{v:.2f}" if v is not None else "—",
            "color": "#f2c14e",
        },
    ]

    card_html = []
    changes = []
    for c in cards:
        cur_v = c["cur"]
        prev_v = None
        if prev is not None:
            if c["key"] == "spot":
                prev_v = num(prev.get("spot"))
            elif c["key"] == "flip":
                prev_v = num((prev.get("location") or {}).get("flip_primary"))
            elif c["key"] == "gex":
                prev_v = num(((prev.get("p3") or {}).get("gex") or {}).get("net_gex"))
            elif c["key"] == "iv":
                prev_v = exp_iv(prev)
            elif c["key"] == "vix":
                prev_v = num((prev.get("context") or {}).get("vix"))
        if c["kind"] == "m" and cur_v is not None and prev_v is not None:
            delta = _delta_text(cur_v / 1e6, prev_v / 1e6, "m")
        elif c["kind"] == "pp":
            delta = _delta_text(cur_v, prev_v, "pp")
        elif c["kind"] == "pct":
            delta = _delta_text(cur_v, prev_v, "pct")
        else:
            delta = _delta_text(cur_v, prev_v, "num")
        arrow = ""
        if cur_v is not None and prev_v is not None:
            if cur_v > prev_v:
                arrow = "▲ "
            elif cur_v < prev_v:
                arrow = "▼ "
            else:
                arrow = "• "
        cur_txt = c["fmt"](cur_v)
        changes.append(f"{c['short']} {cur_txt}（{arrow}{delta}）")
        card_html.append(
            f'<div class="cmp-card">'
            f'<div class="cmp-l">{esc(c["label"])}</div>'
            f'<div class="cmp-v">{esc(cur_txt)}</div>'
            f'<div class="cmp-d">{arrow}{esc(delta)} <span>较上一场</span></div>'
            f'{sparkline_svg(c["vals"], c["color"])}'
            f'</div>'
        )

    loc = cur.get("location") or {}
    ploc = (prev or {}).get("location") or {}
    gamma = (cur.get("regime") or {}).get("gamma", "—")
    pgamma = ((prev or {}).get("regime") or {}).get("gamma", "—")
    # 简洁表达上一场→当前
    wall_txt = (
        f"Call Wall {_wallet_wall_txt(ploc.get('call_wall')) if prev else '—'} → {_wallet_wall_txt(loc.get('call_wall'))}"
        f" ｜ Put Wall {_wallet_wall_txt(ploc.get('put_wall')) if prev else '—'} → {_wallet_wall_txt(loc.get('put_wall'))}"
        f" ｜ Gamma {pgamma} → {gamma}"
    )
    prev_txt = _short_ts(prev) if prev else "无历史快照"
    sub = "；".join(changes[:5])
    return (
        f'<section class="card">'
        f'<div class="sec-head"><div>'
        f'<div class="eyebrow">00 · 时间对比</div>'
        f'<h2>较上一场（{esc(prev_txt)}）：{esc(sub)}</h2>'
        f'</div></div>'
        f'<div class="cmp-grid">{"".join(card_html)}</div>'
        f'<div class="note"><b>结构位：</b>{esc(wall_txt)}；快照 {esc(prev_txt)} → {esc(_short_ts(cur))}。'
        f'迷你走势为最近 {len(trail)} 场快照（同标的、同到期口径）。</div>'
        f'</section>'
    )


# ---------------------------------------------------------------- structure ladder

def structure_svg(snap: Dict[str, Any], chain_stats: Optional[Dict[str, Any]] = None) -> str:
    spot = num(snap.get("spot")) or 0.0
    loc = snap.get("location") or {}
    exps = ((snap.get("forward") or {}).get("expirations") or [])
    e1 = exps[0] if exps else {}
    expmove_pct = num(e1.get("expmove_pct")) or 0.0
    spot_ref = spot or 1.0
    exp_low = spot * (1 - expmove_pct / 100.0) if expmove_pct else spot * 0.999
    exp_high = spot * (1 + expmove_pct / 100.0) if expmove_pct else spot * 1.001

    W, H = 780, 520
    TOP, BOT = 30, 492

    conc = {c.get("strike"): c for c in (loc.get("concentration") or []) if c.get("strike") is not None}
    call_wall = (loc.get("walls_v1") or {}).get("call") or {}
    put_wall = (loc.get("walls_v1") or {}).get("put") or {}
    confluence = ((snap.get("p3") or {}).get("confluence") or {}).get("levels") or []
    conf_prices = [num(c.get("price")) for c in confluence if num(c.get("price")) is not None]

    levels = []
    for strike in sorted(conc.keys(), reverse=True):
        c = conc[strike]
        if c.get("type") != "call":
            continue
        is_wall = abs(strike - (num(loc.get("call_wall")) or -1)) < 1e-6
        levels.append({
            "p": float(strike),
            "kind": "call",
            "name": "Call Wall" if is_wall else "Call 集中（全档聚合）",
            "oi": num(c.get("oi")),
            "cls": loc.get("call_wall_class") or "",
            "dash": not is_wall,
            "strong": is_wall,
        })
    if put_wall.get("strike"):
        levels.append({
            "p": float(put_wall["strike"]),
            "kind": "put",
            "name": "Put 墙（远端参考）",
            "oi": num(put_wall.get("oi")),
            "cls": put_wall.get("classification") or "REMOTE",
            "dash": True,
            "strong": False,
        })
    flip = num(loc.get("flip_primary"))
    if flip is None:
        flip = spot
    levels.append({
        "p": flip,
        "kind": "flip",
        "name": "Primary Flip",
        "oi": None,
        "cls": "决策位",
        "dash": False,
        "strong": True,
    })
    levels.append({
        "p": exp_low,
        "kind": "expmove",
        "name": f"ExpMove 下沿（{str(e1.get('expiration', ''))[5:]}）",
        "oi": None,
        "cls": f"±{expmove_pct:.2f}%",
        "dash": True,
        "strong": False,
    })

    # 价格范围按标的动态计算（不再假设 SPY 的 696–768）；远离现价 >15% 的远端墙不进入主图
    if spot:
        levels = [lv for lv in levels if abs(lv["p"] / spot - 1) <= 0.15]
    all_p = [lv["p"] for lv in levels] + [spot, exp_low, exp_high]
    all_p = [p for p in all_p if p is not None]
    p_lo, p_hi = min(all_p), max(all_p)
    span = max(p_hi - p_lo, abs(spot) * 0.02, 1e-6)
    pad = span * 0.06
    lo, hi = p_lo - pad, p_hi + pad

    def y(p: float) -> float:
        return TOP + (hi - p) / (hi - lo) * (BOT - TOP)

    max_oi = max([lv["oi"] or 0 for lv in levels] + [1])
    colors = {"call": COLORS["call"], "put": COLORS["put"], "flip": COLORS["flip"], "expmove": COLORS["expmove"]}

    def is_conf(p: float) -> bool:
        return any(abs(p - q) < 0.01 for q in conf_prices)

    def emx(p: float) -> Optional[float]:
        if not expmove_pct:
            return None
        return (p / spot_ref - 1) * 100 / expmove_pct

    parts = []
    y_hi, y_lo = y(exp_high), y(exp_low)
    parts.append(
        f'<rect x="168" y="{y_hi:.1f}" width="304" height="{y_lo - y_hi:.1f}" fill="#5b9dff" opacity="0.055"/>'
        f'<rect x="168" y="{y_hi:.1f}" width="304" height="{y_lo - y_hi:.1f}" fill="none" stroke="#5b9dff" stroke-opacity="0.22" stroke-dasharray="3 4"/>'
    )
    if expmove_pct:
        parts.append(
            f'<text x="174" y="{y_hi + 13:.1f}" fill="#8ea1b6" font-size="10.5">'
            f'{esc(str(e1.get("expiration", ""))[5:])} 预期波动区间 ±{expmove_pct:.2f}%</text>'
        )
    step = None
    for cand in (0.5, 1, 2, 2.5, 5, 10, 20, 25, 50, 100, 200):
        if (hi - lo) / cand <= 8:
            step = cand
            break
    step = step or 200
    gp = math.floor(lo / step) * step
    while gp <= hi + 1e-9:
        if lo < gp < hi:
            gy = y(gp)
            gtxt = f"{gp:.0f}" if step >= 1 else f"{gp:.1f}"
            parts.append(
                f'<line x1="168" y1="{gy:.1f}" x2="472" y2="{gy:.1f}" stroke="#253447" stroke-width="0.6" stroke-dasharray="1 5"/>'
                f'<text x="164" y="{gy + 3.5:.1f}" fill="#5c7086" font-size="9.5" text-anchor="end">{gtxt}</text>'
            )
        gp += step
    parts.append(
        f'<text x="0" y="16" fill="#7a8b9d" font-size="10.5" letter-spacing="0.08em">全档聚合 OI（根）</text>'
        f'<text x="492" y="16" fill="#7a8b9d" font-size="10.5" letter-spacing="0.08em">结构位 / 距现价</text>'
    )
    for lv in levels:
        if not lv["oi"]:
            continue
        bw = max(3.0, lv["oi"] / max_oi * 148.0)
        ly = y(lv["p"])
        col = colors[lv["kind"]]
        if bw > 58:
            vtxt = f'<text x="146" y="{ly + 3.6:.1f}" fill="#071018" font-size="9.5" font-weight="700" text-anchor="end">{kfmt(lv["oi"])}</text>'
        else:
            vtxt = f'<text x="{146 - bw:.1f}" y="{ly + 3.6:.1f}" fill="#a9b9ca" font-size="9.5" text-anchor="end">{kfmt(lv["oi"])}</text>'
        parts.append(
            f'<rect x="{150 - bw:.1f}" y="{ly - 6.5:.1f}" width="{bw:.1f}" height="13" rx="3" fill="{col}" opacity="{0.78 if lv["strong"] else 0.32}"/>' + vtxt
        )
    for lv in levels:
        ly = y(lv["p"])
        col = colors[lv["kind"]]
        dash = ' stroke-dasharray="5 4"' if lv["dash"] else ""
        sw = 2.0 if lv["strong"] else 1.3
        op = 1.0 if lv["strong"] else 0.62
        parts.append(
            f'<line x1="168" y1="{ly:.1f}" x2="472" y2="{ly:.1f}" stroke="{col}" stroke-width="{sw}" opacity="{op}"{dash}/>'
        )
    sy = y(spot)
    parts.append(
        f'<line x1="168" y1="{sy:.1f}" x2="476" y2="{sy:.1f}" stroke="#ffffff" stroke-width="2.2" opacity="0.95"/>'
        f'<circle cx="476" cy="{sy:.1f}" r="4.6" fill="#ffffff"/>'
        f'<circle cx="476" cy="{sy:.1f}" r="9" fill="none" stroke="#ffffff" stroke-opacity="0.25"/>'
    )

    label_items = []
    for lv in levels:
        em = emx(lv["p"])
        em_txt = f" · {em:+.1f}×EM" if em is not None else ""
        conf_txt = " · 汇合" if is_conf(lv["p"]) else ""
        extra = ""
        if lv["kind"] in ("call", "put"):
            st = _strike_stats(chain_stats, lv["p"], lv["kind"])
            if st is not None:
                reasons = _lottery_reasons(st.get("wmid"), st.get("vol"))
                extra = _vol_premium_txt(st.get("vol"), st.get("wmid")) + "（加权）"
                if reasons:
                    extra += " · 彩票/噪音（不计入有效墙位）"
                near = st.get("near")
                if near and num(near[3]) is not None and near[3] < LOTTERY_PREMIUM:
                    extra += f" · 近端 {str(near[0])[5:]} ${near[3]:.3f} 彩票仓"
        if lv["kind"] == "call":
            if lv["strong"]:
                sub = f"距现价 {pct((lv['p'] / spot_ref - 1) * 100, 2)}{em_txt} · OI {kfmt(lv['oi'])} · {lv['cls']}{conf_txt}"
            else:
                sub = f"距现价 {pct((lv['p'] / spot_ref - 1) * 100, 2)}{em_txt} · OI {kfmt(lv['oi'])} · 观察{conf_txt}"
            label_items.append((lv["p"], f"{lv['p']:.0f}  {lv['name']}", sub, colors["call"], lv["strong"], extra))
        elif lv["kind"] == "put":
            sub = f"距现价 {pct((lv['p'] / spot_ref - 1) * 100, 2)}{em_txt} · OI {kfmt(lv['oi'])} · {lv['cls']}"
            label_items.append((lv["p"], f"{lv['p']:.0f}  {lv['name']}", sub, colors["put"], False, extra))
        elif lv["kind"] == "flip":
            sub = f"决策位 · 距现价 {pct((lv['p'] / spot_ref - 1) * 100, 2)}{em_txt}{conf_txt}"
            label_items.append((lv["p"], f"{lv['p']:.2f}  {lv['name']}", sub, colors["flip"], True, ""))
        elif lv["kind"] == "expmove":
            sub = f"{lv['cls']} · 距现价 {pct((lv['p'] / spot_ref - 1) * 100, 2)}{em_txt}"
            label_items.append((lv["p"], f"{lv['p']:.2f}  {lv['name']}", sub, "#a9b8c8", False, ""))
    label_items.append((spot, f"{spot:.2f} 现价", f"日内 {num((snap.get('context') or {}).get('day_low'), 0):.2f} – {num((snap.get('context') or {}).get('day_high'), 0):.2f}", "#ffffff", True, ""))

    label_items.sort(key=lambda t: y(t[0]))
    gap = 52.0
    placed = []
    last = -1e9
    for item in label_items:
        ly = y(item[0])
        if ly - last < gap:
            ly = last + gap
        ly = max(TOP + 6, ly)
        placed.append((item, ly))
        last = ly
    H = max(H, int(last + 34))
    for item, ly in placed:
        p, title, sub, col, strong, extra = item
        ty = y(p)
        parts.append(
            f'<path d="M472 {ty:.1f} H486 V{ly:.1f} H494" fill="none" stroke="{col}" stroke-opacity="0.45" stroke-width="1"/>'
        )
        parts.append(
            f'<text x="498" y="{ly - 2:.1f}" fill="{col if strong else "#d7e2ee"}" font-size="12.5" font-weight="{700 if strong else 600}">{esc(title)}</text>'
            f'<text x="498" y="{ly + 12.5:.1f}" fill="#9cafc2" font-size="10.5">{esc(sub)}</text>'
        )
        if extra:
            ecol = "#ffb37a" if "彩票/噪音" in extra else "#8fb3d9"
            parts.append(
                f'<text x="498" y="{ly + 26.5:.1f}" fill="{ecol}" font-size="10">{esc(extra)}</text>'
            )
    return f'<svg class="chart" viewBox="0 0 {W} {H}" role="img" aria-label="价格结构图">' + "".join(parts) + "</svg>"


def _quality_tiles(snap: Dict[str, Any]) -> str:
    p3 = snap.get("p3") or {}
    loc = snap.get("location") or {}
    cov = p3.get("coverage") or {}
    gex = p3.get("gex") or {}
    walls = loc.get("walls_v1") or {}
    cw = walls.get("call") or {}
    pw = walls.get("put") or {}
    fc = p3.get("flip_context") or {}
    stab = fc.get("stability_5d") or {}
    conf = p3.get("confluence") or {}
    levels = conf.get("levels") or []
    conf_txt = "、".join(
        f"{num(l.get('price'), 0):.2f} {l.get('type', '')}" for l in levels
    ) or "—"

    tiles = [
        (
            "GEX 质量",
            f"{num(cov.get('effective_gex_coverage_pct'), 0):.1f}%",
            f"有效覆盖 · OI 覆盖 {num(cov.get('oi_coverage_pct'), 0):.1f}% · 用 {gex.get('n_used', '—')} / 跳 {gex.get('n_skipped', '—')}",
        ),
        (
            "墙位强度",
            f"Call {num(cw.get('dominance'), 0):.2f}×",
            f"750 {cw.get('strength', '—')} · {cw.get('classification', '—')} ｜ Put {pw.get('strike', '—')} {num(pw.get('dominance'), 0):.2f}× {pw.get('classification', '—')}",
        ),
        (
            "Flip 质量",
            f"{num(fc.get('flip_distance_pct_15y'), 0):.1f}%",
            f"15 年距离分位 · 5 日区间 {num(stab.get('range_pct'), 2):.2f}% · {stab.get('label', '—')}",
        ),
        (
            "汇合位",
            f"{conf.get('families_in_band', '—')} 家族",
            f"{conf_txt}",
        ),
    ]
    cards = "".join(
        f'<div class="qcard"><div class="ql">{esc(a)}</div><div class="qv">{esc(b)}</div><div class="qs">{esc(c)}</div></div>'
        for a, b, c in tiles
    )
    return f'<div class="qgrid4">{cards}</div>'


# ---------------------------------------------------------------- IV term

def iv_term_svg(exps: List[Dict[str, Any]]) -> str:
    W, H = 780, 150
    x0, x1 = 48, 748
    top, bot = 20, 112
    vals = [num(e.get("atm_iv"), 0) * 100 for e in exps]
    if not vals:
        return ""
    lo = min(7.5, min(vals) - 1)
    hi = max(13.5, max(vals) + 0.5)

    def y(v):
        return top + (hi - v) / (hi - lo) * (bot - top)

    n = len(exps)
    xs = [x0 + (x1 - x0) * i / (n - 1) for i in range(n)] if n > 1 else [x0]
    parts = []
    for g in (8, 10, 12):
        gy = y(g)
        parts.append(
            f'<line x1="{x0}" y1="{gy:.1f}" x2="{x1}" y2="{gy:.1f}" stroke="#1e2833" stroke-width="1"/>'
            f'<text x="{x0 - 8}" y="{gy + 3.5:.1f}" fill="#6a7d91" font-size="9.5" text-anchor="end">{g}%</text>'
        )
    pts = " ".join(f"{x:.1f},{y(v):.1f}" for x, v in zip(xs, vals))
    area = f"{xs[0]:.1f},{bot} " + pts + f" {xs[-1]:.1f},{bot}"
    parts.append(
        f'<polygon points="{area}" fill="url(#ivfill)"/>'
        f'<polyline points="{pts}" fill="none" stroke="#5b9dff" stroke-width="2.4" stroke-linejoin="round"/>'
    )
    for i, (x, v, e) in enumerate(zip(xs, vals, exps)):
        hot = i == 0
        parts.append(
            f'<circle cx="{x:.1f}" cy="{y(v):.1f}" r="{5 if hot else 4}" fill="{"#f2c14e" if hot else "#5b9dff"}" stroke="#0d1218" stroke-width="2"/>'
            f'<text x="{x:.1f}" y="{y(v) - 12:.1f}" fill="{"#f2c14e" if hot else "#cfe0f2"}" font-size="11.5" font-weight="700" text-anchor="middle">{v:.1f}%</text>'
            f'<text x="{x:.1f}" y="{bot + 22:.1f}" fill="#9cafc2" font-size="10.5" text-anchor="middle">{esc(str(e.get("expiration", ""))[5:])} · DTE {e.get("dte", "—")}</text>'
        )
    parts.append('<defs><linearGradient id="ivfill" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5b9dff" stop-opacity="0.22"/><stop offset="1" stop-color="#5b9dff" stop-opacity="0"/></linearGradient></defs>')
    return f'<svg class="chart" viewBox="0 0 {W} {H}" role="img" aria-label="ATM IV 期限结构">' + "".join(parts) + "</svg>"


# ---------------------------------------------------------------- volatility panel

def _vol_panel(snap: Dict[str, Any]) -> str:
    p3 = snap.get("p3") or {}
    ir = p3.get("iv_rv") or {}
    mom = snap.get("momentum") or {}
    ctx = snap.get("context") or {}
    ve = ctx.get("vol_environment") or {}
    vix = ve.get("vix") or {}
    reg = ve.get("regime") or {}
    inputs = reg.get("inputs") or {}
    conf = snap.get("confirmation") or {}

    atm = num(ir.get("atm_iv_near"))
    atmp = atm * 100 if atm is not None else None
    rv5p = num(ir.get("rv_5d"))
    rv5 = rv5p * 100 if rv5p is not None else None
    rv20p = num(ir.get("rv_20d"))
    rv20 = rv20p * 100 if rv20p is not None else None
    r5 = num(ir.get("ratio_5d"))
    r20 = num(ir.get("ratio_20d"))
    mx = max([x for x in (atmp, rv5, rv20) if x is not None] + [1]) * 1.05

    def bar(label: str, val: Optional[float], color: str, note: str = "") -> str:
        if val is None:
            return (
                f'<div class="vrow"><span class="vlabel">{esc(label)}</span>'
                f'<span class="vtrack"><i style="width:0%;background:{color}"></i></span>'
                f'<span class="vval">—</span><span class="vnote">{esc(note)}</span></div>'
            )
        w = max(1.5, val / mx * 100)
        return (
            f'<div class="vrow"><span class="vlabel">{esc(label)}</span>'
            f'<span class="vtrack"><i style="width:{w:.1f}%;background:{color}"></i></span>'
            f'<span class="vval">{val:.1f}%</span><span class="vnote">{esc(note)}</span></div>'
        )

    vix_val = num(vix.get("value"), num(ctx.get("vix")))
    vix_1d = num(vix.get("change_1d_pct"))
    vix_5d = num(vix.get("change_5d_pct"))
    vix_pct = num(inputs.get("vix_percentile_20d"))
    skew = num(mom.get("skew"))
    skew_mom = num(mom.get("skew_momentum"))
    term_ratio = num(mom.get("term_ratio"))
    term_mom = num(mom.get("term_structure_momentum"))
    iv_rank = num(mom.get("iv_rank"))
    iv_mom = num(mom.get("iv_momentum"))
    iv_mom1 = num(mom.get("iv_momentum_1d"))

    chips = [
        ("IV/RV5", f"{r5:.2f}×" if r5 is not None else "—", "隐含/5日已实现"),
        ("IV/RV20", f"{r20:.2f}×" if r20 is not None else "—", "隐含/20日已实现"),
        ("IV 分位", f"{iv_rank:.1f}" if iv_rank is not None else "—", "IV rank"),
        ("Skew", f"{skew:.2f}" if skew is not None else "—", f"动量 {skew_mom:+.2f}" if skew_mom is not None else "—"),
        ("期限比", f"{term_ratio:.2f}" if term_ratio is not None else "—", f"动量 {term_mom:+.2f}" if term_mom is not None else "—"),
        ("VIX", f"{vix_val:.2f}" if vix_val is not None else "—",
         f"1d {vix_1d:+.1f}% · 5d {vix_5d:+.1f}% · 20d分位 {vix_pct:.0f}" if None not in (vix_1d, vix_5d, vix_pct) else "—"),
    ]
    chip_html = "".join(
        f'<div class="vchip"><div class="vcl">{esc(a)}</div><div class="vcv">{esc(b)}</div><div class="vcs">{esc(c)}</div></div>'
        for a, b, c in chips
    )
    flags = []
    if conf.get("iv_surge") is not None:
        flags.append(f"IV surge {'是' if conf.get('iv_surge') else '否'}")
    if conf.get("skew_surge") is not None:
        flags.append(f"Skew surge {'是' if conf.get('skew_surge') else '否'}")
    if conf.get("price_break") is not None:
        flags.append(f"价格破位 {'是' if conf.get('price_break') else '否'}")
    flag_txt = " ｜ ".join(flags) if flags else "—"

    claim = "波动定价事实"
    if atmp is not None and rv5 is not None and rv20 is not None:
        claim = f"ATM IV {atmp:.1f}%：高于 RV5 {rv5:.1f}%（{r5:.2f}×），低于 RV20 {rv20:.1f}%（{r20:.2f}×）"
    elif atmp is not None:
        claim = f"ATM IV {atmp:.1f}%"
    iv_mom_txt = f"{iv_mom:+.2f}" if iv_mom is not None else "—"
    iv_mom1_txt = f"{iv_mom1:+.2f}" if iv_mom1 is not None else "—"
    return (
        f'<section class="card">'
        f'<div class="sec-head"><div><div class="eyebrow">03 · 波动定价</div>'
        f'<h2>{esc(claim)}</h2></div></div>'
        f'<p class="sec-sub">IV/RV &gt; 1 表示隐含波动高于已实现波动；这是定价事实，只作环境标注，不做方向判断。</p>'
        f'<div class="vol-grid"><div class="vol-bars">'
        + bar("ATM IV（近端）", atmp, "#5b9dff", "隐含")
        + bar("RV5", rv5, "#4cd08a", "5日已实现")
        + bar("RV20", rv20, "#f2c14e", "20日已实现")
        + f'</div><div class="vchips">{chip_html}</div></div>'
        f'<div class="note"><b>状态标记：</b>{esc(flag_txt)}；IV 动量 {iv_mom_txt}（1d {iv_mom1_txt}）｜趋势 {esc((snap.get("regime") or {}).get("trend", "—"))} ｜ IV 档 {esc((snap.get("regime") or {}).get("iv_level", "—"))}。'
        f'均为快照字段，未做方向推导。</div></section>'
    )


# ---------------------------------------------------------------- bars / cards

def oi_split(call_oi: Any, put_oi: Any) -> str:
    c = num(call_oi, 0) or 0
    p = num(put_oi, 0) or 0
    total = c + p or 1
    cw = c / total * 100
    pw = 100 - cw
    pc = p / c if c else 0
    return (
        f'<div class="split">'
        f'<div class="split-bar"><i class="call" style="width:{cw:.1f}%"></i><i class="put" style="width:{pw:.1f}%"></i></div>'
        f'<div class="split-legend">'
        f'<span><i class="dot call"></i>Call <b>{kfmt(c)}</b></span>'
        f'<span><i class="dot put"></i>Put <b>{kfmt(p)}</b></span>'
        f'<span class="pc">P/C <b>{pc:.2f}</b></span>'
        f'</div></div>'
    )


def _is_noise(item: Dict[str, Any]) -> bool:
    """低价（<0.05）或极低量（<50 且名义<5万）视为噪音。"""
    lp = num(item.get("last_price"))
    vol = num(item.get("volume"))
    notional = abs(num(item.get("notional"), 0) or 0)
    if lp is not None and lp < 0.05:
        return True
    if vol is not None and vol < 50 and notional < 50000:
        return True
    return False


def delta_bars(items: List[Dict[str, Any]], limit: int = 3) -> Tuple[str, int, List[str]]:
    if not items:
        return '<div class="muted small">无显著 ΔOI 变动</div>', 0, []
    kept, dropped = [], []
    for it in items:
        v = num(it.get("delta_oi"))
        if v is None or v == 0:
            continue
        if _is_noise(it):
            dropped.append(f"{num(it.get('strike'), 0):.0f}{'P' if it.get('type') == 'put' else 'C'}")
        else:
            kept.append(it)
    if not kept:
        return '<div class="muted small">无通过流动性过滤的 ΔOI 变动</div>', len(dropped), dropped
    # 按名义金额排序（缺失时回退 ΔOI 绝对值）
    kept = sorted(kept, key=lambda x: abs(num(x.get("notional"), 0) or 0) or abs(num(x.get("delta_oi"), 0) or 0), reverse=True)[:limit]
    mx = max([abs(num(x.get("notional"), 0) or 0) or abs(num(x.get("delta_oi"), 0) or 0) for x in kept] + [1])
    rows = []
    for it in kept:
        v = num(it.get("delta_oi")) or 0
        mag = abs(num(it.get("notional"), 0) or 0) or abs(v)
        w = max(1.5, mag / mx * 50.0)
        side = "right" if v >= 0 else "left"
        cls = "put" if it.get("type") == "put" else "call"
        sign = "+" if v >= 0 else "−"
        vol = num(it.get("volume"))
        notional = num(it.get("notional"))
        extra = []
        if vol is not None:
            extra.append(f"成交 {vol:,.0f}")
        if notional is not None:
            extra.append(f"名义 ${abs(notional) / 1000:.0f}k")
        lp = num(it.get("last_price"))
        if lp is not None:
            extra.append(f"权利金 ${lp:.2f}")
        extra_txt = " · ".join(extra) if extra else "无成交量/名义字段"
        rows.append(
            f'<div class="drow">'
            f'<span class="dlabel"><b>{num(it.get("strike"), 0):.0f}{"P" if it.get("type") == "put" else "C"}</b>'
            f'<em class="{cls}">{sign}{abs(v) / 1000:.1f}k</em></span>'
            f'<span class="dtrack"><i class="{cls} {side}" style="width:{w:.1f}%"></i></span>'
            f'<span class="dsub">{esc(extra_txt)}</span>'
            f'</div>'
        )
    return "".join(rows), len(dropped), dropped


def wall_chip(label: str, wall: Optional[Dict[str, Any]], cstats: Optional[Dict[str, Any]] = None) -> str:
    if not wall:
        return f'<div class="level"><span>{label}</span><b class="dim">无</b><em>未达标</em></div>'
    cls_txt = str(wall.get("class", ""))
    sub_html = ""
    if cstats is not None:
        reasons = _lottery_reasons(cstats.get("mid"), cstats.get("vol"))
        sub = _vol_premium_txt(cstats.get("vol"), cstats.get("mid"))
        if reasons:
            cls_txt = "彩票/噪音"
            sub += " · 不计入有效墙位"
        sub_html = f'<small class="lv-sub{" bad" if reasons else ""}">{esc(sub)}</small>'
    return (
        f'<div class="level"><span>{label}</span>'
        f'<b>{num(wall.get("strike"), 0):.0f}</b>'
        f'<em class="{esc(cls_txt)}">{esc(cls_txt)}</em>{sub_html}</div>'
    )


def _forward_cards(snap: Dict[str, Any], chain_stats: Optional[Dict[str, Any]] = None) -> str:
    exps = ((snap.get("forward") or {}).get("expirations") or [])
    total_ois = {str(e.get("expiration")): (num(e.get("call_oi"), 0) or 0) + (num(e.get("put_oi"), 0) or 0) for e in exps}
    max_total = max(total_ois.values()) if total_ois else 1
    cards = []
    for e in exps:
        tags = []
        if e.get("dte") == 1:
            tags.append('<span class="badge amber">最近到期 · Gamma/磁吸窗口</span>')
        if total_ois.get(str(e.get("expiration"))) == max_total:
            tags.append('<span class="badge blue">四档总 OI 最大 · 结构锚</span>')
        cw = e.get("call_wall") or {}
        pw = e.get("put_wall") or {}
        cw_cs = _contract_stats(chain_stats, e.get("expiration"), cw.get("strike"), "call") if cw else None
        pw_cs = _contract_stats(chain_stats, e.get("expiration"), pw.get("strike"), "put") if pw else None
        if cw.get("class") == "PRIMARY":
            tags.append('<span class="badge violet">含 PRIMARY 墙位</span>')
        tags_html = "".join(tags) or '<span class="badge">无 PRIMARY 墙位</span>'
        fb = []
        if cw.get("fallback_from_remote"):
            f = cw["fallback_from_remote"]
            fb.append(f'远端回退 {num(f.get("strike"), 0):.0f}（{pct(f.get("distance_pct"), 2)}）')
        if pw.get("fallback_from_remote"):
            f = pw["fallback_from_remote"]
            fb.append(f'远端回退 {num(f.get("strike"), 0):.0f}（{pct(f.get("distance_pct"), 2)}）')
        bars, n_drop, dropped = delta_bars(e.get("top_delta_oi") or [])
        drop_txt = f'；已过滤 {n_drop} 条低价/低量：{"、".join(dropped)}' if n_drop else ""
        rolls = e.get("roll_candidates") or []
        roll_html = ""
        if rolls:
            rt = "；".join(
                f'{num(r.get("from_strike"), 0):.0f}{"P" if r.get("type") == "put" else "C"}→{num(r.get("to_strike"), 0):.0f}'
                f'（{signed_k(r.get("to_delta_oi"))}，{esc(r.get("confidence", ""))}）'
                for r in rolls
            )
            roll_html = f'<div class="roll"><span>移仓候选</span>{esc(rt)}</div>'
        activ = e.get("activity")
        de = num(e.get("delta_exposure"))
        dc = e.get("delta_confidence")
        meta = []
        if activ and str(activ).upper() not in ("N/A", "NONE"):
            meta.append(f"活跃度 {activ}")
        if de is not None:
            meta.append(f"Delta 敞口 {de / 1000:.0f}k")
        if dc and str(dc).upper() not in ("N/A", "NONE"):
            meta.append(f"ΔOI 可信度 {dc}")
        meta_html = f'<div class="fmeta">{esc(" · ".join(meta))}</div>' if meta else ""
        cards.append(
            f'<article class="fcard">'
            f'<header><div class="fdate">{esc(str(e.get("expiration", ""))[5:])}<span>{esc(e.get("expiration", ""))}</span></div>'
            f'<div class="ftags">{tags_html}</div></header>'
            f'{oi_split(e.get("call_oi"), e.get("put_oi"))}'
            f'<div class="levels">'
            f'<div class="level"><span>MaxPain</span><b>{num(e.get("max_pain"), 0):.0f}</b><em>结算参考</em></div>'
            f'{wall_chip("Call Wall", cw, cw_cs)}{wall_chip("Put Wall", pw, pw_cs)}</div>'
            + (f'<div class="fb-wrap">{"".join(f"<span class=fb>{esc(x)}</span>" for x in fb)}</div>' if fb else "")
            + f'{meta_html}'
            + f'<div class="dblock"><div class="dhead">ΔOI 最大变动（按名义金额；已滤低价/低量）</div>{bars}'
            + (f'<div class="dfoot">{esc(drop_txt)}</div>' if drop_txt else "")
            + f'</div>{roll_html}'
            f'<details><summary>展开：本档数据与口径</summary>'
            f'<p>OI 存量：Call {num(e.get("call_oi"), 0):,.0f} / Put {num(e.get("put_oi"), 0):,.0f}（合计 {total_ois.get(str(e.get("expiration")), 0):,.0f}）。'
            f'ExpMove ±{num(e.get("expmove_pct"), 0):.2f}%｜ATM IV {num(e.get("atm_iv"), 0) * 100:.1f}%｜ATM 行权价 {num(e.get("atm_strike"), 0):.0f}。'
            f'成交量：Call {kfmt(e.get("call_volume"))} / Put {kfmt(e.get("put_volume"))}。'
            f'ΔOI 为跨快照净变化，无法拆分开仓/平仓构成，不做方向推导。到期后该档集中位消失，结构位需按新到期档重看。</p></details>'
            f'</article>'
        )
    return f'<div class="fgrid">{"".join(cards)}</div>' if cards else '<div class="muted small">无分档数据</div>'


def _zero_dte_section(snap: Dict[str, Any]) -> str:
    z = snap.get("zero_dte") or {}
    if not z or not z.get("call_oi"):
        return (
            '<section class="card"><div class="sec-head"><div><div class="eyebrow">07 · 0DTE（今日到期）</div>'
            '<h2>本快照无 0DTE 区块</h2></div></div>'
            '<div class="note">该会话快照未包含 0DTE 数据（晚报 OCC 终值未发布时常见）；仅作数据缺口标注。</div></section>'
        )
    c = num(z.get("call_oi"), 0) or 1
    p = num(z.get("put_oi"), 0) or 0
    pc = p / c
    z_exp = num(z.get("expected_move_pct"), 0) or 0
    items = z.get("top_delta_oi") or []
    rows = []
    if items:
        mx = max([abs(num(x.get("delta_oi"), 0) or 0) for x in items] + [1])
        for it in sorted(items, key=lambda x: abs(num(x.get("delta_oi"), 0) or 0), reverse=True)[:3]:
            v = num(it.get("delta_oi"), 0) or 0
            w = max(1.5, abs(v) / mx * 50)
            cls = "put" if it.get("type") == "put" else "call"
            side = "right" if v >= 0 else "left"
            rows.append(
                f'<div class="drow"><span class="dlabel"><b>{num(it.get("strike"), 0):.0f}{"P" if it.get("type") == "put" else "C"}</b>'
                f'<em class="{cls}">{"+" if v >= 0 else "−"}{abs(v) / 1000:.1f}k</em></span>'
                f'<span class="dtrack"><i class="{cls} {side}" style="width:{w:.1f}%"></i></span></div>'
            )
    zrows = "".join(rows) or '<div class="muted small">无显著 ΔOI 变动</div>'
    return (
        f'<section class="card">'
        f'<div class="sec-head"><div><div class="eyebrow">07 · 0DTE（今日到期）</div>'
        f'<h2>今日 0DTE：P/C {pc:.2f}，预期波动 <span style="color:var(--amber)">±{z_exp:.2f}%</span>，MaxPain {num(z.get("max_pain"), 0):.0f}</h2></div>'
        f'<span class="badge amber">今日收盘后失效</span></div>'
        f'<div class="kpis">'
        f'<div class="kpi"><div class="kl">CALL OI</div><div class="kv" style="color:var(--call)">{kfmt(z.get("call_oi"))}</div><div class="ks">成交量 {kfmt(z.get("call_volume"))}</div></div>'
        f'<div class="kpi"><div class="kl">PUT OI</div><div class="kv" style="color:var(--put)">{kfmt(z.get("put_oi"))}</div><div class="ks">成交量 {kfmt(z.get("put_volume"))}</div></div>'
        f'<div class="kpi"><div class="kl">ATM IV</div><div class="kv">{num(z.get("atm_iv"), 0) * 100:.1f}%</div><div class="ks">ATM 行权价 {num(z.get("atm_strike"), 0):.0f}</div></div>'
        f'</div>'
        f'<div class="dblock" style="border-top:0;padding-top:4px"><div class="dhead">ΔOI 最大变动（今日到期档）</div>{zrows}</div>'
        f'<div class="note"><b>机制参考：</b>当日到期的 Gamma / 钉住行为由该档主导；上述 MaxPain 与集中位在今日收盘后全部失效。P/C = Put OI / Call OI（存量），不代表方向。</div>'
        f'</section>'
    )


def _radar_inner(radar: Optional[Dict[str, Any]]) -> Tuple[str, str, str, bool]:
    """返回 (title, subhtml, css_class, triggered_any)。"""
    if not radar:
        return "机会雷达：未接入", "本报告未收到 Setup 机械检查结果（不代表无触发）。", "radar", False
    if radar.get("error"):
        return "机会雷达：检测失败", f"{esc(radar.get('error'))}（不代表无触发）。", "radar", False
    ew = radar.get("event_window") or {}
    flags = ew.get("flags") or []
    wd = ew.get("window_days")
    if flags == ["CLEAN"]:
        ew_txt = f"CLEAN（未来 {wd} 个自然日无宏观/财报窗口）" if wd else "CLEAN"
    elif flags:
        ew_txt = "、".join(str(x) for x in flags) + (f"（窗口 {wd} 个自然日）" if wd else "")
    else:
        ew_txt = "未提供"
    trig = radar.get("triggered") or []
    if not trig:
        checked = radar.get("checked") or []
        names = "/".join(str(x) for x in checked) if checked else "—"
        return (
            "机会雷达：空",
            f"机械检查 {len(checked) or '—'} 个 Setup（{names}）均未触发；事件窗口：{ew_txt}。",
            "radar", False,
        )
    parts = []
    for item in trig:
        sid = item.get("setup_id", "?")
        card = item.get("card") or {}
        if card and card.get("n") is not None:
            rate = num(card.get("rate"))
            ci = card.get("ci") or (None, None)
            base = num(card.get("matched_base_rate"))
            lift = num(card.get("lift_pp"))
            seg = f"Setup {sid}："
            if rate is not None:
                seg += f"命中率 {rate * 100:.1f}%"
            if ci and ci[0] is not None:
                seg += f"（聚类稳健 95% CI {ci[0] * 100:.1f}%–{ci[1] * 100:.1f}%）"
            if base is not None:
                seg += f"｜同标的×月基率 {base * 100:.1f}%"
            if lift is not None:
                seg += f"｜超额 {lift:+.1f}pp"
            seg += f"｜{esc(card.get('evidence') or '观察级（不可作为信号）')}"
            parts.append(seg)
        else:
            parts.append(f"Setup {sid}：验证卡不可用（未达验证资格，不可作为信号）")
    return (
        "机会雷达：观察",
        f"Setup 已触发，未达验证资格，不可作为信号。{'；'.join(parts)}。事件窗口：{ew_txt}。",
        "radar warn", True,
    )


def _status_section(
    snap: Dict[str, Any],
    radar: Optional[Dict[str, Any]],
    lineage: Optional[Dict[str, Any]] = None,
) -> str:
    regime = snap.get("regime") or {}
    loc = snap.get("location") or {}
    p3 = snap.get("p3") or {}
    ctx = snap.get("context") or {}
    cw = (loc.get("walls_v1") or {}).get("call") or {}
    pw = (loc.get("walls_v1") or {}).get("put") or {}
    conc = loc.get("concentration") or []
    c750 = next((c for c in conc if num(c.get("strike")) == 750), None)
    gex_m = num((p3.get("gex") or {}).get("net_gex"), 0) / 1e6
    vix = num(ctx.get("vix"), 0)
    vix1 = num(((ctx.get("vol_environment") or {}).get("vix") or {}).get("change_1d_pct"), 0)
    ev = p3.get("event_flag") or {}
    ev_flags = ev.get("flags") or []
    ev_text = "CLEAN（未来 5 个自然日无宏观/财报窗口）" if ev_flags == ["CLEAN"] else ("、".join(ev_flags) or "—")
    dq = snap.get("data_quality") or {}
    su = snap.get("data_sufficiency") or {}
    miss = [k for k, v in su.items() if isinstance(v, str) and v.upper() == "INSUFFICIENT_DATA"]

    def qcls(v: Any) -> str:
        return "qA" if str(v).upper() in ("A", "B") else "qC"

    qgrid = "".join(
        f'<div class="qchip"><span>{esc(label)}</span><b class="{qcls(dq.get(key))}">{esc(dq.get(key, "—"))}</b></div>'
        for key, label in (("market_data", "市场数据"), ("options_structure", "期权结构"), ("flow", "资金流"), ("dealer_mechanism", "做市机制"))
    )
    regime_line = (
        f"趋势 <b>{esc(regime.get('trend', '—'))}</b> ｜ IV 档 <b>{esc(regime.get('iv_level', '—'))}</b> ｜ "
        f"状态年龄 <b>{esc(regime.get('age', '—'))}</b> 天 ｜ 位置 <b>{esc(loc.get('price_location', '—'))}</b> ｜ "
        f"Flip 来源 <b>{esc(loc.get('flip_source', '—'))}</b>"
    )
    lineage_parts = []
    created = str(snap.get("created_at") or "—")
    lineage_parts.append(f"快照创建 {created.replace('T', ' ')[:16]}")
    if snap.get("data_doc_ts"):
        lineage_parts.append(f"源文档 {str(snap.get('data_doc_ts')).replace('T', ' ')[:16]}")
    if snap.get("data_as_of"):
        lineage_parts.append(f"数据日 {snap.get('data_as_of')}")
    if ctx.get("context_as_of"):
        lineage_parts.append(f"上下文截止 {ctx.get('context_as_of')}")
    if ctx.get("context_source"):
        lineage_parts.append(f"上下文来源 {ctx.get('context_source')}")
    if snap.get("data_stale"):
        lineage_parts.append(f"data_stale TRUE（{snap.get('data_stale_reason') or '原因未提供'}）")
    if lineage is not None:
        cc = lineage.get("chain_captured_at")
        cs = lineage.get("chain_session")
        if cc:
            lineage_parts.append(f"链 captured_at {str(cc)[:16]}" + (f"（session {cs}）" if cs else ""))
        else:
            lineage_parts.append("链 captured_at N/A（当前链文件无该列）")
    lineage_txt = " ｜ ".join(lineage_parts)
    return (
        f'<section class="card">'
        f'<div class="sec-head"><div><div class="eyebrow">08 · 状态与证据</div>'
        f'<h2>三层状态：环境层 · 结构层 · 事件窗口</h2></div></div>'
        f'<div class="field-rows">'
        f'<div class="frow"><div class="fl">Regime<span>STATE</span></div><p>{regime_line}</p></div>'
        f'<div class="frow"><div class="fl">环境层<span>ENVIRONMENT</span></div>'
        f'<p>Gamma {esc(regime.get("gamma", "—"))}｜GEX（存量）<b>{gex_m:+.0f}M</b>｜VIX <b>{vix:.1f}</b>（1d {vix1:+.1f}%）。'
        f'<span class="evi cand">仅标注结构</span> 正 Gamma 的波动抑制未做等价验证，不启用“波动放大/抑制”结论。</p></div>'
        f'<div class="frow"><div class="fl">结构层<span>STRUCTURE</span></div>'
        f'<p>Call Wall <b>{num(cw.get("strike"), 0):.0f}（{esc(cw.get("classification", "—"))}）</b>，OI {kfmt(cw.get("oi"))}，距现价 {pct(cw.get("distance_pct"), 2)}；'
        f'Put Wall <b>{"未达标" if not loc.get("put_wall") else format(num(loc.get("put_wall"), 0), ".0f")}</b>；'
        f'近端 750 Call 集中 {kfmt(c750.get("oi")) if c750 else "—"}。<span class="evi fact">存量事实</span></p></div>'
        f'<div class="frow"><div class="fl">事件层<span>EVENT</span></div>'
        f'<p>窗口标记：<b>{esc(ev_text)}</b>。<span class="evi ref">机制参考</span> 无事件窗口时，不据此推导方向或波动结论。</p></div>'
        f'</div>'
        f'<div class="qgrid">{qgrid}</div>'
        + (f'<div class="note"><b>数据缺口（INSUFFICIENT_DATA）：</b>{esc("、".join(miss))}。缺失字段不参与判断。</div>' if miss else "")
        + f'<div class="note"><b>数据血缘：</b>{esc(lineage_txt)}。</div>'
        + f'</section>'
    )


def _risk_section(snap: Dict[str, Any], radar: Optional[Dict[str, Any]]) -> str:
    exps = ((snap.get("forward") or {}).get("expirations") or [])
    ctx = snap.get("context") or {}
    regime = snap.get("regime") or {}
    gex_m = num(((snap.get("p3") or {}).get("gex") or {}).get("net_gex"), 0) / 1e6
    vix = num(ctx.get("vix"), 0)
    vix1 = num(((ctx.get("vol_environment") or {}).get("vix") or {}).get("change_1d_pct"), 0)
    top_put = max(exps, key=lambda e: num(e.get("put_delta_oi"), 0) or 0) if exps else None
    top_call = max(exps, key=lambda e: num(e.get("call_delta_oi"), 0) or 0) if exps else None
    title, sub, cls, trig_any = _radar_inner(radar)

    risk_items = []
    risk_items.append(
        f'<div class="ritem"><span class="ico" style="background:var(--call)"></span><div class="tx">'
        f'<b>Gamma {esc(regime.get("gamma", "—"))} ｜ GEX {gex_m:+.0f}M</b>：正 Gamma 波动抑制未做等价验证——仅标注结构，不作断言。'
        f'<span class="evi ref">状态</span></div></div>'
    )
    risk_items.append(
        f'<div class="ritem"><span class="ico" style="background:var(--amber)"></span><div class="tx">'
        f'<b>VIX {vix:.1f}（1d {vix1:+.1f}%）</b>：仅标注波动环境，不做方向解读。<span class="evi ref">状态</span></div></div>'
    )
    if top_put is not None and num(top_put.get("put_delta_oi"), 0):
        dp = num(top_put.get("put_delta_oi"), 0)
        risk_items.append(
            f'<div class="ritem"><span class="ico" style="background:var(--put)"></span><div class="tx">'
            f'<b>{esc(str(top_put.get("expiration", ""))[5:])} Put 增仓（{signed_k(dp)}）</b>：OI 净变化无法拆分开/平仓构成；仅候选信号，不做方向推导。'
            f'<span class="evi cand">候选·未验证</span></div></div>'
        )
    if top_call is not None and num(top_call.get("call_delta_oi"), 0):
        dc = num(top_call.get("call_delta_oi"), 0)
        risk_items.append(
            f'<div class="ritem"><span class="ico" style="background:var(--call)"></span><div class="tx">'
            f'<b>{esc(str(top_call.get("expiration", ""))[5:])} Call 增仓（{signed_k(dc)}）</b>：同上，仅候选观察，不做方向推导。'
            f'<span class="evi cand">候选·未验证</span></div></div>'
        )
    if exps:
        e0 = exps[0]
        risk_items.append(
            f'<div class="ritem"><span class="ico" style="background:var(--faint)"></span><div class="tx">'
            f'<b>近期到期 {esc(str(e0.get("expiration", ""))[5:])}（剩 {e0.get("dte", "—")} 个交易日）</b>：该档集中位到期后消失，结构参考需迁移。'
            f'MaxPain {num(ctx.get("max_pain"), 0):.0f} 仅结算参考，不构成支撑/压力断言。</div></div>'
        )
    heading = "有 Setup 触发，但未达验证资格，不可作为信号" if trig_any else "全部为状态标注或候选观察，无可执行信号"
    return (
        f'<section class="card">'
        f'<div class="sec-head"><div><div class="eyebrow">09 · 风险 / 机会</div><h2>{esc(heading)}</h2></div></div>'
        f'<div class="risk-grid"><div class="rlist">{"".join(risk_items)}</div>'
        f'<div class="{cls}"><div class="rl">OPPORTUNITY RADAR</div><div class="rv">{esc(title)}</div><div class="rs">{sub}</div></div>'
        f'</div></section>'
    )


# ---------------------------------------------------------------- environment context

def _pct_card(title: str, value_txt: str, pct_val: Optional[float], asof: str,
              spark_vals: Optional[List[float]] = None, color: str = "#5b9dff") -> str:
    if pct_val is None:
        bar = '<div class="pbar"><i style="width:0%"></i></div>'
        pct_txt = "近1年分位 N/A"
    else:
        p = max(0.0, min(100.0, pct_val))
        bar = f'<div class="pbar"><i style="width:{p:.1f}%;background:{color}"></i></div>'
        pct_txt = f"近1年分位 {p:.0f}%"
    spark = sparkline_svg(spark_vals or [], color, w=110, h=30)
    return (
        f'<div class="pcard">'
        f'<div class="pt">{esc(title)}</div>'
        f'<div class="pv">{esc(value_txt)}</div>'
        f'{bar}<div class="pm"><span>{pct_txt}</span><span>{esc(asof or "—")}</span></div>'
        f'{spark}</div>'
    )


def _term_curve_svg(points: List[Tuple[str, float]]) -> str:
    if len(points) < 2:
        return '<div class="ena">N/A</div>'
    W, H = 320, 116
    x0, x1, top, bot = 28, 292, 16, 78
    vals = [v for _, v in points]
    lo, hi = min(vals) - 0.5, max(vals) + 0.5
    if hi - lo < 1:
        hi = lo + 1
    xs = [x0 + (x1 - x0) * i / (len(points) - 1) for i in range(len(points))]

    def y(v: float) -> float:
        return top + (hi - v) / (hi - lo) * (bot - top)

    pts = " ".join(f"{x:.1f},{y(v):.1f}" for x, (_, v) in zip(xs, points))
    parts = [
        f'<line x1="{x0}" y1="{bot + 6}" x2="{x1}" y2="{bot + 6}" stroke="#1e2833"/>',
        f'<polyline points="{pts}" fill="none" stroke="#5b9dff" stroke-width="2.2" stroke-linejoin="round"/>',
    ]
    for x, (label, v) in zip(xs, points):
        parts.append(
            f'<circle cx="{x:.1f}" cy="{y(v):.1f}" r="3.6" fill="#5b9dff" stroke="#0d1218" stroke-width="1.5"/>'
            f'<text x="{x:.1f}" y="{y(v) - 8:.1f}" fill="#cfe0f2" font-size="10.5" font-weight="700" text-anchor="middle">{v:.2f}</text>'
            f'<text x="{x:.1f}" y="{bot + 24}" fill="#9cafc2" font-size="10" text-anchor="middle">{esc(label)}</text>'
        )
    return f'<svg class="env-chart" viewBox="0 0 {W} {H}">' + "".join(parts) + "</svg>"


def _hist_vals(history: Optional[Dict[str, List[Tuple[str, float]]]], name: str) -> List[float]:
    rows = (history or {}).get(name) or []
    return [float(v) for _, v in rows if v is not None]


def _hist_last_date(history: Optional[Dict[str, List[Tuple[str, float]]]], name: str) -> str:
    rows = (history or {}).get(name) or []
    return str(rows[-1][0]) if rows else ""


def _ratio_series(history: Optional[Dict[str, List[Tuple[str, float]]]]) -> List[float]:
    a = dict((history or {}).get("VIX") or [])
    b = dict((history or {}).get("VIX3M") or [])
    out = []
    for d in sorted(set(a) & set(b)):
        if b[d]:
            out.append(float(a[d]) / float(b[d]))
    return out


def _sector_html(snap: Dict[str, Any]) -> str:
    ctx = snap.get("context") or {}
    status = ctx.get("sector_mapping_status")
    etf = ctx.get("sector_etf")
    if status == "NO_SECTOR_PROXY":
        return '<span class="na">N/A（无可靠板块代理）</span>'
    if status == "INSUFFICIENT_DATA":
        return '<span class="na">N/A（数据不足）</span>'
    if status != "PROXY" or not etf:
        return '<span class="na">N/A（本快照未提供）</span>'

    def w(tag: str, pp_key: str, lbl_key: str) -> str:
        pp = num(ctx.get(pp_key))
        lbl = ctx.get(lbl_key)
        if pp is None:
            return f'<span class="swin"><i>{esc(tag)}</i><b>—</b></span>'
        lt = f'<em>{esc(lbl)}</em>' if lbl else ""
        return f'<span class="swin"><i>{esc(tag)}</i><b>{pp:+.2f}pp</b>{lt}</span>'

    tr = num(ctx.get("ticker_return"))
    sr = num(ctx.get("sector_return"))
    ret_txt = ""
    if tr is not None or sr is not None:
        ret_txt = (
            f'<span class="sret">标的 {tr * 100:+.2f}%｜{esc(etf)} {sr * 100:+.2f}%</span>'
            if (tr is not None and sr is not None) else ""
        )
    return (
        f'<span class="sector-ok">相对 {esc(etf)}</span>'
        + w("1D", "sector_relative_pp", "sector_relative")
        + w("5D", "sector_relative_5d_pp", "sector_relative_5d")
        + w("20D", "sector_relative_20d_pp", "sector_relative_20d")
        + ret_txt
    )


def _env_section(snap: Dict[str, Any], context_history: Optional[Dict[str, List[Tuple[str, float]]]] = None) -> str:
    ctx = snap.get("context") or {}
    spy = num(ctx.get("spy_return"))
    qqq = num(ctx.get("qqq_return"))
    vix = num(ctx.get("vix"))
    vix9d = num(ctx.get("vix9d"))
    vix3m = num(ctx.get("vix3m"))
    vix6m = num(ctx.get("vix6m"))
    ratio = num(ctx.get("vix_term_ratio_3m"))
    term = ctx.get("vix_term_structure")
    term_pct = num(ctx.get("vix_term_percentile_1y"))
    vix_pct = num(ctx.get("vix_percentile_1y"))
    vvix = num(ctx.get("vvix"))
    vvix_pct = num(ctx.get("vvix_percentile_1y"))
    skew = num(ctx.get("skew_index"))
    skew_pct = num(ctx.get("skew_percentile_1y"))
    us10 = num(ctx.get("us10y"))
    us5 = num(ctx.get("us5y"))
    us3m = num(ctx.get("us3m"))
    dxy = num(ctx.get("dxy"))
    dxy_ret = num(ctx.get("dxy_return_1d"))
    asof = str(ctx.get("context_as_of") or "—")
    source = str(ctx.get("context_source") or "—")
    new_present = any(
        v is not None for v in (spy, qqq, vix9d, vix3m, vix6m, ratio, term_pct,
                                vix_pct, vvix, vvix_pct, skew, skew_pct, us10, us5, us3m, dxy)
    )
    sector_line = _sector_html(snap)
    sector_block = (
        '<div class="sector-strip"><span class="sector-v">'
        f'{sector_line}</span></div>'
    )
    disclaimer = (
        '<div class="note"><b>描述性声明：</b>以上仅描述波动/风险状态，不预测涨跌方向，不进入 Direction Edge。'
        '相对板块为简单收益差（非 beta 调整），1D 相对强弱对未来 3 日相对收益几乎没有预测力，只能作为背景。</div>'
    )
    if not new_present:
        return (
            '<section class="card">'
            '<div class="sec-head"><div><div class="eyebrow">01 · 市场环境背景</div>'
            '<h2>环境背景：本快照未提供新增字段（N/A）</h2></div></div>'
            f'<p class="sec-sub">上下文截止 {esc(asof)} · 来源 {esc(source)}。该快照生成时新字段尚未并入，缺失不猜数、不回填。</p>'
            + sector_block + disclaimer + '</section>'
        )

    ret_txt = []
    if spy is not None:
        ret_txt.append(f"SPY {spy * 100:+.2f}%")
    if qqq is not None:
        ret_txt.append(f"QQQ {qqq * 100:+.2f}%")
    vix_ret = num(ctx.get("vix_return_1d"))
    vix_txt = f"{vix:.2f}" if vix is not None else "—"
    vix_sub = f"（1D {vix_ret * 100:+.2f}%）" if vix_ret is not None else ""
    term_label = {"CONTANGO": "正向 CONTANGO", "BACKWARDATION": "倒挂 BACKWARDATION", "FLAT": "平坦 FLAT"}.get(str(term), "N/A")

    pts: List[Tuple[str, float]] = []
    if vix9d is not None:
        pts.append(("VIX9D", vix9d))
    if vix is not None:
        pts.append(("VIX", vix))
    if vix3m is not None:
        pts.append(("VIX3M", vix3m))
    if vix6m is not None:
        pts.append(("VIX6M", vix6m))
    curve_html = _term_curve_svg(pts) if len(pts) >= 2 else '<div class="ena">N/A</div>'

    # 百分位卡片
    vix_asof = _hist_last_date(context_history, "VIX") or asof
    ratio_last = _hist_last_date(context_history, "VIX3M") or asof
    vvix_asof = _hist_last_date(context_history, "VVIX") or asof
    skew_asof = _hist_last_date(context_history, "SKEW") or asof
    cards = (
        _pct_card("VIX", f"{vix:.2f}{vix_sub}", vix_pct, vix_asof, _hist_vals(context_history, "VIX"))
        + _pct_card("VIX/VIX3M", f"{ratio:.3f}" if ratio is not None else "—", term_pct, ratio_last,
                    _ratio_series(context_history) or None)
        + _pct_card("VVIX", f"{vvix:.1f}" if vvix is not None else "—", vvix_pct, vvix_asof,
                    _hist_vals(context_history, "VVIX"))
        + _pct_card("SKEW", f"{skew:.1f}" if skew is not None else "—", skew_pct, skew_asof,
                    _hist_vals(context_history, "SKEW"), color="#f2c14e")
    )
    rates = []
    if us10 is not None:
        rates.append(f"10Y {us10:.2f}%")
    if us5 is not None:
        rates.append(f"5Y {us5:.2f}%")
    if us3m is not None:
        rates.append(f"3M {us3m:.2f}%")
    if dxy is not None:
        dt = f"DXY {dxy:.2f}"
        if dxy_ret is not None:
            dt += f"（1D {dxy_ret * 100:+.2f}%）"
        rates.append(dt)
    rates_txt = " ｜ ".join(rates) if rates else "N/A"
    claim = f"环境背景（描述性，不判方向）：{(' / '.join(ret_txt)) or 'N/A'} ｜ VIX期限 {term_label}"
    if ratio is not None:
        claim += f"（VIX/VIX3M {ratio:.3f}"
        if term_pct is not None:
            claim += f"，近1年分位 {term_pct:.0f}%"
        claim += "）"
    claim += f" ｜ VVIX {vvix:.1f} ｜ SKEW {skew:.1f}" if (vvix is not None and skew is not None) else ""
    return (
        '<section class="card">'
        '<div class="sec-head"><div><div class="eyebrow">01 · 市场环境背景</div>'
        f'<h2>{esc(claim)}</h2></div></div>'
        f'<p class="sec-sub">全局字段（所有标的共用）· 上下文截止 {esc(asof)} · 来源 {esc(source)}。'
        '只描述波动/风险状态，不预测涨跌方向，不进入 Direction Edge。</p>'
        f'<div class="pct-grid">{cards}</div>'
        f'<div class="env-two"><div class="env-box"><div class="env-h">VIX 期限曲线（VIX9D / VIX / VIX3M / VIX6M）</div>{curve_html}</div>'
        f'<div class="env-box"><div class="env-h">利率 / 美元</div><div class="rates">{esc(rates_txt)}</div>'
        f'<div class="env-h" style="margin-top:10px">本标的相对板块（描述性，不判方向）</div>{sector_block}</div></div>'
        + disclaimer + '</section>'
    )


# ---------------------------------------------------------------- overview page

def _ov_radar_label(radar: Optional[Dict[str, Any]]) -> Tuple[str, str]:
    """返回 (文案, css 类)。"""
    if not radar:
        return "未接入", "ov-badge"
    if radar.get("error"):
        return "检测失败", "ov-badge amber"
    trig = radar.get("triggered") or []
    if trig:
        ids = "+".join(str(x.get("setup_id", "?")) for x in trig)
        return f"观察 {ids}", "ov-badge amber"
    return "空", "ov-badge ok"


PRIORITY_TICKERS = ["SPY", "QQQ", "IWM", "SOXX", "GDX", "SLV"]


def _ticker_sort_key(ticker: Any) -> tuple:
    t = str(ticker).upper()
    try:
        return (0, PRIORITY_TICKERS.index(t), t)
    except ValueError:
        return (1, 0, t)


def _overview_snapshot_time(entries: List[Dict[str, Any]]) -> str:
    """总览页顶部显示的快照时点（取所有标的快照时间的汇总）。"""
    stamps = []
    for item in entries:
        snap = item.get("snap") or {}
        ts = str(snap.get("created_at") or "").replace("T", " ")[:16]
        if ts:
            stamps.append(ts)
    if not stamps:
        return "—"
    uniq = sorted(set(stamps))
    if len(uniq) == 1:
        return f"{uniq[0]} ET"
    return f"{uniq[0]} – {uniq[-1].split(' ')[-1]} ET"


def render_overview(entries: List[Dict[str, Any]], date_label: str = "") -> str:
    """多标的总览页：每标的卡片，点击进入详情页。"""
    cards = []
    for item in sorted(entries, key=lambda x: _ticker_sort_key(x.get("ticker", ""))):
        t = str(item.get("ticker", "?")).upper()
        snap = item.get("snap") or {}
        radar = item.get("radar")
        href = str(item.get("href") or f"tickers/{t}.html")
        loc = snap.get("location") or {}
        spot = num(snap.get("spot")) or 0.0
        flip = num(loc.get("flip_primary"))
        fd = ((spot / flip - 1) * 100) if (spot and flip) else None
        gamma = str((snap.get("regime") or {}).get("gamma", "—"))
        gex_m = num(((snap.get("p3") or {}).get("gex") or {}).get("net_gex"), 0) / 1e6
        cw = num(loc.get("call_wall"))
        pw = num(loc.get("put_wall"))
        chain_stats = item.get("chain_stats")
        cw_st = _strike_stats(chain_stats, cw, "call") if cw is not None else None
        pw_st = _strike_stats(chain_stats, pw, "put") if pw is not None else None
        cw_txt = "无"
        if cw is not None:
            cw_txt = f"{cw:.0f} 彩票/噪音" if (cw_st and _lottery_reasons(cw_st.get("wmid"), cw_st.get("vol"))) else f"{cw:.0f}"
        pw_txt = "未达标"
        if pw is not None:
            pw_txt = f"{pw:.0f} 彩票/噪音" if (pw_st and _lottery_reasons(pw_st.get("wmid"), pw_st.get("vol"))) else f"{pw:.0f}"
        exps = ((snap.get("forward") or {}).get("expirations") or [])
        e0 = exps[0] if exps else {}
        sess = "晨报" if str(snap.get("session")) == "morning" else "晚报"
        rl, rcls = _ov_radar_label(radar)
        ew = (radar or {}).get("event_window") or {}
        flags = ew.get("flags") or []
        ew_txt = "事件窗口 CLEAN" if flags == ["CLEAN"] else ("事件窗口 " + "、".join(str(x) for x in flags) if flags else "事件窗口 —")
        fd_txt = f"{fd:+.2f}%" if fd is not None else "—"
        fd_cls = "up" if (fd or 0) > 0 else ("down" if (fd or 0) < 0 else "")
        search = " ".join([t, gamma, rl]).lower()
        cards.append(
            f'<a class="ov-card" href="{esc(href)}" data-ticker="{esc(t)}" data-fd="{abs(fd) if fd is not None else 999}" data-trig="{1 if (radar or {}).get("triggered") else 0}" data-search="{esc(search)}">'
            f'<div class="ov-top"><div><span class="ov-tk">{esc(t)}</span><span class="ov-sess">{esc(sess)}</span></div>'
            f'<span class="{rcls}">机会雷达：{esc(rl)}</span></div>'
            f'<div class="ov-spot">{spot:.2f} <span class="ov-fd {fd_cls}">距Flip {esc(fd_txt)}</span></div>'
            f'<div class="ov-grid2">'
            f'<div><i>GAMMA</i><b>{esc(gamma)}</b></div>'
            f'<div><i>GEX</i><b>{gex_m:+.0f}M</b></div>'
            f'<div><i>Call Wall</i><b>{esc(cw_txt)}</b></div>'
            f'<div><i>Put Wall</i><b>{esc(pw_txt)}</b></div>'
            f'</div>'
            f'<div class="ov-foot"><span>{esc(str(e0.get("expiration", ""))[5:])} 到期 · DTE {e0.get("dte", "—")}</span>'
            f'<span>{esc(ew_txt)}</span></div>'
            f'</a>'
        )
    body = "".join(cards) or '<div class="muted">无可用快照</div>'
    snap_time = _overview_snapshot_time(entries)
    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>期权视觉简报 · {esc(date_label)}</title>
<style>{CSS}</style>
</head>
<body>
<header class="topbar"><div class="inner">
  <div class="brand"><span class="tk">期权视觉简报</span><span class="sub">{esc(date_label)} · 多标的总览</span></div>
  <span class="data-note">快照时点 {esc(snap_time)}</span>
</div></header>
<main class="wrap">
  <section class="hero" style="padding-top:18px">
    <div class="kicker">OVERVIEW · 多标的总览</div>
    <h2 style="font-size:22px;margin:4px 0 8px">按标的查看当日结构与机会雷达状态</h2>
    <p class="sec-sub" style="margin-bottom:4px">快照时点：<b style="color:var(--text)">{esc(snap_time)}</b></p>
    <p class="sec-sub" style="margin-bottom:12px">数据同源：每张卡片来自同一份快照；所有 Setup 状态均为机械检查结果，未达验证资格不可作为信号。</p>
    <div class="ov-tools">
      <input id="ovSearch" class="ov-input" placeholder="搜索标的 / Gamma / 状态…" autocomplete="off">
      <select id="ovSort" class="ov-input">
        <option value="ticker">默认排序（重点优先）</option>
        <option value="fd">按距 Flip 绝对值</option>
        <option value="trig">Setup 触发在前</option>
      </select>
    </div>
  </section>
  <div class="ov-grid" id="ovGrid">{body}</div>
  <footer>
    <p class="strong">本页只汇总同一批快照字段与 Setup 机械检查结果，不新增方向性结论。</p>
    <p>本报告为盘前/盘后风险提醒，不构成交易建议。</p>
  </footer>
</main>
<script>
(function(){{
  var grid=document.getElementById('ovGrid');
  var items=Array.prototype.slice.call(grid.children).filter(function(el){{return el.classList.contains('ov-card');}});
  var inp=document.getElementById('ovSearch'), sel=document.getElementById('ovSort');
  var PRIORITY={json.dumps(PRIORITY_TICKERS)};
  function rank(t){{var i=PRIORITY.indexOf(t); return i<0?PRIORITY.length:i;}}
  function cmpDefault(a,b){{
    var ra=rank(a.dataset.ticker), rb=rank(b.dataset.ticker);
    if(ra!==rb) return ra-rb;
    return a.dataset.ticker.localeCompare(b.dataset.ticker);
  }}
  function apply(){{
    var q=(inp.value||'').toLowerCase().trim();
    var mode=sel.value;
    items.sort(function(a,b){{
      if(mode==='fd'){{return parseFloat(a.dataset.fd)-parseFloat(b.dataset.fd) || cmpDefault(a,b);}}
      if(mode==='trig'){{return parseInt(b.dataset.trig)-parseInt(a.dataset.trig) || cmpDefault(a,b);}}
      return cmpDefault(a,b);
    }});
    items.forEach(function(el){{
      var hit=!q || (el.dataset.search||'').indexOf(q)>=0 || (el.dataset.ticker||'').toLowerCase().indexOf(q)>=0;
      el.style.display=hit?'':'none';
      grid.appendChild(el);
    }});
  }}
  inp.addEventListener('input',apply); sel.addEventListener('change',apply);
  apply();
}})();
</script>
</body>
</html>
"""


# ---------------------------------------------------------------- CSS

CSS = """
:root{
  --bg:#0a0e13; --panel:#111821; --panel2:#0e141c; --line:#1d2834; --line2:#16202a;
  --text:#e9eff6; --muted:#a9b7c8; --dim:#8192a4; --faint:#5a6b7d;
  --accent:#5b9dff; --call:#4aa3ff; --put:#ff9f5a; --amber:#f2c14e;
  --red:#ff6b6b; --green:#4cd08a; --violet:#a58bff;
}
*{box-sizing:border-box}
html,body{margin:0;padding:0;overflow-x:hidden}
body{
  background:radial-gradient(1100px 500px at 50% -180px, rgba(91,157,255,.10), transparent 60%), var(--bg);
  color:var(--text);
  font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC","Microsoft YaHei","Noto Sans SC",sans-serif;
  font-size:14px; line-height:1.55; font-variant-numeric:tabular-nums; -webkit-font-smoothing:antialiased;
}
.wrap{max-width:820px;margin:0 auto;padding:0 18px 56px}
.topbar{position:sticky;top:0;z-index:20;background:rgba(10,14,19,.87);backdrop-filter:blur(14px);border-bottom:1px solid var(--line2)}
.topbar .inner{max-width:820px;margin:0 auto;padding:11px 18px;display:flex;align-items:center;justify-content:space-between;gap:12px}
.brand{display:flex;align-items:baseline;gap:10px;min-width:0}
.brand .tk{font-size:19px;font-weight:800;letter-spacing:.02em}
.brand .sub{font-size:12px;color:var(--muted);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.brand .pill{font-size:11px;font-weight:700;color:#0a0e13;background:var(--accent);padding:2px 7px;border-radius:5px}
.data-note{font-size:11px;color:var(--muted);border:1px solid var(--line);padding:3px 8px;border-radius:999px;white-space:nowrap}
.hero{padding:26px 0 4px}
.hero-grid{display:grid;grid-template-columns:1.1fr 1.5fr;gap:18px;align-items:end}
.kicker{font-size:11px;letter-spacing:.14em;color:var(--dim);text-transform:uppercase;margin-bottom:4px}
.price{font-size:64px;font-weight:800;letter-spacing:-.025em;line-height:1}
.under-price{font-size:12px;color:var(--muted);margin-top:8px}
.chips{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px}
.chip{background:linear-gradient(180deg,#131b25,#101720);border:1px solid var(--line);border-radius:12px;padding:10px 11px;min-width:0}
.chip .cl{font-size:10.5px;color:var(--dim);letter-spacing:.04em}
.chip .cv{font-size:19px;font-weight:750;margin-top:2px;white-space:nowrap}
.chip .cs{font-size:11px;color:var(--muted);margin-top:1px;white-space:normal;line-height:1.35}
.chip .cv.up{color:var(--green)} .chip .cv.down{color:var(--red)} .chip .cv.neu{color:var(--amber)}
.verdict{margin:18px 0 26px;padding:13px 16px;border-radius:12px;border:1px solid rgba(91,157,255,.28);background:linear-gradient(90deg,rgba(91,157,255,.10),rgba(91,157,255,.02));display:flex;gap:12px;align-items:flex-start}
.verdict .bar{width:3px;align-self:stretch;border-radius:2px;background:var(--accent);flex:none}
.verdict p{margin:0;font-size:14.5px}
.verdict p b{font-weight:750}
.verdict .tag{display:inline-block;font-size:10.5px;color:var(--muted);border:1px solid var(--line);border-radius:5px;padding:1px 6px;margin-right:6px;vertical-align:1px}
.card{background:linear-gradient(180deg,rgba(20,27,37,.92),rgba(14,20,28,.92));border:1px solid var(--line);border-radius:16px;padding:20px 20px 18px;margin:0 0 16px;box-shadow:0 1px 0 rgba(255,255,255,.03) inset}
.sec-head{display:flex;align-items:flex-start;justify-content:space-between;gap:14px;margin-bottom:10px}
.eyebrow{font-size:10.5px;letter-spacing:.13em;color:var(--accent);font-weight:700;margin-bottom:4px}
h2{font-size:18px;line-height:1.35;margin:0;font-weight:700;letter-spacing:-.01em}
.sec-sub{font-size:12px;color:var(--muted);margin:5px 0 14px}
.chart{display:block;width:100%;height:auto}
.chart-scroll{overflow-x:auto;overflow-y:hidden;-webkit-overflow-scrolling:touch;margin:0 -4px;padding:0 4px}
.chart-scroll svg.chart{min-width:660px}
.swipe{display:none;font-size:10.5px;color:var(--dim);text-align:center;margin-top:2px}
.legend{display:flex;flex-wrap:wrap;gap:14px;margin-top:10px;font-size:11px;color:var(--muted)}
.legend i{display:inline-block;width:16px;height:0;border-top:2px solid;vertical-align:middle;margin-right:5px}
.legend .sw{display:inline-block;width:10px;height:10px;border-radius:3px;vertical-align:-1px;margin-right:5px}
.note{font-size:11.5px;color:var(--dim);line-height:1.6;margin-top:12px;padding-top:11px;border-top:1px dashed var(--line)}
.note b{color:var(--muted);font-weight:600}
.muted{color:var(--muted)} .small{font-size:11.5px}
.cmp-grid{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:8px}
.cmp-card{border:1px solid var(--line2);border-radius:10px;padding:9px 10px;background:var(--panel2);min-width:0}
.cmp-l{font-size:10px;color:var(--dim);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.cmp-v{font-size:17px;font-weight:750;margin-top:1px;white-space:nowrap}
.cmp-d{font-size:10.5px;color:var(--muted);white-space:nowrap}
.cmp-d span{color:var(--dim)}
.spark{width:100%;height:30px;margin-top:4px;display:block}
.qgrid4{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px;margin-top:12px}
.qcard{border:1px solid var(--line2);border-radius:10px;padding:9px 10px;background:var(--panel2);min-width:0}
.ql{font-size:10px;color:var(--dim);letter-spacing:.03em}
.qv{font-size:17px;font-weight:750;margin-top:1px}
.qs{font-size:10.5px;color:var(--muted);margin-top:2px;line-height:1.4}
.paths{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.path{border:1px solid var(--line);border-radius:12px;padding:12px 14px;background:var(--panel2)}
.path .dir{font-size:11px;letter-spacing:.06em;color:var(--dim)}
.path .val{font-size:18px;font-weight:750;margin:3px 0 4px}
.path .val.up{color:var(--call)} .path .val.down{color:var(--put)}
.path .desc{font-size:12px;color:var(--muted)}
.path .desc b{color:var(--text);font-weight:650}
.vol-grid{display:grid;grid-template-columns:1.1fr 1fr;gap:14px}
.vol-bars{display:flex;flex-direction:column;gap:8px;justify-content:center}
.vrow{display:grid;grid-template-columns:92px 1fr 52px 70px;gap:8px;align-items:center}
.vlabel{font-size:11px;color:var(--muted)}
.vtrack{height:10px;border-radius:5px;background:#18222d;overflow:hidden;display:block}
.vtrack i{display:block;height:100%;border-radius:5px}
.vval{font-size:12px;font-weight:700;text-align:right}
.vnote{font-size:10px;color:var(--dim)}
.vchips{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:6px}
.vchip{border:1px solid var(--line2);border-radius:9px;padding:7px 9px;background:var(--panel2);min-width:0}
.vcl{font-size:10px;color:var(--dim)}
.vcv{font-size:16px;font-weight:750}
.vcs{font-size:10px;color:var(--muted);white-space:normal;line-height:1.35}
.exp-row{display:grid;grid-template-columns:96px 160px 1fr;gap:14px;align-items:center;padding:11px 0;border-top:1px solid var(--line2)}
.exp-row:first-of-type{border-top:0;padding-top:4px}
.exp-id{display:flex;flex-direction:column}
.exp-id b{font-size:16px;font-weight:750}
.exp-id span{font-size:11px;color:var(--muted)}
.exp-metrics{display:flex;gap:14px}
.exp-metrics .m{display:flex;flex-direction:column}
.exp-metrics .m i{font-style:normal;font-size:10px;color:var(--dim)}
.exp-metrics .m b{font-size:13px;font-weight:650}
.exp-bars{display:flex;flex-direction:column;gap:5px}
.bar-line{display:grid;grid-template-columns:18px 1fr 52px;gap:7px;align-items:center}
.tag{font-size:10px;font-weight:750;text-align:center;border-radius:4px;padding:1px 0}
.tag.put,.dot.put,.dlabel em.put{color:var(--put)}
.tag.put{background:rgba(255,159,90,.14)}
.tag.call,.dot.call,.dlabel em.call{color:var(--call)}
.tag.call{background:rgba(74,163,255,.14)}
.track{height:8px;border-radius:4px;background:#18222d;overflow:hidden;display:block}
.track i{display:block;height:100%;border-radius:4px}
.track i.put{background:linear-gradient(90deg,rgba(255,159,90,.55),var(--put))}
.track i.call{background:linear-gradient(90deg,rgba(74,163,255,.55),var(--call))}
.bar-line .num{font-size:11.5px;color:var(--muted);text-align:right}
.term-head{display:flex;justify-content:space-between;align-items:baseline;margin:14px 0 2px}
.term-head .t{font-size:11px;letter-spacing:.08em;color:var(--dim)}
.fgrid{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.fcard{border:1px solid var(--line);border-radius:13px;background:var(--panel2);padding:14px}
.fcard header{display:flex;justify-content:space-between;gap:8px;align-items:flex-start;margin-bottom:11px}
.fdate{font-size:20px;font-weight:800;line-height:1.05}
.fdate span{display:block;font-size:10px;color:var(--dim);font-weight:500;letter-spacing:.04em}
.ftags{display:flex;flex-direction:column;gap:4px;align-items:flex-end}
.badge{display:inline-block;font-size:10px;line-height:1.4;padding:2px 6px;border-radius:5px;border:1px solid var(--line);color:var(--muted);white-space:nowrap}
.badge.amber{color:var(--amber);border-color:rgba(242,193,78,.35);background:rgba(242,193,78,.08)}
.badge.blue{color:var(--call);border-color:rgba(74,163,255,.35);background:rgba(74,163,255,.08)}
.badge.violet{color:var(--violet);border-color:rgba(165,139,255,.35);background:rgba(165,139,255,.08)}
.split-bar{display:flex;height:9px;border-radius:5px;overflow:hidden;background:#18222d;gap:2px}
.split-bar i{display:block;height:100%}
.split-bar i.call{background:var(--call)} .split-bar i.put{background:var(--put)}
.split-legend{display:flex;gap:12px;font-size:11px;color:var(--muted);margin-top:6px;flex-wrap:wrap}
.split-legend b{color:var(--text);font-weight:650}
.split-legend .pc{margin-left:auto;color:var(--text)}
.dot{display:inline-block;width:7px;height:7px;border-radius:50%;margin-right:4px;vertical-align:0}
.dot.call,.dot.put{background:currentColor}
.levels{display:grid;grid-template-columns:repeat(3,1fr);gap:6px;margin:11px 0 0}
.level{border:1px solid var(--line2);border-radius:9px;padding:7px 8px;min-width:0}
.level span{display:block;font-size:9.5px;color:var(--dim);white-space:nowrap}
.level b{font-size:15px;font-weight:750;display:inline-block}
.level em{font-style:normal;font-size:9px;margin-left:4px;color:var(--muted);white-space:nowrap}
.level b.dim{color:var(--dim)}
.level em.PRIMARY{color:var(--violet)} .level em.REMOTE{color:var(--put)} .level em.WEAK{color:var(--dim)}
.level em.LOTTERY{color:var(--amber)}
.lv-sub{display:block;font-size:9.5px;color:var(--muted);line-height:1.4;margin-top:1px}
.lv-sub.bad{color:var(--amber)}
.fb-wrap{display:flex;flex-wrap:wrap;gap:6px;margin-top:7px}
.fb{font-size:9.5px;color:var(--dim);border:1px dashed var(--line);border-radius:5px;padding:1px 5px}
.fmeta{font-size:10px;color:var(--muted);margin-top:6px}
.dblock{margin-top:12px;padding-top:10px;border-top:1px solid var(--line2)}
.dhead{font-size:10px;letter-spacing:.03em;color:var(--dim);margin-bottom:5px}
.drow{display:grid;grid-template-columns:84px 1fr;gap:6px 8px;align-items:center;padding:2.5px 0}
.dsub{grid-column:2;font-size:10px;color:var(--dim);margin-top:-3px}
.dlabel{display:flex;justify-content:space-between;font-size:11px;gap:4px}
.dlabel b{font-weight:650;color:var(--text)}
.dlabel em{font-style:normal;font-size:10.5px}
.dtrack{position:relative;height:7px;display:block}
.dtrack:before{content:"";position:absolute;left:50%;top:-2px;bottom:-2px;width:1px;background:#2a3848}
.dtrack i{position:absolute;top:0;height:100%;border-radius:3px;display:block}
.dtrack i.right{left:50%} .dtrack i.left{right:50%}
.dtrack i.call{background:linear-gradient(90deg,rgba(74,163,255,.45),var(--call))}
.dtrack i.put{background:linear-gradient(90deg,rgba(255,159,90,.45),var(--put))}
.dfoot{font-size:10px;color:var(--dim);margin-top:4px}
.roll{font-size:10.5px;color:var(--muted);margin-top:8px;padding-top:8px;border-top:1px dashed var(--line2)}
.roll span{font-size:9.5px;color:var(--dim);letter-spacing:.04em;margin-right:6px}
details{margin-top:10px}
summary{font-size:11px;color:var(--dim);cursor:pointer;outline:none}
details p{font-size:11.5px;color:var(--muted);margin:6px 0 0;line-height:1.6}
.kpis{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-bottom:6px}
.kpi{border:1px solid var(--line2);border-radius:10px;padding:9px 11px;background:var(--panel2)}
.kl{font-size:10px;color:var(--dim);letter-spacing:.04em}
.kv{font-size:21px;font-weight:750;margin-top:1px}
.ks{font-size:10px;color:var(--muted)}
.field-rows{display:flex;flex-direction:column;gap:9px}
.frow{display:grid;grid-template-columns:86px 1fr;gap:10px;padding:10px 0;border-top:1px solid var(--line2)}
.frow:first-child{border-top:0;padding-top:2px}
.frow .fl{font-size:11px;font-weight:700;color:var(--text);letter-spacing:.04em}
.frow .fl span{display:block;font-size:10px;font-weight:500;color:var(--dim)}
.frow p{margin:0;font-size:12.5px;color:var(--muted)}
.frow p b{color:var(--text);font-weight:650}
.evi{display:inline-block;font-size:10px;border:1px solid var(--line);border-radius:5px;padding:1px 6px;color:var(--muted);margin-left:6px;white-space:nowrap}
.evi.fact{color:var(--green);border-color:rgba(76,208,138,.32);background:rgba(76,208,138,.06)}
.evi.cand{color:var(--amber);border-color:rgba(242,193,78,.32);background:rgba(242,193,78,.06)}
.evi.ref{color:var(--call);border-color:rgba(74,163,255,.30);background:rgba(74,163,255,.06)}
.qgrid{display:grid;grid-template-columns:repeat(4,1fr);gap:7px;margin-top:12px}
.qchip{border:1px solid var(--line2);border-radius:9px;padding:6px 9px;display:flex;justify-content:space-between;align-items:center}
.qchip span{font-size:10.5px;color:var(--muted)}
.qchip b{font-size:14px}
.qA{color:var(--green)} .qC{color:var(--amber)}
.pct-grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px}
.pcard{border:1px solid var(--line2);border-radius:10px;padding:9px 10px;background:var(--panel2);min-width:0}
.pt{font-size:10px;color:var(--dim);letter-spacing:.03em}
.pv{font-size:18px;font-weight:750;margin-top:1px;white-space:nowrap}
.pv .sub{font-size:10px;font-weight:500;color:var(--muted)}
.pbar{height:6px;border-radius:3px;background:#18222d;overflow:hidden;margin-top:6px}
.pbar i{display:block;height:100%;border-radius:3px}
.pm{display:flex;justify-content:space-between;gap:6px;font-size:10px;color:var(--muted);margin-top:4px}
.pcard .spark{height:28px;margin-top:3px}
.env-two{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:10px}
.env-box{border:1px solid var(--line2);border-radius:10px;padding:10px 12px;background:var(--panel2);min-width:0}
.env-h{font-size:10px;letter-spacing:.05em;color:var(--dim);margin-bottom:2px}
.env-chart{display:block;width:100%;height:auto}
.ena{font-size:12px;color:var(--dim);padding:14px 0}
.rates{font-size:12.5px;color:var(--text);line-height:1.7}
.sector-strip{display:flex;flex-direction:column;gap:4px;margin-top:2px}
.sector-l{font-size:10px;color:var(--dim)}
.sector-v{display:flex;flex-wrap:wrap;gap:8px;align-items:center;font-size:12px;color:var(--muted)}
.sector-ok{color:var(--text);font-weight:650}
.swin{display:inline-flex;align-items:baseline;gap:4px;border:1px solid var(--line);border-radius:6px;padding:2px 6px;background:rgba(255,255,255,.02)}
.swin i{font-style:normal;font-size:10px;color:var(--dim)}
.swin b{font-size:12px;font-weight:700;color:var(--text)}
.swin em{font-style:normal;font-size:9.5px;color:var(--muted)}
.sret{font-size:10.5px;color:var(--muted)}
.na{color:var(--muted);font-size:12px}
.ov-tools{display:flex;gap:8px;flex-wrap:wrap}
.ov-input{background:var(--panel2);border:1px solid var(--line);color:var(--text);border-radius:8px;padding:7px 10px;font-size:12px;min-width:180px}
.ov-input:focus{outline:1px solid var(--accent)}
.ov-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin-top:6px}
.ov-card{display:block;text-decoration:none;color:inherit;border:1px solid var(--line);border-radius:13px;padding:12px;background:linear-gradient(180deg,rgba(20,27,37,.92),rgba(14,20,28,.92));transition:border-color .15s}
.ov-card:hover{border-color:rgba(91,157,255,.55)}
.ov-top{display:flex;justify-content:space-between;align-items:center;gap:6px}
.ov-tk{font-size:18px;font-weight:800}
.ov-sess{font-size:10px;color:var(--dim);margin-left:6px}
.ov-badge{font-size:10px;border:1px solid var(--line);border-radius:999px;padding:2px 7px;color:var(--muted);white-space:nowrap}
.ov-badge.ok{color:var(--green);border-color:rgba(76,208,138,.32)}
.ov-badge.amber{color:var(--amber);border-color:rgba(242,193,78,.35)}
.ov-spot{font-size:22px;font-weight:750;margin-top:7px}
.ov-fd{font-size:11px;font-weight:600;margin-left:6px;color:var(--muted)}
.ov-fd.up{color:var(--green)} .ov-fd.down{color:var(--red)}
.ov-grid2{display:grid;grid-template-columns:1fr 1fr;gap:4px 10px;margin-top:8px}
.ov-grid2 i{display:block;font-style:normal;font-size:9.5px;color:var(--dim)}
.ov-grid2 b{font-size:12.5px;font-weight:650}
.ov-foot{display:flex;justify-content:space-between;gap:6px;font-size:10px;color:var(--muted);margin-top:8px;border-top:1px dashed var(--line2);padding-top:6px}
.risk-grid{display:grid;grid-template-columns:1.45fr 1fr;gap:12px}
.rlist{display:flex;flex-direction:column;gap:8px}
.ritem{border:1px solid var(--line2);border-radius:10px;padding:9px 11px;display:flex;gap:9px;align-items:flex-start}
.ritem .ico{flex:none;width:6px;height:6px;border-radius:50%;margin-top:6px;background:var(--amber)}
.ritem .tx{font-size:12px;color:var(--muted)}
.ritem .tx b{color:var(--text);font-weight:650}
.radar{border:1px dashed var(--line);border-radius:11px;padding:14px;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;background:var(--panel2)}
.radar.warn{border-color:rgba(242,193,78,.4)}
.radar .rl{font-size:10px;letter-spacing:.1em;color:var(--dim);margin-bottom:6px}
.radar .rv{font-size:21px;font-weight:800;color:var(--muted)}
.radar.warn .rv{color:var(--amber)}
.radar .rs{font-size:11px;color:var(--dim);margin-top:5px;line-height:1.55;text-align:left}
footer{font-size:11px;color:var(--dim);line-height:1.65;padding:16px 4px 0}
footer p{margin:0 0 5px}
footer .strong{color:var(--muted)}
@media (max-width:680px){
  .hero-grid{grid-template-columns:1fr;gap:14px}
  .price{font-size:54px}
  .chips{grid-template-columns:1fr 1fr 1fr}
  .chip{padding:9px 9px}
  .chip .cv{font-size:16.5px}
  .chip .cs{white-space:normal;line-height:1.35}
  .data-note{display:none}
  .brand .sub{max-width:210px}
  .sec-head{flex-direction:column;gap:4px}
  .fgrid,.paths,.risk-grid,.vol-grid{grid-template-columns:1fr}
  .cmp-grid{grid-template-columns:repeat(2,minmax(0,1fr))}
  .qgrid4{grid-template-columns:repeat(2,minmax(0,1fr))}
  .pct-grid{grid-template-columns:repeat(2,minmax(0,1fr))}
  .env-two{grid-template-columns:1fr}
  .ov-grid{grid-template-columns:1fr}
  .exp-row{grid-template-columns:74px 1fr;row-gap:7px}
  .exp-bars{grid-column:1/-1}
  .fgrid .fcard{padding:13px}
  .kpis{grid-template-columns:1fr 1fr}
  .qgrid{grid-template-columns:1fr 1fr}
  .swipe{display:block}
}
"""


# ---------------------------------------------------------------- top-level render

def render_visual(
    snap: Dict[str, Any],
    ticker: str = "SPY",
    history: Optional[List[Dict[str, Any]]] = None,
    radar: Optional[Dict[str, Any]] = None,
    context_history: Optional[Dict[str, List[Tuple[str, float]]]] = None,
    lineage: Optional[Dict[str, Any]] = None,
    prev_close: Optional[float] = None,
    chain_stats: Optional[Dict[str, Any]] = None,
) -> str:
    spot = num(snap.get("spot")) or 0.0
    spot_ref = spot or 1.0
    loc = snap.get("location") or {}
    exps = ((snap.get("forward") or {}).get("expirations") or [])
    e1 = exps[0] if exps else {}
    expmove_pct = num(e1.get("expmove_pct")) or 0.0
    p3 = snap.get("p3") or {}
    ctx = snap.get("context") or {}
    regime = snap.get("regime") or {}
    created = str(snap.get("created_at") or "")
    date_s, time_s = created[:10], created[11:16]
    prev_close = num(prev_close) if prev_close is not None else None
    prev_chg = ((spot / prev_close - 1) * 100) if (spot and prev_close) else None
    prev_chg_txt = f"{prev_chg:+.2f}%" if prev_chg is not None else "—"
    prev_close_txt = f"{prev_close:.2f}" if prev_close is not None else "—"
    flip = num(loc.get("flip_primary"), spot)
    flip = flip if flip else spot
    flip_dist = (spot / flip - 1) * 100 if flip else 0.0
    cw = (loc.get("walls_v1") or {}).get("call") or {}
    pw = (loc.get("walls_v1") or {}).get("put") or {}
    gex_m = num((p3.get("gex") or {}).get("net_gex"), 0) / 1e6
    conc = loc.get("concentration") or []
    c750 = next((c for c in conc if num(c.get("strike")) == 750), None)
    cw_strike_raw = num(cw.get("strike"), num(loc.get("call_wall"), 0)) or 0
    cw_far = bool(spot and cw_strike_raw and abs(cw_strike_raw / spot - 1) > 0.15)
    cw_disp_strike = cw_strike_raw
    cw_disp_cls = cw.get("classification", "—")
    cw_disp_name = "Call Wall"
    if cw_far:
        above = [
            c for c in conc
            if c.get("type") == "call" and 0 < (num(c.get("strike"), 0) or 0) / spot - 1 <= 0.15
        ]
        if above:
            nearest = min(above, key=lambda c: num(c.get("strike"), 0) or 0)
            cw_disp_strike = num(nearest.get("strike"), 0) or cw_disp_strike
            cw_disp_cls = "观察"
            cw_disp_name = "Call 集中（全档聚合）"
    # 彩票/噪音校验（成交量 + 权利金；只做显示标注，不修改快照字段）
    cw_stat = _strike_stats(chain_stats, cw_disp_strike, "call") if cw_disp_strike else None
    cw_reasons = _lottery_reasons(cw_stat.get("wmid"), cw_stat.get("vol")) if cw_stat else []
    cw_bad_txt = "；".join(cw_reasons)
    pw_loc = num(loc.get("put_wall"))
    pw_strike_raw = pw_loc if pw_loc is not None else (num(pw.get("strike"), 0) or 0)
    pw_stat = _strike_stats(chain_stats, pw_strike_raw, "put") if pw_strike_raw else None
    pw_reasons = _lottery_reasons(pw_stat.get("wmid"), pw_stat.get("vol")) if pw_stat else []
    pw_bad_txt = "；".join(pw_reasons)
    fl_em = (flip_dist / expmove_pct) if expmove_pct else None
    fl_em_txt = f"{abs(fl_em):.1f}×EM" if fl_em is not None else ""
    session_zh = "晨简报" if str(snap.get("session")) == "morning" else "晚报"
    dq = snap.get("data_quality") or {}

    trail = list(history or [])
    if not trail or trail[-1] is not snap:
        # 避免同对象比较失败：按 created_at 去重后附加当前快照
        if not any(_asof(x) == _asof(snap) for x in trail):
            trail = trail + [snap]
    trail = sorted(trail, key=lambda s: _asof(s))[-6:]

    # ---- expiry rows
    max_delta = max([max(num(e.get("put_delta_oi"), 0) or 0, num(e.get("call_delta_oi"), 0) or 0) for e in exps] + [1])
    exp_rows = []
    for e in exps:
        pdel = num(e.get("put_delta_oi"))
        cdel = num(e.get("call_delta_oi"))
        pdv = pdel or 0
        cdv = cdel or 0
        ptxt = "—" if pdel is None else signed_k(pdel)
        ctxt = "—" if cdel is None else signed_k(cdel)
        exp_rows.append(
            f'<div class="exp-row">'
            f'<div class="exp-id"><b>{esc(str(e.get("expiration", ""))[5:])}</b><span>DTE {e.get("dte", "—")}</span></div>'
            f'<div class="exp-metrics">'
            f'<span class="m"><i>ExpMove</i><b>±{num(e.get("expmove_pct"), 0):.2f}%</b></span>'
            f'<span class="m"><i>ATM IV</i><b>{num(e.get("atm_iv"), 0) * 100:.1f}%</b></span>'
            f'</div>'
            f'<div class="exp-bars">'
            f'<div class="bar-line"><span class="tag put">P</span><span class="track"><i class="put" style="width:{pdv / max_delta * 100:.1f}%"></i></span><span class="num">{ptxt}</span></div>'
            f'<div class="bar-line"><span class="tag call">C</span><span class="track"><i class="call" style="width:{cdv / max_delta * 100:.1f}%"></i></span><span class="num">{ctxt}</span></div>'
            f'</div></div>'
        )
    exps_note = ""
    if str(snap.get("session")) == "evening" and exps and all(
        (num(e.get("put_delta_oi"), 0) or 0) == 0 and (num(e.get("call_delta_oi"), 0) or 0) == 0 for e in exps
    ):
        exps_note = '<div class="note"><b>口径：</b>晚报快照 OI 终值未更新，ΔOI 全 0 不代表无变化。</div>'

    ivs = [num(e.get("atm_iv")) for e in exps if num(e.get("atm_iv")) is not None]
    pairs = [(num(e.get("put_delta_oi")), num(e.get("call_delta_oi"))) for e in exps]
    has_delta = any((p or 0) != 0 or (c or 0) != 0 for p, c in pairs)
    if exps and has_delta and all((p or 0) >= 0 and (c or 0) >= 0 for p, c in pairs):
        claim_clock = "四档 OI 净增"
    elif exps and not has_delta:
        claim_clock = "四档 ΔOI 为 0 或未提供（快照口径）"
    else:
        claim_clock = "四档到期结构"
    if exps and has_delta:
        hp = max(exps, key=lambda e: num(e.get("put_delta_oi"), 0) or 0)
        if (num(hp.get("put_delta_oi"), 0) or 0) > 0:
            claim_clock = f"四档到期时钟：{str(hp.get('expiration', ''))[5:]} Put ΔOI {signed_k(hp.get('put_delta_oi'))} 最大"

    compare_html = _compare_section(snap, trail) if len(trail) >= 2 else ""

    # ---- hero / verdict
    gamma = str(regime.get("gamma", "—"))
    if not cw_strike_raw:
        cw_hero = '上方焦点：<b>无有效 Call Wall</b>'
        cw_title = '上方无有效 Call Wall'
    elif cw_reasons:
        cw_hero = f'上方焦点 <b>{cw_disp_strike:.0f} 为彩票/噪音</b>（{esc(cw_bad_txt)}，不计入有效墙位）'
        cw_title = f'上方 <span style="color:var(--call)">{cw_disp_strike:.0f}</span> 为彩票/噪音（不计入有效墙位）'
    else:
        cw_hero = f'上方焦点 <b>{cw_disp_strike:.0f} {esc(cw_disp_name)}</b>（{esc(cw_disp_cls)}）'
        cw_title = f'上方 <span style="color:var(--call)">{cw_disp_strike:.0f}</span> 是 {esc(cw_disp_cls)} {esc(cw_disp_name)}'
        if cw_far:
            cw_hero += f'；远端 Call Wall {cw_strike_raw:.0f}（{esc(cw.get("classification", "—"))}，超出主图区间）'
    verdict = (
        f'现价 {spot:.2f} 在 Primary Flip <b>{flip:.2f}</b> {"上方" if flip_dist > 0 else "下方"}；'
        + cw_hero + f'；Gamma {esc(gamma)}，仅标注结构。'
    )
    # 04 条件路径文本
    cw_path_val = num(cw.get("strike"), num(loc.get("call_wall"), 0)) or 0
    if not cw_path_val:
        cw_path_head = "上方无有效 Call Wall"
        cw_path_desc = "上方无有效 Call Wall → 观察更高集中位。"
    elif cw_reasons:
        cw_path_head = f"上方 {cw_path_val:.0f} 为彩票/噪音（不计入有效墙位）"
        cw_path_desc = (f"上方 {cw_path_val:.0f} 被标为彩票/噪音（{esc(cw_bad_txt)}，不计入有效墙位）"
                        " → 观察更高集中位。")
    else:
        cw_path_head = f"上方 {cw_path_val:.0f} Call Wall（{cw_disp_cls}）"
        cw_path_desc = (f"上方结构位 → 观察 <b>{cw_path_val:.0f} Call Wall</b> / 更高集中位。"
                        f"距现价 {pct((cw_path_val / spot_ref - 1) * 100, 2)}"
                        f"{f'（{abs((cw_path_val / spot_ref - 1) * 100 / expmove_pct):.1f}×EM）' if expmove_pct else ''}。")
    if pw_strike_raw and pw_reasons:
        pw_path_val = "无有效 Put Wall"
        pw_path_desc = (f"下方 Put Wall 无有效（{pw_strike_raw:.0f} 被标为彩票/噪音：{esc(pw_bad_txt)}，"
                        "不计入有效墙位）→ 观察更低集中位。")
    else:
        pw_path_val = "未达标（N/A）" if not loc.get("put_wall") else f"{num(loc.get('put_wall')):.0f}"
        pw_path_desc = f"下方 Put Wall <b>{pw_path_val}</b> / 更低集中位。"
    chain_note = (
        "成交/权利金来自当日链快照（data/chain_history）；"
        "彩票/噪音判定阈值：加权权利金 &lt; $0.05 或 成交 &lt; 100 张（页面显示过滤，候选未验证），被标记者不计入有效墙位。"
        if chain_stats else
        "本标的当日无链快照可读：成交量/权利金显示 N/A，不做彩票/噪音判定。"
    )

    html_doc = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(ticker)} 视觉简报 · {esc(date_s)}</title>
<style>{CSS}</style>
</head>
<body>
<header class="topbar"><div class="inner">
  <div class="brand"><span class="tk">{esc(ticker)}</span><span class="pill">{esc(session_zh)}</span><span class="sub">{esc(date_s)} · {esc(time_s)} ET · 来源 {esc(snap.get("data_source", "CBOE"))}</span></div>
  <span class="data-note">数据质量 {esc(dq.get("market_data", "—"))} / {esc(dq.get("options_structure", "—"))} / {esc(dq.get("flow", "—"))} / {esc(dq.get("dealer_mechanism", "—"))}</span>
</div></header>
<main class="wrap">
  <section class="hero">
    <div class="hero-grid">
      <div>
        <div class="kicker">现价 · Spot</div>
        <div class="price">{spot:.2f}</div>
        <div class="under-price">日内 {num(ctx.get("day_low"), 0):.2f} – {num(ctx.get("day_high"), 0):.2f} · 前收 {esc(prev_close_txt)} · 较前收 {esc(prev_chg_txt)}</div>
      </div>
      <div class="chips">
        <div class="chip"><div class="cl">PRIMARY FLIP</div><div class="cv neu">{flip:.2f}</div><div class="cs">现价{"上方" if flip_dist > 0 else "下方"} {abs(flip_dist):.2f}% · {esc(fl_em_txt)} · 决策位</div></div>
        <div class="chip"><div class="cl">GAMMA</div><div class="cv">{esc(gamma)}</div><div class="cs">模型分类 · 仅标注</div></div>
        <div class="chip"><div class="cl">GEX（存量）</div><div class="cv">{gex_m:+.0f}M</div><div class="cs">净 Gamma 暴露</div></div>
      </div>
    </div>
    <div class="verdict"><div class="bar"></div><p><span class="tag">一句话</span>{verdict}</p></div>
  </section>

  {compare_html}

  {_env_section(snap, context_history)}

  <section class="card">
    <div class="sec-head"><div><div class="eyebrow">02 · 价格结构</div>
    <h2>{cw_title}，下方 <span style="color:var(--amber)">{flip:.2f}</span> 是决策位</h2></div></div>
    <p class="sec-sub">按价格等比例绘制；左侧柱为全档聚合 OI 存量（根）；距离同时给出 ExpMove 倍数（1×EM = {expmove_pct:.2f}%）。阴影为最近到期档预期波动区间。每个集中位附：全档成交 + OI加权权利金 + 近端到期权利金。</p>
    <div class="chart-scroll">{structure_svg(snap, chain_stats)}</div>
    <div class="swipe">← 左右滑动查看完整结构图 →</div>
    <div class="legend">
      <span><i style="border-color:#ffffff"></i>现价</span>
      <span><i style="border-color:var(--call)"></i>Call 墙 / 集中位（聚合）</span>
      <span><i style="border-color:var(--put);border-top-style:dashed"></i>Put 墙（远端参考）</span>
      <span><i style="border-color:var(--amber)"></i>Primary Flip</span>
      <span><span class="sw" style="background:rgba(91,157,255,.25)"></span>ExpMove 区间</span>
    </div>
    {_quality_tiles(snap)}
    <div class="note"><b>口径：</b>Put Wall 当前为“未达标”（location.put_wall = null）；图中 Put 远端参考来自 walls_v1，不构成当前 Put Wall。MaxPain {num(ctx.get("max_pain"), 0):.0f}（仅结算参考）。集中行 = 全部到期档聚合，未按到期细分。{f"远端 Call Wall {cw_strike_raw:.0f}（{cw.get('classification','—')}）距现价超过 15%，不进入主图区间。" if cw_far else ""}</div>
    <div class="note"><b>彩票/噪音过滤：</b>{chain_note}</div>
  </section>

  {_vol_panel(snap)}

  <section class="card">
    <div class="sec-head"><div><div class="eyebrow">04 · 条件路径</div>
    <h2>只记两条确认线：{f"站上 {cw_path_val:.2f}" if cw_path_val else "上方无有效 Call Wall"} 或跌破 {flip:.2f}{"（上方为彩票/噪音，不计入有效墙位）" if cw_reasons else ""}</h2></div></div>
    <div class="paths">
      <div class="path"><div class="dir">IF 站上</div><div class="val up">{f"{cw_path_val:.2f}" if cw_path_val else "—"}</div>
        <div class="desc">{cw_path_desc}</div></div>
      <div class="path"><div class="dir">IF 跌破</div><div class="val down">{flip:.2f}</div>
        <div class="desc">Primary Flip（决策位）→ {pw_path_desc} 距现价 {pct(flip_dist, 2)}{f"（{abs(fl_em):.1f}×EM）" if fl_em is not None else ""}。</div></div>
    </div>
    <div class="note"><b>判定口径：</b>以收盘 / 稳定站上为准；盘中瞬时触线只算警报，不算确认。观察线不是预测线。</div>
  </section>

  <section class="card">
    <div class="sec-head"><div><div class="eyebrow">05 · 到期时钟</div>
    <h2>{esc(claim_clock)}</h2></div></div>
    <p class="sec-sub">ΔOI = 跨快照 OI 净变化（千张）；增/减无法拆分开仓与平仓构成，不做方向推导。</p>
    {"".join(exp_rows) if exp_rows else '<div class="muted small">无到期档数据</div>'}
    {exps_note}
    <div class="term-head"><span class="t">ATM IV 期限结构</span><span class="t">按到期档列示</span></div>
    <div class="chart-scroll">{iv_term_svg(exps)}</div>
  </section>

  <section class="card">
    <div class="sec-head"><div><div class="eyebrow">06 · 分档结构</div>
    <h2>四档 OI / 墙位 / ΔOI 变动（已滤低价低量）</h2></div></div>
    <p class="sec-sub">每张卡片：C/P OI 存量对比 → 关键价位（每档墙位附该合约成交量与权利金，权利金&lt;$0.05 或成交&lt;100 张标为“彩票/噪音”，不计入有效墙位）→ ΔOI 最大变动。</p>
    {_forward_cards(snap, chain_stats)}
  </section>

  {_zero_dte_section(snap)}

  {_status_section(snap, radar, lineage)}

  {_risk_section(snap, radar)}

  <footer>
    <p class="strong">数据来源 {esc(snap.get("data_source", "CBOE"))} · 快照时点 {esc(created.replace("T", " ")[:16])} · data_as_of {esc(snap.get("data_as_of", "—"))} · data_doc_ts {esc(str(snap.get("data_doc_ts", "—"))[:16])}</p>
    <p>本页只重排与图形化同一份快照字段；Setup 机械检查与简报共用同一分析函数。未新增方向性结论。</p>
    <p>失效规则：到期后该档集中位消失，结构位需按新到期档重看；ΔOI 为跨快照净变化；集中行 = 全部到期档聚合（未按到期细分）。本报告为盘前/盘后风险提醒，不构成交易建议。</p>
  </footer>
</main>
</body>
</html>
"""
    return html_doc
