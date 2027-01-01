# -*- coding: utf-8 -*-
"""可视化报告渲染器（单标的自包含 HTML）。

输入：快照 dict（与简报同源）、可选历史快照序列（时间对比）、机会雷达状态。
纪律：只呈现快照字段与共享分析结果；方向性语句一律标“观察/候选/未验证”。
"""
from __future__ import annotations

import html
import json
import math
from datetime import date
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
            "key": "gex", "label": "GEX（$/1点）", "short": "GEX", "kind": "m",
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


# ---------------------------------------------------------------- state card / GEX map

def _validated_setup(radar: Optional[Dict[str, Any]]) -> bool:
    if not radar or radar.get("error"):
        return False
    for item in radar.get("triggered") or []:
        card = item.get("card") or {}
        ci = card.get("ci") or [None, None]
        base = num(card.get("matched_base_rate"))
        try:
            if base is not None and ci and ci[0] is not None and float(ci[0]) > float(base):
                return True
        except (TypeError, ValueError):
            continue
    return False


def _asof_date(snap: Dict[str, Any]) -> Optional[date]:
    s = str(snap.get("created_at") or "")[:10]
    try:
        return date.fromisoformat(s)
    except ValueError:
        return None


def _bs_gamma(S: float, K: float, T: float, sigma: float, r: float = 0.05) -> Optional[float]:
    if S <= 0 or K <= 0 or T <= 0 or sigma <= 0:
        return None
    try:
        d1 = (math.log(S / K) + (r + sigma * sigma / 2.0) * T) / (sigma * math.sqrt(T))
        return math.exp(-0.5 * d1 * d1) / (S * sigma * math.sqrt(2.0 * math.pi * T))
    except (ValueError, ZeroDivisionError):
        return None


def _chain_gex_rows(chain_stats: Optional[Dict[str, Any]], snap: Dict[str, Any]) -> List[Dict[str, Any]]:
    if not chain_stats:
        return []
    contracts = chain_stats.get("contracts") or {}
    raw_gex = chain_stats.get("gex_contracts")
    items = raw_gex if raw_gex else list(contracts.values())
    spot = num(snap.get("spot"))
    if not spot or spot <= 0:
        return []
    asof = _asof_date(snap)
    rows: List[Dict[str, Any]] = []
    for c in items:
        try:
            strike = float(c.get("strike") or 0)
            oi = float(c.get("oi") or 0)
            iv = float(c.get("iv") or 0)
        except (TypeError, ValueError):
            continue
        right = str(c.get("right") or "").lower()
        exp = str(c.get("exp") or "")[:10]
        if right not in ("call", "put") or strike <= 0 or oi <= 0 or iv <= 0 or not exp:
            continue
        dte = c.get("dte")
        if dte is not None:
            try:
                dte = int(float(dte))
            except (TypeError, ValueError):
                dte = None
        if dte is None and asof is not None:
            try:
                dte = (date.fromisoformat(exp) - asof).days
            except ValueError:
                dte = None
        if dte is None:
            continue
        rows.append({
            "exp": exp, "right": right, "strike": strike, "oi": oi, "iv": iv,
            "dte": dte, "t": max(1, dte) / 365.0,
        })
    return rows


def _gex_at_spot(rows: List[Dict[str, Any]], spot: float) -> float:
    total = 0.0
    for r in rows:
        g = _bs_gamma(spot, r["strike"], r["t"], r["iv"])
        if g is None:
            continue
        sign = 1.0 if r["right"] == "call" else -1.0
        total += sign * g * r["oi"] * 100.0 * spot
    return total


def _gex_breakdown(chain_stats: Optional[Dict[str, Any]], snap: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    rows = _chain_gex_rows(chain_stats, snap)
    spot = num(snap.get("spot"))
    if not rows or not spot:
        return None
    for r in rows:
        g = _bs_gamma(spot, r["strike"], r["t"], r["iv"])
        if g is None:
            r["gex"] = 0.0
            continue
        sign = 1.0 if r["right"] == "call" else -1.0
        r["gex"] = sign * g * r["oi"] * 100.0 * spot
    total = sum(r["gex"] for r in rows)
    by_exp: Dict[str, Dict[str, Any]] = {}
    for r in rows:
        e = by_exp.setdefault(r["exp"], {"exp": r["exp"], "dte": r["dte"], "gex": 0.0, "strikes": {}})
        e["gex"] += r["gex"]
        e["dte"] = min(e["dte"], r["dte"])
        key = (r["strike"], r["right"])
        e["strikes"][key] = e["strikes"].get(key, 0.0) + r["gex"]
    gross_exp = sum(abs(e["gex"]) for e in by_exp.values()) or 1.0
    for e in by_exp.values():
        e["share_net"] = (e["gex"] / total * 100.0) if total else 0.0
        e["share_gross"] = abs(e["gex"]) / gross_exp * 100.0
        top = sorted(e["strikes"].items(), key=lambda kv: abs(kv[1]), reverse=True)[:3]
        e["top"] = [(k[0], k[1], v) for (k, v) in top]
    exps = sorted(by_exp.values(), key=lambda x: x["exp"])
    zero_exp = str((snap.get("zero_dte") or {}).get("expiration") or "")[:10]
    zero = by_exp.get(zero_exp)
    lead = max(exps, key=lambda x: abs(x["gex"])) if exps else None
    return {"rows": rows, "total": total, "gross": gross_exp, "by_exp": exps, "zero": zero, "lead": lead}


def _gex_spot_attr(rows: List[Dict[str, Any]], snap: Dict[str, Any],
                   prev_snap: Optional[Dict[str, Any]]) -> Optional[Dict[str, Any]]:
    if not rows or not prev_snap:
        return None
    cur_spot = num(snap.get("spot"))
    prev_spot = num(prev_snap.get("spot"))
    cur_gex = num(((snap.get("p3") or {}).get("gex") or {}).get("net_gex"))
    prev_gex = num(((prev_snap.get("p3") or {}).get("gex") or {}).get("net_gex"))
    if any(v is None for v in (cur_spot, prev_spot, cur_gex, prev_gex)):
        return None
    cur_at_prev = _gex_at_spot(rows, float(prev_spot))
    return {
        "prev_spot": float(prev_spot), "cur_spot": float(cur_spot),
        "prev_gex": float(prev_gex), "cur_gex": float(cur_gex),
        "cur_at_prev": cur_at_prev,
        "spot_effect": float(cur_gex) - cur_at_prev,
        "actual": float(cur_gex) - float(prev_gex),
        "oi_effect": cur_at_prev - float(prev_gex),
        "prev_created": str(prev_snap.get("created_at") or "")[:16],
    }


def _structure_levels(snap: Dict[str, Any]) -> List[Dict[str, Any]]:
    spot = num(snap.get("spot"))
    if not spot:
        return []
    loc = snap.get("location") or {}
    exps = ((snap.get("forward") or {}).get("expirations") or [])
    levels: List[Dict[str, Any]] = []

    def add(price: Any, label: str, kind: str, layer: str, exp: Optional[str] = None,
            cls: Optional[str] = None, oi: Any = None, extra: str = "") -> None:
        try:
            p = float(price)
        except (TypeError, ValueError):
            return
        if p <= 0:
            return
        levels.append({"price": p, "label": label, "kind": kind, "layer": layer,
                       "exp": exp, "cls": cls, "oi": oi, "extra": extra})

    flip = num(loc.get("flip_primary"))
    if flip:
        add(flip, "Primary Flip", "flip", "决策位")
    walls = loc.get("walls_v1") or {}
    cw = walls.get("call") or {}
    pw = walls.get("put") or {}
    if cw.get("strike"):
        add(cw.get("strike"), "全档 Call Wall（聚合）", "call_wall", "全档聚合", "全部到期", cw.get("classification"), cw.get("oi"))
    if pw.get("strike"):
        add(pw.get("strike"), "全档 Put Wall（聚合）", "put_wall", "全档聚合", "全部到期", pw.get("classification"), pw.get("oi"))
    for i, e in enumerate(exps[:4]):
        exp = str(e.get("expiration") or "")[:10]
        layer = "最近到期" if i == 0 else "单到期"
        c = e.get("call_wall") or {}
        p = e.get("put_wall") or {}
        if c.get("strike"):
            fb = c.get("fallback_from_remote") or {}
            extra = f"远端回退 {num(fb.get('strike'), 0):.0f}" if fb else ""
            add(c.get("strike"), f"{exp[5:]} Call Wall", "call_wall", layer, exp, c.get("class"), c.get("oi"), extra)
        if p.get("strike"):
            fb = p.get("fallback_from_remote") or {}
            extra = f"远端回退 {num(fb.get('strike'), 0):.0f}" if fb else ""
            add(p.get("strike"), f"{exp[5:]} Put Wall", "put_wall", layer, exp, p.get("class"), p.get("oi"), extra)
    z = snap.get("zero_dte") or {}
    zk = num(z.get("atm_strike"))
    if zk:
        add(zk, "0DTE ATM 行权价", "atm", "0DTE 钉住参考", str(z.get("expiration") or "")[:10])
    out: List[Dict[str, Any]] = []
    seen = set()
    for l in levels:
        key = (round(l["price"], 4), l["kind"], l["label"])
        if key in seen:
            continue
        seen.add(key)
        out.append(l)
    out.sort(key=lambda x: x["price"])
    return out


def _nearest_struct(snap: Dict[str, Any]) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]], List[Dict[str, Any]]]:
    spot = num(snap.get("spot"))
    levels = _structure_levels(snap)
    if not spot:
        return [], [], []
    above = sorted([l for l in levels if l["kind"] != "atm" and l["price"] > spot], key=lambda x: x["price"])
    below = sorted([l for l in levels if l["kind"] != "atm" and l["price"] < spot], key=lambda x: x["price"], reverse=True)
    atm = [l for l in levels if l["kind"] == "atm"]
    return above, below, atm


