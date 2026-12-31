# -*- coding: utf-8 -*-
"""免费市场上下文补全（事件快照 context 层，2026-12-30；2026-12-31 修订）。

修订要点（按回测审查结果）：
  - 相对板块强弱仅作描述性背景，不构成方向信号；无可靠板块代理时明确输出 N/A，
    不再用 SPY 冒充板块、也不再把 ETF 自身与自身比较后标成 NEUTRAL。
  - 相对强弱同时给出 1D / 5D / 20D 三个窗口，避免只看单日噪声。
  - 免费日线缓存从 1 年扩展到 5 年，用于计算环境指标的近 1 年历史百分位。
  - VIX 期限结构只用于描述波动/风险环境；历史回测显示它区分的是波动幅度而非方向。

数据来源：data/closes（已有）或 yfinance 免费日线缓存（data/context_history/*.csv）。
拿不到就返回 None，不猜数。
"""

from __future__ import annotations

import datetime
import json
import os
from functools import lru_cache
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from engine.eval_data import closes_for_ticker

CACHE_PERIOD = "5y"

# yahoo symbol -> safe cache name
CONTEXT_SYMBOLS = {
    "SPY": "SPY", "QQQ": "QQQ", "IWM": "IWM",
    "^VIX": "VIX", "^VIX9D": "VIX9D", "^VIX3M": "VIX3M", "^VIX6M": "VIX6M",
    "^VVIX": "VVIX", "^SKEW": "SKEW",
    "^TNX": "TNX", "^FVX": "FVX", "^IRX": "IRX", "DX-Y.NYB": "DXY",
    "XLK": "XLK", "SMH": "SMH", "XLF": "XLF", "XLE": "XLE", "XLV": "XLV",
    "XLB": "XLB", "XLY": "XLY", "XBI": "XBI", "GDX": "GDX", "SLV": "SLV",
}

# 只给有可靠、可辩护的板块 ETF 代理的标的做相对强弱；
# 板块 ETF 自身（SPY/QQQ/IWM/GDX/SLV/XBI 等）和缺少可靠代理的标的返回 N/A。
SECTOR_MAP = {
    "SOXX": "SMH", "NVDA": "SMH", "SNDK": "SMH",
    "ISRG": "XLV",
    "TSLA": "XLY",
    "COIN": "XLF",
    "PLTR": "XLK", "NBIS": "XLK", "NOW": "XLK", "MSTR": "XLK",
    "MP": "XLB", "USAR": "XLB",
}


def _safe_name(symbol: str) -> str:
    return CONTEXT_SYMBOLS.get(symbol, symbol.replace("^", "").replace("-", "_").replace(".", "_"))


def _ctx_dir(data_root: str | os.PathLike) -> Path:
    return Path(data_root) / "data" / "context_history"


def _read_series(path: Path) -> List[Tuple[str, float]]:
    if not path.exists():
        return []
    out: List[Tuple[str, float]] = []
    try:
        with path.open(encoding="utf-8-sig") as f:
            header = f.readline().strip().split(",")
            try:
                di = header.index("date")
                ci = header.index("close")
            except ValueError:
                return []
            for line in f:
                parts = line.strip().split(",")
                if len(parts) <= max(di, ci):
                    continue
                try:
                    out.append((parts[di][:10], float(parts[ci])))
                except ValueError:
                    continue
    except Exception:  # noqa: BLE001
        return []
    return out


def _refresh_cache(data_root: str | os.PathLike, today: str, symbols: List[str]) -> None:
    """每天最多拉一次 yfinance 免费日线并落盘缓存；失败静默返回。"""
    cdir = _ctx_dir(data_root)
    cdir.mkdir(parents=True, exist_ok=True)
    meta_path = cdir / "_meta.json"
    try:
        if meta_path.exists():
            _meta = json.loads(meta_path.read_text(encoding="utf-8"))
            if (_meta.get("date") == today and _meta.get("period") == CACHE_PERIOD
                    and set(symbols).issubset(set(_meta.get("symbols") or []))):
                return
    except Exception:  # noqa: BLE001
        pass
    try:
        import yfinance as yf

        data = yf.download(
            symbols, period=CACHE_PERIOD, interval="1d", auto_adjust=False,
            progress=False, threads=True, group_by="column",
        )
        if data is None or getattr(data, "empty", True):
            return
        close = data["Close"] if "Close" in data.columns.get_level_values(0) else data
        for sym in symbols:
            if sym not in close.columns:
                continue
            s = close[sym].dropna()
            if s.empty:
                continue
            p = cdir / f"{_safe_name(sym)}.csv"
            with p.open("w", encoding="utf-8", newline="\n") as f:
                f.write("date,close\n")
                for idx, val in s.items():
                    f.write(f"{str(idx)[:10]},{float(val)}\n")
        meta_path.write_text(
            json.dumps({"date": today, "period": CACHE_PERIOD, "symbols": sorted(symbols)}),
            encoding="utf-8",
        )
    except Exception:  # noqa: BLE001
        pass


