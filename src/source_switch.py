# -*- coding: utf-8 -*-
"""数据源切换状态机 + 对比基准分档（2026-12-08 引入）。

解决的问题：
  1) CBOE 某个标的的期权链文档停止更新（时间戳冻结），但行情仍实时 →
     抓取层若不看时间戳，会把 12 天前的链当成今天的链推送。
  2) 换源后，ΔOI（当前 OI − 上次快照 OI）可能变成"跨源 + 跨多日"的混合差值，
     不是日环比，不能当资金流使用。
  3) 同一交易日内重复写入快照会让基线等于当天的数据，ΔOI 恒为 0（假"无变动"）。

纪律：
  - 数据源：只要 CBOE 文档新鲜就用 CBOE（希腊字母完整）；冻结则降级 yfinance。
    **绝不使用判定为冻结的数据**，宁可降级。
  - 基准：ΔOI 只在"同源 + 隔 1 个交易日"时视为高置信度。
    跨源但隔 1 个交易日 → 低置信度（实测 SPY 远期约 3.6% 合约噪声）。
    间隔 >1 个交易日 / 同交易日重复 / 恢复首日 → ΔOI 置 N/A，并把当天设为新基准日。
  - 缺口不回填、不插值：缺失的交易日在链条上永久留成缺口。
  - 源切换粘性：CBOE 恢复后，需连续两次运行都读到新鲜文档，才认它是有效基线；
    恢复后的第一次运行按"基准重建日"处理，不出增量。
"""

from __future__ import annotations

import datetime
import json
import os

STATE_FILE = os.path.join("state", "source_switch.json")

# 置信度标签（进快照/报告，供下游区分"能当资金流用"与"只能当参考"）
CONF_HIGH = "HIGH"
CONF_LOW = "LOW"
CONF_NONE = "NONE"


def _state_path(root) -> str:
    return os.path.join(str(root), STATE_FILE)


def load_state(root) -> dict:
    path = _state_path(root)
    if not os.path.exists(path):
        return {"tickers": {}}
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        if not isinstance(data, dict) or "tickers" not in data:
            return {"tickers": {}}
        return data
    except Exception:
        return {"tickers": {}}


def save_state(root, state: dict) -> None:
    path = _state_path(root)
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(state, f, ensure_ascii=False, indent=1, default=str)
    except Exception as e:  # noqa: BLE001
        print(f"[警告] 数据源状态写入失败（不影响报告）: {e}")


def record_probe(root, ticker: str, cboe_fresh: bool, today: str,
                 reason: str = "") -> dict:
    """记录一次新鲜度探测，返回该标的当前状态。

    fresh_streak：连续读到新鲜的次数。
    just_recovered：**本次**是否发生了"上一次确实是冻结、这一次变新鲜"的真实恢复。
    全新状态（第一次见到这个标的、或状态文件被清空）不算恢复——否则每个标的都会
    被误判成"刚恢复"，全链 ΔOI 集体变 N/A（2026-12-08 首日上线的真实事故）。
    """
    state = load_state(root)
    entry = state["tickers"].get(ticker.upper())
    prev_fresh = (entry or {}).get("cboe_fresh")
    t = state["tickers"].setdefault(ticker.upper(), {})
    just_recovered = bool(cboe_fresh and prev_fresh is False)
    if cboe_fresh:
        t["fresh_streak"] = int(t.get("fresh_streak") or 0) + 1
    else:
        t["fresh_streak"] = 0
    t["last_probe_date"] = today
    t["cboe_fresh"] = bool(cboe_fresh)
    t["just_recovered"] = just_recovered
    if reason:
        t["stale_reason"] = reason
    elif cboe_fresh:
        t.pop("stale_reason", None)
    save_state(root, state)
    return t