def _short_level(l: Dict[str, Any], spot: float) -> str:
    price = l["price"]
    dist = (price / spot - 1.0) * 100.0 if spot else 0.0
    if l["kind"] == "flip":
        name = "Flip"
    elif l["kind"] == "call_wall":
        name = "Call 墙"
    elif l["kind"] == "put_wall":
        name = "Put 墙"
    else:
        name = "0DTE ATM"
    exp = str(l.get("exp") or "")
    if exp and exp != "全部到期" and l["kind"] not in ("flip", "atm"):
        name = f"{exp[5:]} {name}"
    bits = [f"{dist:+.2f}%"]
    if l.get("cls"):
        bits.append(str(l["cls"]))
    return f"{price:.2f} {name}（{'，'.join(bits)}）"


def _vol_metrics(snap: Dict[str, Any]) -> Dict[str, Any]:
    """期限/定价口径统一入口。

    晚报快照没有 zero_dte（当日 0DTE 已到期）：此时“首档”是下一档到期（e0），
    label0 必须叫“下一档”，不能再冒充 0DTE；ratio0 也改用 RV5 折算到同一 dte 的
    同期限实际波动（rv5ref），不能拿多日 1σ 去除以单日 RV5 日均。
    """
    z = snap.get("zero_dte") or {}
    exps = ((snap.get("forward") or {}).get("expirations") or [])
    e0 = exps[0] if exps else {}
    last = exps[-1] if exps else {}
    ir = (snap.get("p3") or {}).get("iv_rv") or {}
    ctx = snap.get("context") or {}
    e0_exp = str(e0.get("expiration") or "")[5:10] or "下一档"
    last_exp = str(last.get("expiration") or "")[5:10] or "末档"
    has_0dte = bool(z) and (num(z.get("atm_iv")) is not None or num(z.get("expected_move_pct")) is not None)
    iv1 = num(e0.get("atm_iv"))
    em1 = num(e0.get("expmove_pct"))
    dte1 = num(e0.get("dte"))
    ivl = num(last.get("atm_iv"))
    rv5 = num(ir.get("rv_5d"))
    rv20 = num(ir.get("rv_20d"))
    if has_0dte:
        iv0 = num(z.get("atm_iv"))
        em0 = num(z.get("expected_move_pct"))
        label0 = "0DTE"
        sigma0 = (em0 / 0.8) if em0 else ((iv0 * 100.0 * math.sqrt(1.0 / 365.0)) if iv0 else None)
    else:
        iv0 = iv1
        em0 = em1
        label0 = f"下一档 {e0_exp}"
        sigma0 = (em0 / 0.8) if em0 else ((iv0 * 100.0 * math.sqrt(dte1 / 365.0)) if (iv0 and dte1) else None)
    rv5d = (rv5 * 100.0 / math.sqrt(252.0)) if rv5 else None
    rv5same = (rv5 * 100.0 * math.sqrt(dte1 / 365.0)) if (rv5 and dte1) else None
    rv5ref = rv5d if has_0dte else rv5same
    sigma1 = (em1 / 0.8) if em1 else ((iv1 * 100.0 * math.sqrt(dte1 / 365.0)) if (iv1 and dte1) else None)
    rv20same = (rv20 * 100.0 * math.sqrt(dte1 / 365.0)) if (rv20 and dte1) else None
    ratio0 = (sigma0 / rv5ref) if (sigma0 and rv5ref) else None
    ratio1 = (sigma1 / rv20same) if (sigma1 and rv20same) else None
    shape = "unknown"
    if iv0 and iv1 and ivl:
        if iv0 > iv1 * 1.10 and ivl > iv1 * 1.05:
            shape = "front_event_then_rise"
        elif iv0 > iv1 * 1.10:
            shape = "front_high_falling"
        elif iv0 < iv1 * 0.95 and ivl >= iv1:
            shape = "contango"
        else:
            shape = "mixed"
    return {
        "iv0": iv0, "em0": em0, "sigma0": sigma0, "iv1": iv1, "em1": em1, "dte1": dte1,
        "ivl": ivl, "sigma1": sigma1, "rv5": rv5, "rv20": rv20, "rv5d": rv5d,
        "rv5same": rv5same, "rv5ref": rv5ref, "has_0dte": has_0dte, "label0": label0,
        "rv20same": rv20same, "ratio0": ratio0, "ratio1": ratio1, "shape": shape,
        "e0_exp": e0_exp, "last_exp": last_exp,
        "vix": num(ctx.get("vix")),
        "r5ratio": num(ir.get("ratio_5d")), "r20ratio": num(ir.get("ratio_20d")),
    }


def _state_direction(snap: Dict[str, Any], radar: Optional[Dict[str, Any]]) -> Dict[str, Any]:
    reg = snap.get("regime") or {}
    loc = snap.get("location") or {}
    trend = str(reg.get("trend") or "").upper()
    spot = num(snap.get("spot"))
    flip = num(loc.get("flip_primary"))
    mom = num((snap.get("momentum") or {}).get("price_momentum"))
    pb = (snap.get("confirmation") or {}).get("price_break")
    gamma = str(reg.get("gamma") or "—")
    age = num(reg.get("age"))
    trans = str(reg.get("transition") or "").upper()
    validated = _validated_setup(radar)
    age_txt = f"{age:.0f}" if age is not None else "—"
    mom_txt = f"{mom * 100.0:+.2f}%" if mom is not None else "—"
    pb_txt = "是" if pb is True else ("否" if pb is False else "—")
    if trend in ("UP", "DOWN"):
        base = "bull" if trend == "UP" else "bear"
        strength = "弱"
        if validated:
            same = mom is not None and ((trend == "UP" and mom > 0) or (trend == "DOWN" and mom < 0))
            if pb and same and (age is None or age >= 2) and trans != "SWITCH":
                strength = "中"
            if pb and same and (age or 0) >= 3 and trans != "SWITCH":
                strength = "强"
        lean = f"中性偏 {base}" if strength == "弱" else f"偏 {base}"
        detail = (
            f"趋势 {trend}｜位置 {esc(loc.get('price_location') or '—')}｜价格动量 {mom_txt}｜价格破位 {pb_txt}｜"
            f"Gamma {esc(gamma)}（只作放大，不作方向）｜{'已验证 setup' if validated else '无已验证 setup → 强度封顶弱'}。"
            "方向倾向只来自 trend + price，Flip/GEX 不进入方向。"
        )
        if spot and flip:
            if trend == "DOWN":
                if spot < flip:
                    inval = f"收盘站回 {flip:.2f} 上方 → 偏 bear 减弱；trend 转 RANGE/UP → 失效"
                else:
                    inval = f"trend 转 RANGE/UP → 偏 bear 失效；收盘跌破 {flip:.2f} → 偏 bear 加强"
            else:
                if spot > flip:
                    inval = f"收盘跌回 {flip:.2f} 下方 → 偏 bull 减弱；trend 转 RANGE/DOWN → 失效"
                else:
                    inval = f"trend 转 RANGE/DOWN → 偏 bull 失效；收盘站上 {flip:.2f} → 偏 bull 加强"
        else:
            inval = "trend 状态切换 → 失效"
        return {"lean": lean, "strength": strength, "horizon": f"当日–次日（趋势状态 {age_txt} 天）",
                "detail": detail, "invalidation": inval, "evidence": "C", "grade": "c"}
    detail = (
        f"趋势 {trend or '—'}｜位置 {esc(loc.get('price_location') or '—')}｜价格动量 {mom_txt}｜价格破位 {pb_txt}｜"
        f"Gamma {esc(gamma)}（只作放大，不作方向）｜无方向性趋势。"
    )
    return {"lean": "中性", "strength": "—", "horizon": "当日–次日",
            "detail": detail, "invalidation": "trend 转 UP/DOWN → 重新评估", "evidence": "—", "grade": "c"}


def _state_vol(snap: Dict[str, Any]) -> Dict[str, Any]:
    m = _vol_metrics(snap)
    iv0, iv1, ivl = m["iv0"], m["iv1"], m["ivl"]
    if m["shape"] == "unknown":
        return {"headline": "N/A（期限结构数据不足）", "strength": "—", "horizon": "分期限",
                "detail": "0DTE/下一档 ATM IV 或末档 IV 缺失，无法判断期限路径。",
                "invalidation": "补齐 0DTE 与 forward expirations 的 ATM IV 后重算。", "evidence": "—", "grade": "c"}
    if m["shape"] == "front_event_then_rise":
        head = "今日高 → 下一档低 → 之后升"
    elif m["shape"] == "front_high_falling":
        head = "今日高 → 之后回落"
    elif m["shape"] == "contango":
        head = "逐档上升（contango）"
    else:
        head = "混合/平坦"
    parts = []
    if m["has_0dte"]:
        if iv0 is not None and iv1 is not None and ivl is not None:
            parts.append(f"0DTE {iv0 * 100:.1f}% → {m['e0_exp']} {iv1 * 100:.1f}% → {m['last_exp']} {ivl * 100:.1f}%")
    else:
        seg = []
        if iv1 is not None:
            seg.append(f"{m['e0_exp']} {iv1 * 100:.1f}%")
        if ivl is not None:
            seg.append(f"{m['last_exp']} {ivl * 100:.1f}%")
        parts.append("晚报当日 0DTE 已到期，无 0DTE 数据；下一档起 " + " → ".join(seg))
    if m["em0"] and m["sigma0"] and m["rv5ref"]:
        if m["has_0dte"]:
            parts.append(f"0DTE 跨式 ±{m['em0']:.2f}%（1σ≈{m['sigma0']:.2f}%）vs RV5 日均 {m['rv5d']:.2f}% → {m['ratio0']:.1f}×")
        else:
            parts.append(f"下一档 {m['e0_exp']} 跨式 ±{m['em0']:.2f}%（1σ≈{m['sigma0']:.2f}%）vs RV5 同期限折算 {m['rv5ref']:.2f}% → {m['ratio0']:.1f}×")
    if m["em1"] and m["sigma1"] and m["rv20same"]:
        parts.append(f"{m['e0_exp']} 跨式 ±{m['em1']:.2f}%（1σ≈{m['sigma1']:.2f}%）vs RV20 同期 {m['rv20same']:.2f}% → {m['ratio1']:.1f}×")
    if m["r5ratio"]:
        parts.append(f"年化 IV/RV5 {m['r5ratio']:.2f}×、IV/RV20 {m['r20ratio']:.2f}×（年化口径，不是同期限溢价）" if m["r20ratio"] else f"年化 IV/RV5 {m['r5ratio']:.2f}× 是年化口径，不是同期限溢价")
    if m["vix"]:
        parts.append(f"VIX {m['vix']:.2f}（30天，市场级）")
    detail = "；".join(parts) + "。"
    inv = []
    if iv1 is not None:
        inv.append(f"下一档 {m['e0_exp']} ATM IV 升破 {iv1 * 100 + 2:.1f}%（+2pt）→ 下一档低定价被推翻")
    if m["has_0dte"] and iv0 is not None:
        inv.append(f"0DTE IV 回落至 {iv0 * 100 - 5:.1f}% 下方 → 今日事件溢价消退")
    return {"headline": head, "strength": "期限分化", "horizon": "当日 / 下一档 / 1–2 周",
            "detail": detail, "invalidation": "；".join(inv) or "期限结构数据不足。",
            "evidence": "B", "grade": "b"}


