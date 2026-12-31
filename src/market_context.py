# -*- coding: utf-8 -*-
"""免费市场上下文补全（事件快照 context 层，2026-12-30）。

填补此前一直为空的 context.spy_return / qqq_return / sector_relative，并附带免费可得：
  - VIX 期限结构：^VIX / ^VIX9D / ^VIX3M / ^VIX6M / ^VVIX / ^SKEW
  - 利率与美元：^TNX(10Y) / ^FVX(5Y) / ^IRX(3M) / DX-Y.NYB
  - 标的与板块相对强弱：ticker 1 日收益 − 板块 ETF 1 日收益（STRONG/WEAK/NEUTRAL）
所有数据来自 data/closes（已有）或 yfinance 免费日线缓存（data/context_history/*.csv）。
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

# yahoo symbol -> safe cache name
CONTEXT_SYMBOLS = {
    "SPY": "SPY", "QQQ": "QQQ", "IWM": "IWM",
    "^VIX": "VIX", "^VIX9D": "VIX9D", "^VIX3M": "VIX3M", "^VIX6M": "VIX6M",
    "^VVIX": "VVIX", "^SKEW": "SKEW",
    "^TNX": "TNX", "^FVX": "FVX", "^IRX": "IRX", "DX-Y.NYB": "DXY",
    "XLK": "XLK", "SMH": "SMH", "XLF": "XLF", "XLE": "XLE", "XLV": "XLV",
    "XBI": "XBI", "GDX": "GDX", "SLV": "SLV",
}

SECTOR_MAP = {
    "SPY": "SPY", "QQQ": "QQQ", "IWM": "IWM",
    "SOXX": "SMH", "NVDA": "SMH", "SNDK": "SMH",
    "GDX": "GDX", "SLV": "SLV", "XBI": "XBI", "ISRG": "XBI",
    "TSLA": "QQQ", "MSTR": "QQQ", "COIN": "XLF", "PLTR": "XLK", "NBIS": "XLK",
    "SPCX": "SPY", "MP": "SPY", "USAR": "SPY", "BE": "SPY", "NNE": "SPY",
    "NOW": "XLK",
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
            if (_meta.get("date") == today and _meta.get("period") == "1y"
                    and set(symbols).issubset(set(_meta.get("symbols") or []))):
                return
    except Exception:  # noqa: BLE001
        pass
    try:
        import yfinance as yf

        data = yf.download(
            symbols, period="1y", interval="1d", auto_adjust=False,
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
        meta_path.write_text(json.dumps({"date": today, "period": "1y", "symbols": sorted(symbols)}), encoding="utf-8")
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


def build_market_context(
    ticker: str,
    data_root: str | os.PathLike = ".",
    as_of: Optional[str] = None,
    allow_network: bool = True,
) -> Dict[str, Any]:
    """构造快照 context 的新增免费字段；拿不到的字段为 None。"""
    ticker = (ticker or "").upper()
    today = as_of or datetime.date.today().isoformat()
    if allow_network:
        _refresh_cache(data_root, datetime.date.today().isoformat(), list(CONTEXT_SYMBOLS.keys()))
    spy = _last_value_ret(_series("SPY", data_root, as_of))
    qqq = _last_value_ret(_series("QQQ", data_root, as_of))
    tk = _last_value_ret(_series(ticker, data_root, as_of))
    sector_etf = SECTOR_MAP.get(ticker, "SPY")
    if sector_etf in ("SPY", "QQQ", "IWM") and ticker == sector_etf:
        sec = tk
    else:
        sec = _last_value_ret(_series(sector_etf, data_root, as_of))
    rel_pp = None
    if tk["ret_1d"] is not None and sec["ret_1d"] is not None:
        rel_pp = (tk["ret_1d"] - sec["ret_1d"]) * 100.0
    sector_relative = None
    if rel_pp is not None:
        if rel_pp >= 0.5:
            sector_relative = "STRONG"
        elif rel_pp <= -0.5:
            sector_relative = "WEAK"
        else:
            sector_relative = "NEUTRAL"

    vix = _last_value_ret(_series("^VIX", data_root, as_of))
    if vix["value"] is None:
        # 兜底：本地 VIX 历史（1990 起，最新到最新收盘日）
        vrows = _read_series(Path(data_root) / "data" / "vix_history" / "VIX.csv")
        if as_of:
            vrows = [r for r in vrows if r[0] <= as_of]
        vix = _last_value_ret(vrows)
    vix9d = _last_value_ret(_series("^VIX9D", data_root, as_of))
    vix3m = _last_value_ret(_series("^VIX3M", data_root, as_of))
    vix6m = _last_value_ret(_series("^VIX6M", data_root, as_of))
    vvix = _last_value_ret(_series("^VVIX", data_root, as_of))
    skew = _last_value_ret(_series("^SKEW", data_root, as_of))
    tnx = _last_value_ret(_series("^TNX", data_root, as_of))
    fvx = _last_value_ret(_series("^FVX", data_root, as_of))
    irx = _last_value_ret(_series("^IRX", data_root, as_of))
    dxy = _last_value_ret(_series("DX-Y.NYB", data_root, as_of))

    vix_term_ratio = None
    vix_term_structure = None
    if vix["value"] and vix3m["value"]:
        vix_term_ratio = vix["value"] / vix3m["value"]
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
        "vvix": _r(vvix["value"], 3),
        "skew_index": _r(skew["value"], 3),
        "us10y": _r(tnx["value"], 3),
        "us5y": _r(fvx["value"], 3),
        "us3m": _r(irx["value"], 3),
        "dxy": _r(dxy["value"], 3),
        "dxy_return_1d": _r(dxy["ret_1d"]),
        "context_as_of": spy["date"] or tk["date"],
        "context_source": "data_closes+free_eod_cache",
    }
