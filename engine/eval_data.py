# -*- coding: utf-8 -*-
"""Outcome 评价数据装载：以 data/closes 的真实日收盘为唯一价格口径。

背景（2026-12-28 修复）：
  - 此前 `main.py evaluate` 用 analytics CSV 的 date 列拼收盘价，而 analytics 的
    date 是 UTC 日期（晚报快照跨 UTC 零点会记到次日），导致评价价格整体滞后约 1 个
    交易日（SPY 2026-12-09 取到 12-08 的收盘）。Setup A 的 52.6% 命中率因此含前视偏差，
    按真实收盘重算只有约 43.9%。
  - 此前 `evaluate` 不传 --rv / --path，导致 B1/B2/C 全部 EXPIRED（缺 rv/路径序列）。
  - 此前不传交易日历，窗口按周一至周五推进，不认美股休市日。

本模块只读 data/closes/*.csv，不写任何文件：
  - closes_from_csv：读单文件 {date, close}
  - rv_rows_from_closes：由收盘价计算 rv5d / rv20d（对数收益滚动样本 std × √252，ddof=1）
  - trading_calendar_from_closes：以 SPY 收盘日期作为交易日历（缺 SPY 时退 QQQ）
"""

from __future__ import annotations

import csv
import math
import os
from pathlib import Path
from typing import Any, Dict, List, Optional

RV_ANNUALIZE = math.sqrt(252.0)


def _num(v: Any) -> Optional[float]:
    try:
        x = float(v)
    except (TypeError, ValueError):
        return None
    return x if math.isfinite(x) else None


def closes_from_csv(path: str | os.PathLike) -> List[Dict[str, Any]]:
    """读取 closes CSV（date, close），返回按日期升序的 [{date, close}]。"""
    if not path or not os.path.exists(path):
        return []
    by_date: Dict[str, float] = {}
    with open(path, encoding="utf-8-sig", newline="") as f:
        for raw in csv.DictReader(f):
            d = str(raw.get("date") or "").strip()[:10]
            c = _num(raw.get("close"))
            if d and c is not None and c > 0:
                by_date[d] = c
    return [{"date": d, "close": by_date[d]} for d in sorted(by_date)]


def closes_path(data_root: str | os.PathLike, ticker: str) -> Path:
    root = Path(data_root)
    return root / "data" / "closes" / f"{ticker.upper()}.csv"


def closes_for_ticker(data_root: str | os.PathLike, ticker: str) -> List[Dict[str, Any]]:
    return closes_from_csv(closes_path(data_root, ticker))


def rv_rows_from_closes(
    closes: List[Dict[str, Any]], short: int = 5, long: int = 20
) -> List[Dict[str, Any]]:
    """由收盘价序列生成 [{date, rv5d, rv20d}]（只在两个窗口都可用时输出该日）。"""
    if short < 2 or long < 2:
        raise ValueError("rolling window must be >= 2")
    logrets: List[Optional[float]] = []
    for i in range(1, len(closes)):
        c0 = float(closes[i - 1]["close"])
        c1 = float(closes[i]["close"])
        logrets.append(math.log(c1 / c0) if (c0 > 0 and c1 > 0) else None)

    def _std(idx: int, win: int) -> Optional[float]:
        start = idx - win
        if start < 0:
            return None
        seg = logrets[start:idx]
        if len(seg) != win or any(v is None for v in seg):
            return None
        vals = [float(v) for v in seg]  # type: ignore[arg-type]
        mean = sum(vals) / win
        var = sum((v - mean) ** 2 for v in vals) / (win - 1)
        if var <= 0:
            return None
        return math.sqrt(var) * RV_ANNUALIZE

    out: List[Dict[str, Any]] = []
    for i, r in enumerate(closes):
        rv_s = _std(i, short)
        rv_l = _std(i, long)
        if rv_s is not None and rv_l is not None:
            out.append({"date": r["date"], "rv5d": rv_s, "rv20d": rv_l})
    return out


def trading_calendar_from_closes(
    data_root: str | os.PathLike, preferred: tuple = ("SPY", "QQQ")
) -> List[str]:
    """以基准 ETF 的收盘日期作为交易日历；都没有数据时返回空列表。"""
    for t in preferred:
        rows = closes_for_ticker(data_root, t)
        if len(rows) >= 2:
            return [r["date"] for r in rows]
    # 兜底：任意一个有数据的 closes 文件的日期并集
    root = Path(data_root) / "data" / "closes"
    days = set()
    if root.exists():
        for p in sorted(root.glob("*.csv")):
            days.update(r["date"] for r in closes_from_csv(p))
    return sorted(days)