def _state_pricing(snap: Dict[str, Any]) -> Dict[str, Any]:
    m = _vol_metrics(snap)
    r0, r1 = m["ratio0"], m["ratio1"]
    if r0 is None:
        v0 = "N/A"
    elif r0 > 1.25:
        v0 = "偏贵（轻度）"
    elif r0 < 0.85:
        v0 = "偏便宜"
    else:
        v0 = "大致相当"
    if r1 is None:
        v1 = "N/A"
    elif r1 > 1.15:
        v1 = "偏贵"
    elif r1 < 0.85:
        v1 = "不贵/偏低"
    else:
        v1 = "中性"
    if m["has_0dte"]:
        head = f"0DTE {v0}；{m['e0_exp']} {v1}"
    else:
        head = f"近月 {m['e0_exp']} 对 5 日实际波动 {v0}；对 20 日 {v1}"
    parts = []
    if m["em0"] and m["sigma0"] and m["rv5ref"]:
        if m["has_0dte"]:
            parts.append(f"0DTE 跨式 ±{m['em0']:.2f}%（1σ≈{m['sigma0']:.2f}%）vs RV5 日均 {m['rv5d']:.2f}% → {r0:.1f}×")
        else:
            parts.append(f"下一档 {m['e0_exp']} 跨式 ±{m['em0']:.2f}%（1σ≈{m['sigma0']:.2f}%）vs RV5 同期限折算 {m['rv5ref']:.2f}% → {r0:.1f}×（晚报无 0DTE，首档为下一档）")
    if m["em1"] and m["sigma1"] and m["rv20same"]:
        parts.append(f"{m['e0_exp']} 跨式 ±{m['em1']:.2f}%（1σ≈{m['sigma1']:.2f}%）vs RV20 同期 {m['rv20same']:.2f}% → {r1:.1f}×")
    if m["r5ratio"] or m["r20ratio"]:
        parts.append(f"年化 IV/RV5 {m['r5ratio']:.2f}×、IV/RV20 {m['r20ratio']:.2f}× 不能直接当同期限溢价")
    detail = "；".join(parts) + "。RV20 是滚动窗口，可能含尖峰；“偏低”≠该买。"
    inv_p = "0DTE IV 回落或下一档 IV 上修 → 重算；RV20 窗口变化 → 重算" if m["has_0dte"] else "近月 IV 上修/回落或 RV 窗口变化 → 重算"
    return {"headline": head, "short": v0, "strength": "中", "horizon": "分期限",
            "detail": detail, "invalidation": inv_p,
            "evidence": "B", "grade": "b"}


def _state_structure(snap: Dict[str, Any]) -> Dict[str, Any]:
    spot = num(snap.get("spot"))
    above, below, atm = _nearest_struct(snap)
    if not spot:
        return {"headline": "N/A", "strength": "—", "horizon": "当日–本周",
                "detail": "现价缺失。", "invalidation": "—", "evidence": "—", "grade": "c"}
    first_above = above[0] if above else None
    first_below = below[0] if below else None
    up_txt = _short_level(first_above, spot) if first_above else "无有效位"
    dn_txt = _short_level(first_below, spot) if first_below else "无有效位"
    head = f"上行 {first_above['price']:.2f}；下行 {first_below['price']:.2f}" if (first_above and first_below) else f"上行 {up_txt}；下行 {dn_txt}"
    detail = (
        f"上方：{' → '.join(_short_level(l, spot) for l in above[:3]) or '无'}；"
        f"下方：{' → '.join(_short_level(l, spot) for l in below[:3]) or '无'}"
    )
    if atm:
        detail += f"；0DTE ATM {atm[0]['price']:.2f} 是盘中钉住参考，不是方向位"
    detail += "。"
    return {"headline": head, "strength": "中", "horizon": "当日–本周",
            "detail": detail, "invalidation": "收盘站稳/跌破才确认；墙位是模型观察位；负 Gamma 只说明放大，不是方向",
            "evidence": "B", "grade": "b"}


def _state_trade(snap: Dict[str, Any], radar: Optional[Dict[str, Any]],
                 direction: Dict[str, Any], pricing: Dict[str, Any]) -> Dict[str, Any]:
    validated = _validated_setup(radar)
    trigs = radar.get("triggered") or [] if radar else []
    trig_txt = "、".join(str(x.get("setup_id", "?")) for x in trigs) or "无"
    if validated:
        head = "有验证 setup：按规则"
        detail = f"方向 {direction['lean']}（{direction['strength']}）；0DTE 定价 {pricing['short']}；已验证 Setup：{trig_txt}。"
    elif direction["strength"] in ("弱", "—") or direction["lean"] == "中性":
        head = "不交易/观察优先"
        detail = (f"方向 {direction['lean']}（{direction['strength']}）；0DTE 定价 {pricing['short']}；"
                  f"Setup 触发：{trig_txt}，未达验证资格，不可作为信号；无已验证 setup → 不升级为交易信号。")
    else:
        head = "价差优先"
        detail = f"方向 {direction['lean']}（{direction['strength']}）；0DTE 定价 {pricing['short']}；方向性需等收盘确认。"
    return {"headline": head, "answer": "不交易/观察优先；若必须表达，defined-risk 价差优于裸方向性" if head == "不交易/观察优先" else head,
            "strength": "规则", "horizon": "今日",
            "detail": detail, "invalidation": "收盘确认 + IV/量能同向 + 样本外验证 → 才升级为候选；否则维持观察",
            "evidence": "规则", "grade": "ref"}


# 解读段阈值：候选参数（state_narrative_v1），未回测冻结；只在正文做“定性分档”，数字留给五问行。
_NARR_T = {
    "iv_chg_pp": 1.0,        # 近月 ATM IV 环比多少“波动点”算升温/降温
    "iv_chg_big_pp": 5.0,    # 大幅升温/降温
    "r5_high": 1.15,         # IV/RV5 高于此 → 短期偏贵
    "r5_very_high": 1.5,     # 明显偏贵
    "r5_low": 0.85,          # 低于此 → 短期偏低
    "r20_high": 1.15,        # IV/RV20 高于此 → 中期偏贵
    "r20_low": 0.85,         # 低于此 → 中期偏低
    "r20_very_low": 0.65,    # 明显偏低
    "skew_pp": 0.5,          # Skew 日变化（波动点）
    "skew_big_pp": 2.0,
    "term_steep": 1.15,      # 期限比（远月/近月）
    "term_inverted": 0.9,
    "term_chg": 0.05,        # 期限比日变化
    "rank_low": 25.0,        # IV Rank 分位
    "rank_high": 75.0,
}