@lru_cache(maxsize=256)
def _full_series(symbol: str, data_root_str: str) -> Tuple[Tuple[str, float], ...]:
    cache_rows = _read_series(_ctx_dir(data_root_str) / f"{_safe_name(symbol)}.csv")
    merged: Dict[str, float] = {d: c for d, c in cache_rows}
    for r in closes_for_ticker(data_root_str, symbol):
        merged[r["date"]] = r["close"]
    return tuple(sorted(merged.items()))


def _series(symbol: str, data_root: str | os.PathLike, as_of: Optional[str] = None) -> List[Tuple[str, float]]:
    rows = list(_full_series(symbol, str(data_root)))
    if as_of is not None:
        rows = [r for r in rows if r[0] <= as_of]
    return rows


def _last_value_ret(rows: List[Tuple[str, float]]) -> Dict[str, Any]:
    if not rows:
        return {"value": None, "prev": None, "ret_1d": None, "date": None}
    value = rows[-1][1]
    prev = rows[-2][1] if len(rows) >= 2 else None
    ret = (value / prev - 1.0) if (prev and prev > 0) else None
    return {"value": value, "prev": prev, "ret_1d": ret, "date": rows[-1][0]}


def _r(x: Optional[float], nd: int = 6) -> Optional[float]:
    return None if x is None else round(float(x), nd)


def _label(pp: Optional[float]) -> Optional[str]:
    if pp is None:
        return None
    if pp >= 0.5:
        return "STRONG"
    if pp <= -0.5:
        return "WEAK"
    return "NEUTRAL"


def _common_rel_pp(
    rows_a: List[Tuple[str, float]],
    rows_b: List[Tuple[str, float]],
    n: int,
) -> Optional[float]:
    """A 相对 B 的 n 个共同交易日累计收益差（百分点）；日期必须对齐。"""
    if not rows_a or not rows_b:
        return None
    ma = dict(rows_a)
    mb = dict(rows_b)
    dates = sorted(set(ma) & set(mb))
    if len(dates) <= n:
        return None
    d0, d1 = dates[-(n + 1)], dates[-1]
    a0, a1, b0, b1 = ma[d0], ma[d1], mb[d0], mb[d1]
    if min(a0, a1, b0, b1) <= 0:
        return None
    return ((a1 / a0 - 1.0) - (b1 / b0 - 1.0)) * 100.0


def _pct_rank(rows: List[Tuple[str, float]], value: Optional[float], lookback: int = 252) -> Optional[float]:
    """当前值在最近 lookback 个观测中的百分位（0-100）；样本不足返回 None。"""
    if value is None:
        return None
    vals = [v for _, v in rows[-lookback:] if v is not None]
    if len(vals) < 20:
        return None
    return round(sum(1 for x in vals if x <= value) / len(vals) * 100.0, 1)


def _ratio_rows(
    rows_a: List[Tuple[str, float]],
    rows_b: List[Tuple[str, float]],
) -> List[Tuple[str, float]]:
    mb = dict(rows_b)
    out: List[Tuple[str, float]] = []
    for d, v in rows_a:
        if d in mb and v and mb[d] and mb[d] > 0:
            out.append((d, v / mb[d]))
    return out