def classify_baseline(prev_meta, today: str, today_source: str,
                      fresh_streak: int = 99, min_fresh_runs: int = 2,
                      just_recovered: bool = False) -> dict:
    """判定 ΔOI 的口径。返回 {policy, gap_days, confidence, note}。

    policy 取值：
      same_source   同源 + 隔 1 个交易日  → 可当资金流用（HIGH）
      cross_source  跨源 + 隔 1 个交易日  → 只能当参考（LOW）
      recovery      CBOE 恢复首日（新鲜次数不足）→ N/A + 重建基准
      gap           间隔 >1 个交易日（中间有缺口）→ N/A + 重建基准
      same_day      同一交易日重复对比（基线被覆盖）→ N/A
      no_baseline   没有可用基线 → N/A
    """
    if not prev_meta or not prev_meta.get("date"):
        return {
            "policy": "no_baseline", "gap_days": None, "confidence": CONF_NONE,
            "note": "无上一次快照，ΔOI 不计算",
        }

    prev_date = str(prev_meta.get("date"))[:10]
    prev_source = (prev_meta.get("data_source") or "").lower() or "cboe"
    cur_source = (today_source or "").lower() or "cboe"
    gap = trading_gap(prev_date, today)

    if gap <= 0:
        if prev_date == str(today)[:10]:
            return {
                "policy": "same_day", "gap_days": 0, "confidence": CONF_NONE,
                "note": f"基线是同一交易日（{prev_date}）写入的，重复对比无意义，ΔOI 不计算",
            }
        # 日期不同但交易日差为 0 → 今天不是交易日（周末/假日）。不能说成"同一交易日"。
        return {
            "policy": "non_trading_day", "gap_days": 0, "confidence": CONF_NONE,
            "note": (f"今天是 {today}，基线为 {prev_date}，两者之间没有交易日（今日非交易日），"
                     f"ΔOI 不计算"),
        }

    if gap > 1:
        return {
            "policy": "gap", "gap_days": gap, "confidence": CONF_NONE,
            "note": (f"上次可用快照为 {prev_date}，中间缺 {gap - 1} 个交易日；"
                     f"ΔOI 是 {gap} 天累计值而非日环比，不出数"),
        }

    if prev_source != cur_source:
        return {
            "policy": "cross_source", "gap_days": 1, "confidence": CONF_LOW,
            "note": (f"跨源衔接（{prev_source.upper()} → {cur_source.upper()}，隔 1 个交易日）："
                     f"口径同源但含少量合约噪声，仅作参考"),
        }

    if just_recovered and cur_source == "cboe" and fresh_streak < max(1, int(min_fresh_runs)):
        return {
            "policy": "recovery", "gap_days": 1, "confidence": CONF_NONE,
            "note": "CBOE 冻结后恢复首日，基线重建中，ΔOI 不计算",
        }

    return {
        "policy": "same_source", "gap_days": 1, "confidence": CONF_HIGH,
        "note": "同源、隔 1 个交易日",
    }


def trading_gap(a_date: str, b_date: str) -> int:
    """两个日期之间的工作日数（不含 a、含 b 的方向与报告口径一致）。"""
    try:
        a = datetime.date.fromisoformat(str(a_date)[:10])
        b = datetime.date.fromisoformat(str(b_date)[:10])
    except (TypeError, ValueError):
        return 0
    if b <= a:
        return 0
    n = 0
    d = a
    while d < b:
        d += datetime.timedelta(days=1)
        if d.weekday() < 5:
            n += 1
    return n


def source_label(source) -> str:
    """报告展示用的来源名：CBOE / YAHOO。"""
    s = str(source or "").lower()
    if s.startswith("yf") or s.startswith("yahoo"):
        return "YAHOO"
    if s.startswith("cboe"):
        return "CBOE"
    return str(source or "?").upper()


def ticker_tag(ticker: str, source) -> str:
    """ticker 标签：PLTR---YAHOO。"""
    return f"{ticker}---{source_label(source)}"


# 快照读取兼容：旧快照没有 data_source 字段时，默认按 CBOE 处理
def normalize_meta(meta) -> dict:
    if not isinstance(meta, dict):
        return {}
    out = dict(meta)
    if not out.get("data_source"):
        out["data_source"] = "cboe"
    return out