def _near_contract(snap: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    """当前“首档”合约：有 0DTE 取 0DTE，否则取下一档 forward 到期。"""
    z = snap.get("zero_dte") or {}
    exps = ((snap.get("forward") or {}).get("expirations") or [])
    e0 = exps[0] if exps else {}
    if z and z.get("expiration"):
        return {"is_0dte": True, "exp": str(z.get("expiration"))[:10], "dte": 0}
    if e0.get("expiration"):
        return {"is_0dte": False, "exp": str(e0.get("expiration"))[:10], "dte": num(e0.get("dte"))}
    return None


def _state_narrative(snap: Dict[str, Any], radar: Optional[Dict[str, Any]] = None,
                     direction: Optional[Dict[str, Any]] = None,
                     history: Optional[List[Dict[str, Any]]] = None) -> Dict[str, str]:
    """状态卡解读段：把当日快照合成为解释性叙述（正文不出现数字，数字留给五问行）。

    纪律：
      - 只做定性判断 + 因果解释；每个判断都能回溯到快照字段，缺字段就省略该句；
      - 晚报没有 zero_dte：首档是下一档到期，不能冒充 0DTE，也不能把多日 1σ 去比单日 RV5；
      - 近月合约换了到期（换月）时，环比读数混着换月/事件溢价退潮，不作“定价升温/降温”的定论；
      - “期权偏贵”只当定价背景，不进“警惕”计数；“警惕”只由风险信号（IV 升温、Skew 上行、
        期限比回落、价格破位）共振决定；方向沿用状态卡的条件性倾向。
    返回 {"text", "tone"}，tone ∈ warn/watch/calm。
    """
    T = _NARR_T
    m = _vol_metrics(snap)
    mom = snap.get("momentum") or {}
    conf = snap.get("confirmation") or {}
    reg = snap.get("regime") or {}
    loc = snap.get("location") or {}
    p3 = snap.get("p3") or {}
    d = direction or _state_direction(snap, radar)
    parts: List[str] = []

    trend = str(reg.get("trend") or "").upper()
    age = num(reg.get("age"))
    trans = str(reg.get("transition") or "").upper()
    spot = num(snap.get("spot"))
    flip = num(loc.get("flip_primary"))
    gamma = str(reg.get("gamma") or "").upper()
    skew_pp = num(mom.get("skew_momentum"))
    term_ratio = num(mom.get("term_ratio"))
    term_chg = num(mom.get("term_structure_momentum"))
    price_mom = num(mom.get("price_momentum"))
    price_break = conf.get("price_break")
    iv_chg = num(mom.get("iv_momentum_1d"))
    rank = num(mom.get("iv_rank"))
    if rank is not None and rank <= 1.0:
        rank *= 100.0

    # ---- 换月判定：当前首档合约 vs 上一场首档合约 ----
    cur_near = _near_contract(snap)
    prev_near = None
    if history:
        prev_snap = history[-2] if (len(history) >= 2 and history[-1] is snap) else history[-1]
        if prev_snap is not snap:
            prev_near = _near_contract(prev_snap)
    roll = bool(cur_near and prev_near and cur_near["exp"] != prev_near["exp"])
    near_word = "0DTE" if (cur_near and cur_near["is_0dte"]) else "近月"

    # ---- 1) 波动率定价：在说什么温度？是不是换月造成的假象？ ----
    s1 = ""
    if iv_chg is not None and roll:
        if iv_chg <= -T["iv_chg_pp"]:
            s1 = f"波动率定价读数在回落，但{near_word}合约刚换了到期、当日事件溢价也在退潮，这更像换月造成的读数变化，不能直接当作定价转冷"
        elif iv_chg >= T["iv_chg_pp"]:
            s1 = f"波动率定价读数在升温，但{near_word}合约刚换了到期，升幅里混着换月因素，还不能当作真正的定价升温"
        else:
            s1 = f"{near_word}合约刚换了到期，ATM IV 读数变化不大，谈不上升温或降温"
    elif iv_chg is not None:
        if iv_chg >= T["iv_chg_big_pp"]:
            s1 = f"波动率定价正在明显升温，{near_word} ATM IV 环比大幅抬升"
        elif iv_chg >= T["iv_chg_pp"]:
            s1 = f"波动率定价正在升温，{near_word} ATM IV 环比抬升"
        elif iv_chg <= -T["iv_chg_big_pp"]:
            s1 = f"波动率定价正在明显降温，{near_word} ATM IV 环比大幅回落"
        elif iv_chg <= -T["iv_chg_pp"]:
            s1 = f"波动率定价正在降温，{near_word} ATM IV 环比回落"
        else:
            s1 = f"波动率定价基本走平，{near_word} ATM IV 环比变化不大"
    if rank is not None:
        rk = "处于自身历史的偏低分位" if rank <= T["rank_low"] else ("处于自身历史的高位" if rank >= T["rank_high"] else "处于自身历史的中位")
        s1 = f"{s1}，IV Rank {rk}" if s1 else f"IV Rank {rk}"
    if s1:
        parts.append(s1 + "。")

    # ---- 2) 隐含 vs 实际：贵不贵，是短期贵还是中期贵？ ----
    r5 = m["r5ratio"]
    r20 = m["r20ratio"]
    if r5 is not None and r20 is not None:
        c5 = "vh" if r5 >= T["r5_very_high"] else ("h" if r5 >= T["r5_high"] else ("l" if r5 < T["r5_low"] else "m"))
        c20 = "h" if r20 >= T["r20_high"] else ("l" if r20 <= T["r20_low"] else "m")
        a5 = "明显高于" if c5 == "vh" else "略高于"
        a5low_adj = "明显偏低" if (c5 == "l" and r5 <= T["r20_very_low"]) else "偏低"
        a5low_v = "明显低于" if a5low_adj == "明显偏低" else "低于"
        a20low_adj = "明显偏低" if r20 <= T["r20_very_low"] else "偏低"
        a20low_v = "明显低于" if a20low_adj == "明显偏低" else "低于"
        lead = "把隐含波动和实际波动放在一起看："
        if c5 in ("vh", "h") and c20 == "l":
            s2 = f"{lead}近月期权定价{a5}最近五个交易日的实际波动，却{a20low_v}过去二十日的实际波动——近期行情平静压低了短期实际波动，而二十日窗口里还含着更早的高波动，贵的只是短期，中期定价并不高"
        elif c5 in ("vh", "h") and c20 == "h":
            s2 = f"{lead}无论对最近五个交易日还是过去二十日的实际波动，期权定价都明显偏高" + ("，期权整体不便宜" if c5 == "vh" else "，期权整体略偏贵")
        elif c5 in ("vh", "h") and c20 == "m":
            s2 = f"{lead}近月期权{a5}最近五个交易日的实际波动，与过去二十日的实际波动大致相称——短期偏贵，中期不算高"
        elif c5 == "m" and c20 == "l":
            s2 = f"{lead}近月期权与最近五个交易日的实际波动大致相称，相对过去二十日反而{a20low_adj}——二十日窗口含更早的高波动，中期定价并不高"
        elif c5 == "m" and c20 == "h":
            s2 = f"{lead}近月期权与最近五个交易日的实际波动大致相称，但相对过去二十日的实际波动偏高——中期定价反而比短期更贵"
        elif c5 == "m" and c20 == "m":
            s2 = f"{lead}近月期权与最近五个交易日、过去二十日的实际波动都大致相称，定价不贵也不便宜"
        elif c5 == "l" and c20 == "l":
            s2 = f"{lead}期权定价相对最近五日和过去二十日的实际波动都{a5low_adj}，整体偏便宜（偏低不等于该买）"
        elif c5 == "l" and c20 == "h":
            s2 = f"{lead}短期定价不算贵，但相对过去二十日的实际波动偏高——中期定价比短期更贵"
        else:  # l + m
            s2 = f"{lead}近月期权相对最近五个交易日的实际波动{a5low_adj}，与过去二十日大致相称——短期不算贵"
        parts.append(s2 + "。")
    else:
        parts.append("实际波动数据不足，暂不做隐含与实际的贵贱对比。")

    ev = p3.get("event_flag") or {}
    ev_flags = [f for f in (ev.get("flags") or []) if str(f).upper() != "CLEAN"]
    if ev_flags:
        parts.append("需要提醒的是，未来数日窗口内有宏观或财报事件，隐含与实际波动本就不可直接比较，上面的对比只作描述。")

    # ---- 3) 结构：Skew / 期限比 / 价格 / 趋势 / 位置 / Gamma ----
    bits: List[str] = []
    if skew_pp is not None:
        if skew_pp >= T["skew_big_pp"]:
            bits.append("Skew 明显上升，下行保护的需求在抬头")
        elif skew_pp >= T["skew_pp"]:
            bits.append("Skew 小幅上升，Put 保护开始变贵")
        elif skew_pp > -T["skew_pp"]:
            bits.append("Skew 基本持平，保护溢价没有抬头")
        elif skew_pp > -T["skew_big_pp"]:
            bits.append("Skew 小幅回落，保护溢价略降")
        else:
            bits.append("Skew 明显回落，保护溢价快速消退")
    if term_ratio is not None:
        lv = "期限结构倒挂，近月贵于远月" if term_ratio < T["term_inverted"] else ("期限结构偏陡，远月定价高于近月" if term_ratio > T["term_steep"] else "期限结构平缓")
        if roll:
            bits.append(f"{lv}（近月刚换月，较前值的变化先不作解读）")
        elif term_chg is not None:
            ch = "较前值继续走陡" if term_chg >= T["term_chg"] else ("较前值回落" if term_chg <= -T["term_chg"] else "较前值基本持平")
            bits.append(f"{lv}，{ch}")
        else:
            bits.append(lv)
    price_bit = ""
    if price_mom is not None:
        price_bit = "价格今日收涨" if price_mom >= 0 else "价格今日收跌"
    if spot and flip:
        side = "压在 Primary Flip 下方" if spot < flip else "站在 Primary Flip 上方"
        price_bit = f"{price_bit}、{side}" if price_bit else f"现价{side}"
    if price_break is True:
        price_bit += ("，并" + ("跌破" if (price_mom is not None and price_mom < 0) else "升破") + "关键位完成破位确认") if price_bit else "价格完成破位确认"
    elif price_break is False:
        price_bit += "，但尚未触发破位确认" if price_bit else "价格尚未触发破位确认"
    if price_bit:
        bits.append(price_bit)
    if trend == "DOWN":
        bits.append("趋势刚转为下行" if (trans == "SWITCH" or (age is not None and age <= 1)) else "趋势延续下行")
    elif trend == "UP":
        bits.append("趋势刚转为上行" if (trans == "SWITCH" or (age is not None and age <= 1)) else "趋势延续上行")
    elif trend == "RANGE":
        bits.append("趋势仍在震荡，没有方向性优势")
    if gamma == "NEGATIVE":
        bits.append("负 Gamma 只会放大双向波动，不构成方向依据")
    if bits:
        parts.append("结构上，" + "；".join(bits) + "。")

    # ---- 4) 综合：条件性方向 + 波动环境定性（风险信号计数，偏贵不算风险） ----
    validated = _validated_setup(radar)
    risks: List[str] = []
    if iv_chg is not None and iv_chg >= T["iv_chg_pp"] and not roll:
        risks.append("近月 IV 升温")
    if skew_pp is not None and skew_pp >= T["skew_pp"]:
        risks.append("Skew 上行")
    if term_chg is not None and term_chg <= -T["term_chg"] and not roll:
        risks.append("期限比回落")
    if price_break is True:
        risks.append("价格破位")
    n_risk = len(risks)
    if n_risk >= 2:
        env = f"波动率端「{'、'.join(risks)}」已形成共振，构成一个值得警惕的波动率环境"
        tone = "warn"
    elif n_risk == 1:
        env = f"波动率端目前只有「{risks[0]}」这一项信号，属于需要留意的波动率环境，尚未形成共振"
        tone = "watch"
    else:
        env = "波动率端没有升温、保护溢价抬头或破位确认相互共振，属于相对平稳的波动率环境"
        tone = "calm"
    lean = str(d.get("lean") or "中性")
    strength = str(d.get("strength") or "—")
    head = f"综合来看，方向倾向{lean}" + (f"（{strength}）" if strength not in ("", "—") else "")
    if trend in ("UP", "DOWN"):
        word = "下行" if trend == "DOWN" else "上行"
        rs: List[str] = []
        if price_mom is not None:
            same = (price_mom < 0 and trend == "DOWN") or (price_mom > 0 and trend == "UP")
            rs.append("趋势与价格同向" if same else "趋势与价格尚未同向")
        else:
            rs.append(f"仅有趋势{word}")
        if price_break is True:
            rs.append("且已完成破位确认")
        elif price_break is False:
            rs.append("但还缺破位确认")
        if validated:
            rs.append("有已验证 Setup 支撑")
        else:
            rs.append("也无已验证 Setup，强度封顶为弱")
        head += "：" + "，".join(rs)
    else:
        head += "：趋势仍在震荡，没有方向性优势"
    parts.append(f"{head}。{env}。")
    return {"text": "".join(parts), "tone": tone}


def _state_card(snap: Dict[str, Any], radar: Optional[Dict[str, Any]] = None,
                history: Optional[List[Dict[str, Any]]] = None,
                chain_stats: Optional[Dict[str, Any]] = None) -> str:
    d = _state_direction(snap, radar)
    v = _state_vol(snap)
    p = _state_pricing(snap)
    s = _state_structure(snap)
    t = _state_trade(snap, radar, d, p)
    narr = _state_narrative(snap, radar=radar, direction=d, history=history)
    headline = f"{d['lean']}（{d['strength']}）｜{v['headline']}｜{p['headline']}｜{t['headline']}"
    rows = [
        ("方向", "DIRECTION", d["lean"], f"{d['strength']} · {d['horizon']}", d["detail"], d["invalidation"], d["grade"], f"证据 {d['evidence']}"),
        ("波动", "VOLATILITY", v["headline"], f"{v['strength']} · {v['horizon']}", v["detail"], v["invalidation"], v["grade"], f"证据 {v['evidence']}"),
        ("定价", "PRICING", p["headline"], f"{p['strength']} · {p['horizon']}", p["detail"], p["invalidation"], p["grade"], f"证据 {p['evidence']}"),
        ("结构", "STRUCTURE", s["headline"], f"{s['strength']} · {s['horizon']}", s["detail"], s["invalidation"], s["grade"], f"证据 {s['evidence']}"),
        ("交易", "TRADE", t["answer"], f"{t['strength']} · {t['horizon']}", t["detail"], t["invalidation"], t["grade"], t["evidence"]),
    ]
    row_html = "".join(
        f'<div class="state-row">'
        f'<div class="state-q">{esc(q)}<span>{esc(en)}</span></div>'
        f'<div class="state-main"><div class="state-a">{esc(a)}<em>{esc(meta)}</em></div>'
        f'<div class="state-d">{esc(detail)}</div>'
        f'<div class="state-x">失效/改变：{esc(inv)}</div></div>'
        f'<span class="evi {cls}">{esc(label)}</span></div>'
        for q, en, a, meta, detail, inv, cls, label in rows
    )
    return (
        f'<section class="card statecard">'
        f'<div class="sec-head"><div><div class="eyebrow">00 · 状态卡 · 先看这个</div>'
        f'<h2>一句话：{esc(headline)}</h2></div>'
        f'<span class="badge amber">规则化 · 条件性</span></div>'
        f'<p class="sec-sub">五问：方向 / 波动 / 定价 / 结构 / 交易。解读段由当日快照字段按规则合成；每行带期限、证据等级与失效条件；不是 Bull/Bear 预测，不构成交易建议。</p>'
        f'<div class="state-story {esc(narr["tone"])}"><div class="story-tag">解读 · 规则合成（当日快照字段）</div>'
        f'<p>{esc(narr["text"])}</p></div>'
        f'<div class="state-rows">{row_html}</div>'
        f'<div class="note"><b>证据等级：</b>A=直接观察（价格/成交/报价）；B=模型或推算（GEX/IV/RV/Flip）；C=推断（方向倾向/资金方向）。'
        f'<b>方向强度：</b>无已验证 Setup 时封顶“弱”。<b>已回测否决的结论不使用：</b>“负 Gamma=看跌”“Flip 穿越=方向”。</div>'
        f'</section>'
    )


def _gex_section(snap: Dict[str, Any], chain_stats: Optional[Dict[str, Any]] = None,
                 prev_snap: Optional[Dict[str, Any]] = None) -> str:
    p3 = snap.get("p3") or {}
    gex = p3.get("gex") or {}
    cov = p3.get("coverage") or {}
    net_snap = num(gex.get("net_gex"), 0) / 1e6
    br = _gex_breakdown(chain_stats, snap)
    if not br:
        return (
            '<section class="card"><div class="sec-head"><div><div class="eyebrow">03B · GEX 敞口分布</div>'
            '<h2>GEX 分档：N/A</h2></div></div>'
            '<div class="note">本标的当前链快照无 IV/合约明细，无法按到期/行权价拆分；仅显示快照净 GEX。'
            '模型口径：call +、put −，OI 视为客户仓位，dealer 方向不可观测；$/1 点变动。</div></section>'
        )
    total_m = br["total"] / 1e6
    zero = br["zero"]
    lead = br["lead"]
    zero_share = (zero["gex"] / br["total"] * 100.0) if (zero and br["total"]) else None
    lead_share = (lead["gex"] / br["total"] * 100.0) if (lead and br["total"]) else None
    if lead:
        zero_txt = f"{zero_share:+.1f}%" if zero_share is not None else "N/A"
        head = f"净 GEX {net_snap:+.0f}M（$/1点）｜0DTE 占 {zero_txt}｜主导 {lead['exp'][5:]} {lead_share:+.1f}%"
    else:
        head = f"净 GEX {net_snap:+.0f}M（$/1点）"
    rows = []
    zero_exp = str((snap.get("zero_dte") or {}).get("expiration") or "")[:10]
    for e in br["by_exp"]:
        top_txt = "、".join(
            f"{k:.0f}{'C' if r == 'call' else 'P'} {v / 1e6:+.1f}M" for k, r, v in e["top"]
        )
        style = ' style="background:rgba(242,193,78,.06)"' if e["exp"] == zero_exp else ""
        rows.append(
            f'<tr{style}><td>{esc(e["exp"][5:])}</td><td>{e["dte"]}</td>'
            f'<td>{e["gex"] / 1e6:+.1f}</td><td>{e["share_net"]:+.1f}%</td>'
            f'<td>{e["share_gross"]:.1f}%</td><td class="top">{esc(top_txt)}</td></tr>'
        )
    table = (
        '<table class="gtable"><thead><tr><th>到期</th><th>DTE</th><th>GEX $M/1pt</th>'
        '<th>占净</th><th>占各到期|GEX|</th><th>Top strikes</th></tr></thead>'
        f'<tbody>{"".join(rows)}</tbody></table>'
    )
    diff = total_m - net_snap
    note_parts = [
        f"拆分合计 {total_m:+.1f}M vs 快照 {net_snap:+.1f}M（差 {diff:+.1f}M）；"
        f"有效覆盖 {num(cov.get('effective_gex_coverage_pct'), 0):.1f}%、OI 覆盖 {num(cov.get('oi_coverage_pct'), 0):.1f}%、"
        f"用 {gex.get('n_used', '—')} / 跳 {gex.get('n_skipped', '—')}",
        "模型：call +、put −（OI 视为客户仓位，dealer 方向不可观测）；BS 欧式、sticky-strike IV；"
        f"$/1 点；$/1% ≈ ×spot/100 ≈ {net_snap * (num(snap.get('spot'), 0) or 0) / 100:+.0f}M",
    ]
    if zero:
        note_parts.append(
            f"0DTE（{zero['exp'][5:]}）GEX {zero['gex'] / 1e6:+.1f}M，占净 {zero_share:+.1f}%、"
            f"占|GEX| {zero['share_gross']:.1f}%；收盘后 roll off 的影响约 {zero['gex'] / 1e6:+.1f}M"
        )
    if lead:
        note_parts.append(
            f"主导 {lead['exp']}（{lead['gex'] / 1e6:+.1f}M，占净 {lead_share:+.1f}%）；"
            "近端墙位与月到期墙位不可混用"
        )
    note_parts.append("占净 = 该到期 GEX / 净 GEX；正值=同向（负贡献），负值=反向抵消；因正负抵消，占比可 >100% 或为负")
    attr = _gex_spot_attr(br["rows"], snap, prev_snap)
    if attr:
        act = attr["actual"] / 1e6
        sp = attr["spot_effect"] / 1e6
        ratio_txt = f"（spot 效应是实际变化的 {abs(attr['spot_effect']) / abs(attr['actual']):.1f}×）" if attr["actual"] else ""
        note_parts.append(
            f"固定 spot 反事实：上一快照（{attr['prev_created']}）spot {attr['prev_spot']:.2f}、GEX {attr['prev_gex'] / 1e6:+.1f}M；"
            f"当前 spot {attr['cur_spot']:.2f}、GEX {attr['cur_gex'] / 1e6:+.1f}M。"
            f"用当前链固定 OI/IV，把 spot 从 {attr['cur_spot']:.2f} 移到 {attr['prev_spot']:.2f}：GEX {attr['cur_at_prev'] / 1e6:+.1f}M → "
            f"spot 效应 {sp:+.1f}M{ratio_txt}；实际变化 {act:+.1f}M；OI/IV 抵消 {attr['oi_effect'] / 1e6:+.1f}M（近似）"
        )
    else:
        note_parts.append("固定 spot 反事实：无上一快照或链明细，N/A")
    return (
        f'<section class="card"><div class="sec-head"><div><div class="eyebrow">03B · GEX 敞口分布</div>'
        f'<h2>{esc(head)}</h2></div></div>'
        f'<p class="sec-sub">按到期拆分 GEX；Top strikes 按 |GEX| 排序。ΔGEX 含 spot 移动，不能直接读成资金方向。</p>'
        f'{table}'
        f'<div class="note">{"；".join(note_parts)}。</div></section>'
    )


def _wall_layers(snap: Dict[str, Any]) -> str:
    loc = snap.get("location") or {}
    walls = loc.get("walls_v1") or {}
    cw = walls.get("call") or {}
    pw = walls.get("put") or {}
    exps = ((snap.get("forward") or {}).get("expirations") or [])
    e0 = exps[0] if exps else {}
    ewise = exps[1:4]

    def wl(w: Dict[str, Any], side: str) -> str:
        if not w or not w.get("strike"):
            return '<div class="wl-item dim">无</div>'
        extra = []
        if w.get("classification") or w.get("class"):
            extra.append(str(w.get("classification") or w.get("class")))
        if w.get("dominance") is not None:
            extra.append(f"主导 {num(w.get('dominance'), 0):.2f}×")
        fb = w.get("fallback_from_remote") or {}
        if fb:
            extra.append(f"回退自 {num(fb.get('strike'), 0):.0f}")
        oi = f"OI {kfmt(w.get('oi'))}" if w.get("oi") is not None else ""
        return f'<div class="wl-item"><b>{num(w.get("strike"), 0):.0f} {side}</b> <span>{esc(" · ".join(x for x in [oi, *extra] if x))}</span></div>'

    agg = wl(cw, "Call") + wl(pw, "Put")
    near = wl(e0.get("call_wall") or {}, "Call") + wl(e0.get("put_wall") or {}, "Put")
    indiv = []
    for e in ewise:
        exp = str(e.get("expiration") or "")[5:10]
        c = e.get("call_wall") or {}
        p = e.get("put_wall") or {}
        c_txt = f"{num(c.get('strike'), 0):.0f} {c.get('class') or '—'}" if c.get("strike") else "—"
        p_txt = f"{num(p.get('strike'), 0):.0f} {p.get('class') or '—'}" if p.get("strike") else "—"
        indiv.append(
            f'<div class="wl-item"><b>{esc(exp)}</b> <span>C {esc(c_txt)} / P {esc(p_txt)}</span></div>'
        )
    return (
        f'<div class="wall-layers">'
        f'<div class="wl-col"><h4>全档聚合（walls_v1）</h4>{agg}</div>'
        f'<div class="wl-col"><h4>最近到期 {esc(str(e0.get("expiration") or "")[5:10])}</h4>{near}</div>'
        f'<div class="wl-col"><h4>单到期（{esc(str(exps[1].get("expiration") or "")[5:10]) if len(exps) > 1 else "—"} 起）</h4>{"".join(indiv) or "<div class=wl-item dim>无</div>"}</div>'
        f'</div>'
        f'<div class="note"><b>墙位三层口径：</b>全档聚合 = 全部到期 OI 堆叠（不是单到期墙）；最近到期 = 最近一个到期档的 call_wall/put_wall；'
        f'单到期 = 每个到期档自己的墙位。三者不可混用。过滤：加权权利金 &lt; $0.05 或成交 &lt; 100 张标“彩票/噪音”，不计入有效墙位；'
        f'距现价 &gt;15% 的远端墙不进主图；PRIMARY 需通过过滤；fallback_from_remote 表示主墙过远回落。</div>'
    )


def _conditional_state_section(snap: Dict[str, Any]) -> str:
    spot = num(snap.get("spot"))
    loc = snap.get("location") or {}
    flip = num(loc.get("flip_primary"))
    exps = ((snap.get("forward") or {}).get("expirations") or [])
    e0 = exps[0] if exps else {}
    expmove_pct = num(e0.get("expmove_pct"))
    if not spot:
        return '<section class="card"><div class="eyebrow">04 · 条件路径</div><h2>现价缺失，状态机跳过</h2></section>'
    above, below, atm = _nearest_struct(snap)
    fa = above[0] if above else None
    fb = below[0] if below else None
    if flip:
        side = "下方" if spot < flip else "上方"
        dist = (spot / flip - 1.0) * 100.0
        em_txt = f" · {abs(dist / expmove_pct):.1f}×EM" if expmove_pct else ""
        heading = f"当前 {spot:.2f} 位于 Primary Flip {flip:.2f} {side}（{dist:+.2f}%{em_txt}）；盘中状态，待收盘确认。"
        if spot < flip:
            inval = f"收盘站回 {flip:.2f} 上方 → below_flip 状态失效"
        else:
            inval = f"收盘跌回 {flip:.2f} 下方 → above_flip 状态失效"
    else:
        dist = None
        heading = f"当前 {spot:.2f}；Primary Flip 缺失，只看上下方最近结构位。"
        inval = "结构位重算 → 状态重估"

    def state_of(l: Dict[str, Any]) -> str:
        if l["kind"] == "flip":
            if spot < l["price"]:
                return "已位于 Flip 下方（盘中，待收盘确认）"
            return "已位于 Flip 上方（盘中，待收盘确认）"
        if l["kind"] == "put_wall" and l["price"] > spot:
            return "上方观察（已跌穿，ITM）"
        if l["kind"] == "call_wall" and l["price"] < spot:
            return "下方观察（已站上，ITM）"
        return "上方观察（未触及）" if l["price"] > spot else "下方观察（未触及）"

    up_txt = _short_level(fa, spot) if fa else "无有效位"
    dn_txt = _short_level(fb, spot) if fb else "无有效位"
    flip_txt = f"{flip:.2f}" if flip is not None else "—"
    if flip is None:
        loc_desc = (
            f'现价 <b>{spot:.2f}</b>；Primary Flip 缺失；price_location '
            f'<b>{esc(loc.get("price_location") or "—")}</b>。盘中状态，收盘确认待定。'
        )
    else:
        loc_desc = (
            f'现价 {"低于" if spot < flip else "高于"} Primary Flip <b>{flip_txt}</b>'
            f'{f"（{dist:+.2f}%）" if dist is not None else ""}；price_location '
            f'<b>{esc(loc.get("price_location") or "—")}</b>。盘中状态，收盘确认待定。'
        )
    loc_card = (
        f'<div class="path"><div class="dir">当前位置 · LOCATION</div>'
        f'<div class="val neu">{spot:.2f}</div>'
        f'<div class="desc">{loc_desc}</div></div>'
    )
    up_card = (
        f'<div class="path"><div class="dir">上行触发 · TRIGGER UP</div>'
        f'<div class="val up">{fa["price"]:.2f}</div>'
        f'<div class="desc">{esc(up_txt)}；{"未触发" if fa else "无有效位"}。收盘站稳才确认，跌回下方失效。</div></div>'
        if fa else
        '<div class="path"><div class="dir">上行触发 · TRIGGER UP</div><div class="val up">—</div><div class="desc">上方无有效结构位。</div></div>'
    )
    dn_card = (
        f'<div class="path"><div class="dir">下行触发 · TRIGGER DOWN</div>'
        f'<div class="val down">{fb["price"]:.2f}</div>'
        f'<div class="desc">{esc(dn_txt)}；{"未触发" if fb else "无有效位"}。收盘跌破才确认，站回失效。</div></div>'
        if fb else
        '<div class="path"><div class="dir">下行触发 · TRIGGER DOWN</div><div class="val down">—</div><div class="desc">下方无有效结构位。</div></div>'
    )
    rows = []
    for l in (above[:3] + list(reversed(below[:3]))):
        rows.append(
            f'<tr><td>{l["price"]:.2f}</td><td>{esc(l["label"])}</td><td>{esc(l["layer"])}</td>'
            f'<td>{(l["price"] / spot - 1.0) * 100.0:+.2f}%</td><td>{esc(state_of(l))}</td></tr>'
        )
    table = (
        '<table class="gtable"><thead><tr><th>价位</th><th>类型</th><th>层级</th><th>距现价</th><th>当前状态</th></tr></thead>'
        f'<tbody>{"".join(rows) or "<tr><td colspan=5>无结构位</td></tr>"}</tbody></table>'
    )
    return (
        f'<section class="card"><div class="sec-head"><div><div class="eyebrow">04 · 条件路径（状态机）</div>'
        f'<h2>{esc(heading)}</h2></div></div>'
        f'<div class="paths">{loc_card}{up_card}{dn_card}</div>'
        f'{table}'
        f'<div class="note"><b>判定口径：</b>以收盘 / 稳定站上为准；盘中瞬时触线只算警报，不算确认。'
        f'当前状态的失效：{esc(inval)}；下行/上行确认以收盘为准。观察线不是预测线；当前已在 Flip 下方时，Flip 是“收复位”，不是“跌破触发位”。</div>'
        f'</section>'
    )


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

    flip_dp = num(fc.get("flip_distance_pct_15y"))
    flip_val = f"{flip_dp:.1f}%" if flip_dp is not None else "N/A"
    flip_sub = (
        f"15 年距离分位（不是命中率/可靠性）· Flip 5日稳定区间 {num(stab.get('range_pct'), 2):.2f}% · {stab.get('label', '—')}"
        if flip_dp is not None else
        "15y oi_history 未提供（仅 SPY/QQQ 有）；不以 0 代替"
    )
    tiles = [
        (
            "GEX 质量（$/1点）",
            f"{num(cov.get('effective_gex_coverage_pct'), 0):.1f}%",
            f"有效覆盖 · OI 覆盖 {num(cov.get('oi_coverage_pct'), 0):.1f}% · 用 {gex.get('n_used', '—')} / 跳 {gex.get('n_skipped', '—')}",
        ),
        (
            "墙位强度",
            f"Call {num(cw.get('strike'), 0):.0f} {num(cw.get('dominance'), 0):.2f}×",
            f"{cw.get('strength', '—')} · {cw.get('classification', '—')} ｜ Put {num(pw.get('strike'), 0):.0f} {num(pw.get('dominance'), 0):.2f}× {pw.get('classification', '—')}",
        ),
        (
            "Flip 距离分位（15年）",
            flip_val,
            flip_sub,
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

def iv_term_svg(exps: List[Dict[str, Any]], prev_iv: Optional[Dict[str, float]] = None) -> str:
    W, H = 780, 170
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
        exp = str(e.get("expiration", ""))[5:]
        delta_txt = ""
        if prev_iv:
            prev = prev_iv.get(str(e.get("expiration", ""))[:10])
            if prev is not None:
                delta_txt = f" · ΔIV {v - prev * 100.0:+.1f}pt"
        parts.append(
            f'<circle cx="{x:.1f}" cy="{y(v):.1f}" r="{5 if hot else 4}" fill="{"#f2c14e" if hot else "#5b9dff"}" stroke="#0d1218" stroke-width="2"/>'
            f'<text x="{x:.1f}" y="{y(v) - 12:.1f}" fill="{"#f2c14e" if hot else "#cfe0f2"}" font-size="11.5" font-weight="700" text-anchor="middle">{v:.1f}%</text>'
            f'<text x="{x:.1f}" y="{bot + 22:.1f}" fill="#9cafc2" font-size="10.5" text-anchor="middle">{esc(exp)} · DTE {e.get("dte", "—")}</text>'
            f'<text x="{x:.1f}" y="{bot + 38:.1f}" fill="#6a7d91" font-size="9.5" text-anchor="middle">{esc(delta_txt.replace(" · ", "")) if delta_txt else "ΔIV N/A"}</text>'
        )
    parts.append('<defs><linearGradient id="ivfill" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5b9dff" stop-opacity="0.22"/><stop offset="1" stop-color="#5b9dff" stop-opacity="0"/></linearGradient></defs>')
    return f'<svg class="chart" viewBox="0 0 {W} {H}" role="img" aria-label="ATM IV 期限结构（含 ΔIV）">' + "".join(parts) + "</svg>"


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
    z = snap.get("zero_dte") or {}
    vm = _vol_metrics(snap)
    near_label = f"0DTE ATM IV（{str(z.get('expiration') or '今日')[:10]} 到期）" if (z.get("atm_iv") is not None or z.get("expected_move_pct") is not None) else "ATM IV（近端）"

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
        ("IV/RV5（年化）", f"{r5:.2f}×" if r5 is not None else "—", "年化口径，非同期"),
        ("IV/RV20（年化）", f"{r20:.2f}×" if r20 is not None else "—", "年化口径"),
        ("IV Rank", f"{iv_rank:.1f}" if iv_rank is not None else "—", "0DTE ATM IV 历史分位"),
        ("Skew（25Δ Put−Call）", f"{skew:.2f}" if skew is not None else "—",
         (f"最近期限，百分点；动量 {skew_mom:+.2f}" if skew_mom is not None else "最近期限，百分点")),
        ("期限比", f"{term_ratio:.2f}" if term_ratio is not None else "—", f"动量 {term_mom:+.2f}" if term_mom is not None else "—"),
        ("VIX（市场级）", f"{vix_val:.2f}" if vix_val is not None else "—",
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
    if vm["em0"] and vm["sigma0"] and vm["rv5ref"]:
        if vm["has_0dte"]:
            claim = (
                f"0DTE 跨式 ±{vm['em0']:.2f}%（1σ≈{vm['sigma0']:.2f}%）vs RV5 日均 {vm['rv5d']:.2f}%（{vm['ratio0']:.1f}×）"
            )
        else:
            claim = (
                f"下一档 {vm['e0_exp']} 跨式 ±{vm['em0']:.2f}%（1σ≈{vm['sigma0']:.2f}%）vs RV5 同期限折算 {vm['rv5ref']:.2f}%（{vm['ratio0']:.1f}×）"
            )
        if vm["em1"] and vm["sigma1"] and vm["rv20same"]:
            claim += f"；{vm['e0_exp']} 跨式 ±{vm['em1']:.2f}% vs RV20 同期 {vm['rv20same']:.2f}%（{vm['ratio1']:.1f}×）"
    elif atmp is not None:
        claim = ("0DTE ATM IV " if vm["has_0dte"] else "近端 ATM IV ") + f"{atmp:.1f}%（年化）"
    iv_mom_txt = f"{iv_mom:+.2f}" if iv_mom is not None else "—"
    iv_mom1_txt = f"{iv_mom1:+.2f}" if iv_mom1 is not None else "—"
    return (
        f'<section class="card">'
        f'<div class="sec-head"><div><div class="eyebrow">03 · 波动定价</div>'
        f'<h2>{esc(claim)}</h2></div></div>'
        f'<p class="sec-sub">' + ("0DTE 只有几小时，年化 IV 会被放大；IV/RV 年化比值不是同期限溢价。0DTE 跨式≈0.8σ，1σ≈跨式/0.8；这是定价事实，只作环境标注，不做方向判断。" if vm["has_0dte"] else "晚报当日 0DTE 已到期，无 0DTE 数据；“下一档”为最近未到期合约，与 RV5 的对比已折算到同一期限。跨式≈0.8σ，1σ≈跨式/0.8；这是定价事实，只作环境标注，不做方向判断。") + '</p>'
        f'<div class="vol-grid"><div class="vol-bars">'
        + bar(near_label, atmp, "#5b9dff", "年化")
        + bar("RV5（年化）", rv5, "#4cd08a", "5日已实现")
        + bar("RV20（年化）", rv20, "#f2c14e", "20日已实现")
        + f'</div><div class="vchips">{chip_html}</div></div>'
        f'<div class="note"><b>状态标记：</b>{esc(flag_txt)}；IV 动量(z) {iv_mom_txt}；0DTE IV 1D {iv_mom1_txt}pt（百分点）｜趋势 {esc((snap.get("regime") or {}).get("trend", "—"))} ｜ IV 档 {esc((snap.get("regime") or {}).get("iv_level", "—"))}。'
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
            f'ExpMove（ATM 跨式）±{num(e.get("expmove_pct"), 0):.2f}%｜ATM IV {num(e.get("atm_iv"), 0) * 100:.1f}%（年化）｜ATM 行权价 {num(e.get("atm_strike"), 0):.0f}。'
            f'成交量：Call {kfmt(e.get("call_volume"))} / Put {kfmt(e.get("put_volume"))}。'
            f'ΔOI = 与上一交易日同源 OI 的差（约 1 个交易日）；volume = 当日累计成交量（快照时点）；两者窗口不同，不能直接比较 ΔOI 与 volume，也不能拆分开/平仓构成，不做方向推导。到期后该档集中位消失，结构位需按新到期档重看。</p></details>'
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
        f'<h2>今日 0DTE：P/C {pc:.2f}，0DTE 跨式 <span style="color:var(--amber)">±{z_exp:.2f}%</span>，MaxPain {num(z.get("max_pain"), 0):.0f}</h2></div>'
        f'<span class="badge amber">今日收盘后失效</span></div>'
        f'<div class="kpis">'
        f'<div class="kpi"><div class="kl">CALL OI</div><div class="kv" style="color:var(--call)">{kfmt(z.get("call_oi"))}</div><div class="ks">成交量 {kfmt(z.get("call_volume"))}</div></div>'
        f'<div class="kpi"><div class="kl">PUT OI</div><div class="kv" style="color:var(--put)">{kfmt(z.get("put_oi"))}</div><div class="ks">成交量 {kfmt(z.get("put_volume"))}</div></div>'
        f'<div class="kpi"><div class="kl">0DTE ATM IV（年化）</div><div class="kv">{num(z.get("atm_iv"), 0) * 100:.1f}%</div><div class="ks">ATM 行权价 {num(z.get("atm_strike"), 0):.0f}</div></div>'
        f'</div>'
        f'<div class="dblock" style="border-top:0;padding-top:4px"><div class="dhead">ΔOI 最大变动（今日到期档）</div>{zrows}</div>'
        f'<div class="note"><b>机制参考：</b>当日到期的 Gamma / 钉住行为由该档主导；上述 MaxPain 与集中位在今日收盘后全部失效。P/C = Put OI / Call OI（存量），不代表方向。'
        f'0DTE 跨式≈0.8σ；1σ≈跨式/0.8；年化 IV 只用于同一期限比较，不能直接和 RV5/RV20 年化值比。</div>'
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
            n_val = card.get("n")
            if n_val is not None:
                seg += f"N={n_val}"
                if card.get("n_eval") is not None:
                    seg += f"（已评价 {card.get('n_eval')}）"
            if rate is not None:
                seg += f"命中率 {rate * 100:.1f}%"
            if ci and ci[0] is not None:
                seg += f"（聚类稳健 95% CI {ci[0] * 100:.1f}%–{ci[1] * 100:.1f}%）"
            if base is not None:
                seg += f"｜同标的×月基率 {base * 100:.1f}%"
            if lift is not None:
                seg += f"｜超额 {lift:+.1f}pp"
            if card.get("cluster_weeks") is not None:
                seg += f"｜独立事件≈周聚类 {card.get('cluster_weeks')}"
            if card.get("span_start") and card.get("span_end"):
                seg += f"｜跨度 {card.get('span_start')}~{card.get('span_end')}"
            if card.get("hit_definition"):
                seg += f"｜命中定义 {esc(card.get('hit_definition'))}"
            if card.get("mfe") is not None and card.get("mae") is not None:
                seg += f"｜MFE {float(card.get('mfe')) * 100:+.1f}% / MAE {float(card.get('mae')) * 100:+.1f}%"
            if card.get("expectancy_after_cost") is None and card.get("expectancy_note"):
                seg += f"｜{esc(card.get('expectancy_note'))}"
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
        f"状态年龄 <b>{esc(regime.get('age', '—'))}</b> 天 ｜ 位置 <b>{esc(loc.get('price_location') or '—')}</b> ｜ "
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
        f'<p>Gamma {esc(regime.get("gamma", "—"))}｜GEX（$/1点）<b>{gex_m:+.0f}M</b>｜VIX <b>{vix:.1f}</b>（1d {vix1:+.1f}%）。'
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
.evi.a{color:var(--green);border-color:rgba(76,208,138,.32);background:rgba(76,208,138,.06)}
.evi.b{color:var(--call);border-color:rgba(74,163,255,.30);background:rgba(74,163,255,.06)}
.evi.c{color:var(--amber);border-color:rgba(242,193,78,.32);background:rgba(242,193,78,.06)}
.statecard{border-color:rgba(91,157,255,.38);background:linear-gradient(180deg,rgba(24,34,48,.96),rgba(14,20,28,.96))}
.state-rows{display:flex;flex-direction:column;gap:8px;margin-top:10px}
.state-row{display:grid;grid-template-columns:78px 1fr auto;gap:8px 12px;align-items:start;border:1px solid var(--line2);border-radius:10px;padding:10px 12px;background:var(--panel2)}
.state-q{font-size:11.5px;font-weight:750;color:var(--text);letter-spacing:.04em}
.state-q span{display:block;font-size:9px;color:var(--dim);font-weight:500;margin-top:2px}
.state-main{min-width:0}
.state-a{font-size:15.5px;font-weight:750;line-height:1.35}
.state-a em{font-style:normal;font-size:10.5px;color:var(--muted);font-weight:500;margin-left:6px}
.state-d{font-size:11.5px;color:var(--muted);line-height:1.55;margin-top:3px}
.state-x{font-size:10.5px;color:var(--dim);line-height:1.5;margin-top:2px}
.state-row .evi{margin-left:0;align-self:start}
.state-story{margin:0 0 12px;padding:11px 14px 12px;border-left:3px solid var(--accent);border-radius:8px;background:rgba(91,157,255,.07)}
.state-story.warn{border-left-color:var(--amber);background:rgba(242,193,78,.08)}
.state-story.watch{border-left-color:var(--call);background:rgba(74,163,255,.07)}
.state-story.calm{border-left-color:var(--green);background:rgba(76,208,138,.06)}
.state-story .story-tag{font-size:10px;letter-spacing:.12em;color:var(--muted);font-weight:700;margin-bottom:4px}
.state-story p{margin:0;font-size:13px;line-height:1.85;color:var(--text)}
.gtable{width:100%;border-collapse:collapse;font-size:11.5px;margin-top:8px}
.gtable th,.gtable td{padding:6px 6px;border-top:1px solid var(--line2);text-align:right;vertical-align:top}
.gtable th:first-child,.gtable td:first-child{text-align:left}
.gtable th{color:var(--dim);font-weight:600;font-size:10px;border-top:0}
.gtable td.top{text-align:left;color:var(--muted);font-size:10.5px}
.wall-layers{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px;margin-top:10px}
.wl-col{border:1px solid var(--line2);border-radius:10px;padding:9px 10px;background:var(--panel2);min-width:0}
.wl-col h4{margin:0 0 5px;font-size:10px;letter-spacing:.04em;color:var(--dim);font-weight:600}
.wl-item{font-size:11px;color:var(--muted);line-height:1.5;margin-top:2px}
.wl-item b{color:var(--text);font-weight:650}
.wl-item.dim{color:var(--dim)}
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
  .state-row{grid-template-columns:1fr}
  .state-q span{display:inline;margin-left:6px}
  .wall-layers{grid-template-columns:1fr}
  .gtable{font-size:10.5px}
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
    prev_snap = trail[-2] if len(trail) >= 2 else None
    prev_iv: Dict[str, float] = {}
    if prev_snap:
        for pe in ((prev_snap.get("forward") or {}).get("expirations") or []):
            pv = num(pe.get("atm_iv"))
            if pv is not None:
                prev_iv[str(pe.get("expiration") or "")[:10]] = pv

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
        prev_atm = prev_iv.get(str(e.get("expiration", ""))[:10])
        dlt = (num(e.get("atm_iv"), 0) - prev_atm) * 100.0 if prev_atm is not None else None
        dlt_span = (f'<span class="m"><i>ΔIV</i><b>{dlt:+.1f}pt</b></span>' if dlt is not None
                    else '<span class="m"><i>ΔIV</i><b>N/A</b></span>')
        exp_rows.append(
            f'<div class="exp-row">'
            f'<div class="exp-id"><b>{esc(str(e.get("expiration", ""))[5:])}</b><span>DTE {e.get("dte", "—")}</span></div>'
            f'<div class="exp-metrics">'
            f'<span class="m"><i>ExpMove（跨式）</i><b>±{num(e.get("expmove_pct"), 0):.2f}%</b></span>'
            f'<span class="m"><i>ATM IV（年化）</i><b>{num(e.get("atm_iv"), 0) * 100:.1f}%</b></span>'
            f'{dlt_span}'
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
    fc = p3.get("flip_context") or {}
    fc_dp = num(fc.get("flip_distance_pct_15y"))
    fc_stab = fc.get("stability_5d") or {}
    if fc_dp is not None:
        flip_ctx_note = (
            f"Flip 距离分位 {fc_dp:.1f}% = |spot/flip-1| 在 15 年历史中的分位（不是命中率/可靠性）；"
            f"basis：{fc.get('flip_distance_basis', '—')}。"
            f"Flip 5日稳定区间 {num(fc_stab.get('range_pct'), 0):.2f}% 是 flip 自身 5 日波动范围（不是价格区间），"
            f"{fc_stab.get('label', '—')}，n={fc_stab.get('n', '—')}。"
        )
    else:
        flip_ctx_note = "Flip 距离分位/5日稳定区间：本标的未提供（仅 SPY/QQQ 有 15y oi_history），不以 0 代替。"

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
  {_state_card(snap, radar=radar, history=trail, chain_stats=chain_stats)}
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
        <div class="chip"><div class="cl">GEX（$/1点）</div><div class="cv">{gex_m:+.0f}M</div><div class="cs">净 Gamma 暴露（模型）</div></div>
      </div>
    </div>
    <div class="verdict"><div class="bar"></div><p><span class="tag">一句话</span>{verdict}</p></div>
  </section>

  {compare_html}

  {_env_section(snap, context_history)}

  <section class="card">
    <div class="sec-head"><div><div class="eyebrow">02 · 价格结构</div>
    <h2>{cw_title}，Primary Flip <span style="color:var(--amber)">{flip:.2f}</span> 是决策位</h2></div></div>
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
    {_wall_layers(snap)}
    <div class="note"><b>口径：</b>Put Wall 当前为“未达标”（location.put_wall = null）；图中 Put 远端参考来自 walls_v1，不构成当前 Put Wall。MaxPain {num(ctx.get("max_pain"), 0):.0f}（仅结算参考）。集中行 = 全部到期档聚合，未按到期细分。{flip_ctx_note}{f"远端 Call Wall {cw_strike_raw:.0f}（{cw.get('classification','—')}）距现价超过 15%，不进入主图区间。" if cw_far else ""}</div>
    <div class="note"><b>彩票/噪音过滤：</b>{chain_note}</div>
  </section>

  {_vol_panel(snap)}

  {_gex_section(snap, chain_stats, prev_snap)}

  {_conditional_state_section(snap)}

  <section class="card">
    <div class="sec-head"><div><div class="eyebrow">05 · 到期时钟</div>
    <h2>{esc(claim_clock)}</h2></div></div>
    <p class="sec-sub">ΔOI = 与上一交易日同源 OI 的差（约 1 个交易日）；增/减无法拆分开仓/平仓；volume = 当日累计成交量（快照时点）；两者窗口不同，不能直接比较 ΔOI 与 volume。</p>
    {"".join(exp_rows) if exp_rows else '<div class="muted small">无到期档数据</div>'}
    {exps_note}
    <div class="term-head"><span class="t">ATM IV 期限结构（含 ΔIV）</span><span class="t">ΔIV = 与上一场同到期 ATM IV 差（pt）</span></div>
    <div class="chart-scroll">{iv_term_svg(exps, prev_iv)}</div>
    <div class="note"><b>ΔIV 口径：</b>仅同到期可比；上一场没有的到期标 N/A。0DTE IV 1D（快照字段）={num((snap.get("momentum") or {}).get("iv_momentum_1d"), 0):+.2f}pt（百分点）；0DTE 只有几小时，年化 IV 会被放大。</div>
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
    <p>本页只重排与图形化同一份快照字段；状态卡为规则化的条件性倾向（带证据等级、期限与失效条件），不构成方向性结论或交易建议。已回测否决的“负 Gamma=看跌”“Flip 穿越=方向”不使用。</p>
    <p>失效规则：到期后该档集中位消失，结构位需按新到期档重看；ΔOI 为与上一交易日同源 OI 的差（约 1 个交易日），volume 为当日累计；集中行 = 全部到期档聚合（未按到期细分）。本报告为盘前/盘后风险提醒，不构成交易建议。</p>
  </footer>
</main>
</body>
</html>
"""
    return html_doc