def build_market_context(
    ticker: str,
    data_root: str | os.PathLike = ".",
    as_of: Optional[str] = None,
    allow_network: bool = True,
) -> Dict[str, Any]:
    """构造快照 context 的新增免费字段；拿不到的字段为 None。"""
    ticker = (ticker or "").upper()
    if allow_network:
        _refresh_cache(data_root, datetime.date.today().isoformat(), list(CONTEXT_SYMBOLS.keys()))
    spy_rows = _series("SPY", data_root, as_of)
    qqq_rows = _series("QQQ", data_root, as_of)
    tk_rows = _series(ticker, data_root, as_of)
    spy = _last_value_ret(spy_rows)
    qqq = _last_value_ret(qqq_rows)
    tk = _last_value_ret(tk_rows)

    sector_etf = SECTOR_MAP.get(ticker)
    sec_rows: List[Tuple[str, float]] = _series(sector_etf, data_root, as_of) if sector_etf else []
    sec = _last_value_ret(sec_rows) if sec_rows else {"value": None, "prev": None, "ret_1d": None, "date": None}

    rel_1d = _common_rel_pp(tk_rows, sec_rows, 1) if sector_etf else None
    rel_5d = _common_rel_pp(tk_rows, sec_rows, 5) if sector_etf else None
    rel_20d = _common_rel_pp(tk_rows, sec_rows, 20) if sector_etf else None
    if not sector_etf:
        mapping_status = "NO_SECTOR_PROXY"
    elif rel_1d is None:
        mapping_status = "INSUFFICIENT_DATA"
    else:
        mapping_status = "PROXY"
    rel_pp = rel_1d
    sector_relative = _label(rel_1d)
    sector_relative_5d = _label(rel_5d)
    sector_relative_20d = _label(rel_20d)

    vix_rows = _series("^VIX", data_root, as_of)
    vix = _last_value_ret(vix_rows)
    if vix["value"] is None:
        # 兜底：本地 VIX 历史（1990 起，最新到最新收盘日）
        vrows = _read_series(Path(data_root) / "data" / "vix_history" / "VIX.csv")
        if as_of:
            vrows = [r for r in vrows if r[0] <= as_of]
        vix = _last_value_ret(vrows)
        vix_rows = vrows
    vix9d_rows = _series("^VIX9D", data_root, as_of)
    vix3m_rows = _series("^VIX3M", data_root, as_of)
    vix6m_rows = _series("^VIX6M", data_root, as_of)
    vvix_rows = _series("^VVIX", data_root, as_of)
    skew_rows = _series("^SKEW", data_root, as_of)
    vix9d = _last_value_ret(vix9d_rows)
    vix3m = _last_value_ret(vix3m_rows)
    vix6m = _last_value_ret(vix6m_rows)
    vvix = _last_value_ret(vvix_rows)
    skew = _last_value_ret(skew_rows)
    tnx = _last_value_ret(_series("^TNX", data_root, as_of))
    fvx = _last_value_ret(_series("^FVX", data_root, as_of))
    irx = _last_value_ret(_series("^IRX", data_root, as_of))
    dxy = _last_value_ret(_series("DX-Y.NYB", data_root, as_of))

    vix_term_ratio = None
    vix_term_structure = None
    term_rows: List[Tuple[str, float]] = []
    if vix["value"] and vix3m["value"]:
        vix_term_ratio = vix["value"] / vix3m["value"]
        term_rows = _ratio_rows(vix_rows, vix3m_rows)
        if vix_term_ratio > 1.02:
            vix_term_structure = "BACKWARDATION"
        elif vix_term_ratio < 0.98:
            vix_term_structure = "CONTANGO"
        else:
            vix_term_structure = "FLAT"

    return {
        "spy_return": _r(spy["ret_1d"]),
        "qqq_return": _r(qqq["ret_1d"]),
        "sector_relative": sector_relative,
        "sector_relative_pp": _r(rel_pp, 3),
        "sector_relative_5d": sector_relative_5d,
        "sector_relative_5d_pp": _r(rel_5d, 3),
        "sector_relative_20d": sector_relative_20d,
        "sector_relative_20d_pp": _r(rel_20d, 3),
        "sector_mapping_status": mapping_status,
        "sector_etf": sector_etf,
        "sector_return": _r(sec["ret_1d"]),
        "ticker_return": _r(tk["ret_1d"]),
        "vix": _r(vix["value"], 3),
        "vix_return_1d": _r(vix["ret_1d"]),
        "vix9d": _r(vix9d["value"], 3),
        "vix3m": _r(vix3m["value"], 3),
        "vix6m": _r(vix6m["value"], 3),
        "vix_term_ratio_3m": _r(vix_term_ratio, 4),
        "vix_term_structure": vix_term_structure,
        "vix_term_percentile_1y": _pct_rank(term_rows, vix_term_ratio),
        "vix_percentile_1y": _pct_rank(vix_rows, vix["value"]),
        "vvix": _r(vvix["value"], 3),
        "vvix_percentile_1y": _pct_rank(vvix_rows, vvix["value"]),
        "skew_index": _r(skew["value"], 3),
        "skew_percentile_1y": _pct_rank(skew_rows, skew["value"]),
        "us10y": _r(tnx["value"], 3),
        "us5y": _r(fvx["value"], 3),
        "us3m": _r(irx["value"], 3),
        "dxy": _r(dxy["value"], 3),
        "dxy_return_1d": _r(dxy["ret_1d"]),
        "context_as_of": spy["date"] or tk["date"],
        "context_source": f"data_closes+free_eod_cache({CACHE_PERIOD})",
    }
