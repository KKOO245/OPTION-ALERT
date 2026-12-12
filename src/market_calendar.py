# -*- coding: utf-8 -*-
"""美股交易日历（NYSE 休市日）。

用途：给报告/简报加"非交易日不发"的硬闸。
背景（2026-12-12）：GitHub 定时调度会把错过的运行推迟补派，周六 10:23（美东）补派的一次
每日简报落进了"早报窗口"，于是周末也推送了。工作流侧的时间检查只看小时、不看星期，
脚本侧也没有任何交易日判断——两层都没有这道闸。

数据来源与验证：
  - 2026 年的 9 个休市日已用仓库内 `data/closes/SPY.csv` 反查交叉验证
    （该范围内工作日但无收盘价的日期，与本表完全一致）；
  - 2026-12-25 与 2027 全年未用收盘数据验证（closes 只到 2026-12-07），按 NYSE 官方日历填写。
  - 半日市（如感恩节次日）算交易日，只是提前收盘，不影响本闸门的用途。
"""

from __future__ import annotations

import datetime

US_MARKET_HOLIDAYS = frozenset({
    # 2026（已用 data/closes/SPY.csv 验证到 2026-12-07）
    "2026-01-01",  # 元旦
    "2026-01-19",  # 马丁·路德·金日
    "2026-02-16",  # 总统日
    "2026-04-03",  # 耶稣受难日
    "2026-05-25",  # 阵亡将士纪念日
    "2026-06-19",  # 六月节
    "2026-07-03",  # 独立日（7/4 为周六，前移到周五）
    "2026-09-07",  # 劳动节
    "2026-11-26",  # 感恩节
    "2026-12-25",  # 圣诞节（closes 未覆盖该日，按官方日历）
    # 2027（按 NYSE 官方日历，未用本地数据验证）
    "2027-01-01",
    "2027-01-18",
    "2027-02-15",
    "2027-03-26",
    "2027-05-31",
    "2027-06-18",  # 6/19 为周六，前移到周五
    "2027-07-05",  # 7/4 为周日，后移到周一
    "2027-09-06",
    "2027-11-25",
    "2027-12-24",  # 12/25 为周六，前移到周五
})


def _as_date(d=None) -> datetime.date:
    if d is None:
        return datetime.date.today()
    if isinstance(d, datetime.datetime):
        return d.date()
    if isinstance(d, datetime.date):
        return d
    return datetime.date.fromisoformat(str(d)[:10])


def is_trading_day(d=None, holidays=None) -> bool:
    """是否美股交易日：周一到周五，且不在休市日表内。

    未列入表的年份回退为"只看周末"（宁可放行，也不因缺数据把正常交易日挡掉）。
    """
    day = _as_date(d)
    if day.weekday() >= 5:
        return False
    table = US_MARKET_HOLIDAYS if holidays is None else holidays
    return day.isoformat() not in table


def trading_day_reason(d=None, holidays=None) -> str:
    """给日志/报告用的中文原因：周末 / 节假日 / 交易日。"""
    day = _as_date(d)
    if day.weekday() >= 5:
        return f"{day.isoformat()} 是{'周六' if day.weekday() == 5 else '周日'}，非交易日"
    table = US_MARKET_HOLIDAYS if holidays is None else holidays
    if day.isoformat() in table:
        return f"{day.isoformat()} 是美股休市日"
    return f"{day.isoformat()} 是交易日"
