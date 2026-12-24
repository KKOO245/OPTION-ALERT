# 期权晨报 2026-12-23（快照 10:21 ET）

📊 市场环境

SPY $734.46 ｜ QQQ $677.26
VIX 16.75 ↓1.5%（5D -34.1%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 48.7（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-23 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-23 08:30　【高】Personal Spending MoM　预测 0.3 ｜ 实际 0.4 ｜ 前值 0.2　✅ 今日已公布
- 周三 12-23 08:30　【高】PCE 物价 Price Index MoM　预测 0.2 ｜ 实际 0.2 ｜ 前值 0.3　✅ 今日已公布
- 周三 12-23 08:30　【高】Personal Income MoM　预测 0.3 ｜ 实际 0.3 ｜ 前值 0.8　✅ 今日已公布
- 周三 12-23 08:30　【高】GDP 增速 Rate QoQ Final　预测 4.3 ｜ 实际 4.3 ｜ 前值 2.2　✅ 今日已公布
- 周三 12-23 08:30　【高】耐用品订单 Orders MoM　预测 -0.6 ｜ 实际 -1.6 ｜ 前值 0.2　✅ 今日已公布

🔍 重点速览
🔴 **事件差分**: 12-24（1D）ATM IV 61.5% vs 12-28 34.0%（差 +27.5pp），覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-24 37P ΔOI +930（距现价 +0.1%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SLV---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SLV  昨收 37.42 → 今开 36.74（-1.8%） | 较昨收变动（含盘初走势） ｜ 今日高 37.15 ｜ 低 36.74

Options: P/C成交量 0.32 | OI比 0.49 | ATM IV 42.4% | Skew -2.6pp | Term 1.02 | ExpMove ±0.0%（近端） | Rank 66%
量化视角： IV 中性（Rank 66%）｜期限结构正常（Term 1.02）｜Put 保护异常便宜（Skew -2.6pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.49）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.32×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.49×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-24（1D）±0.0% ｜ 12-28（5D）±3.3% ｜ 12-30（7D）±4.5% ｜ 12-31（8D）±0.0%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 17,332,252 | GEX Change vs 上次快照 10,391,890 | Flip: Primary Flip: 36.56（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 94%（带内） ｜ IV 有效性: VALID 682 / LOW 349 / INVALID 901
结构观察区: Primary Flip 36.56（全链重定价，覆盖 94%）
Put Wall 35（弱结构｜现价高于该位 5.6%）
最近结构参考: Flip 37（现价高于该位 1.1%）
量化视角： 正 Gamma（1733万，无历史分位）｜正 Gamma 增强（+1039万）｜现价位于 Flip 上方 1.13%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 35（Put Wall，弱结构）；上方 38（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 37（全链重定价，覆盖 94%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 37.0C — Vol 9,022 | 最新价 $2.00 | OI 2833→9965 (ΔOI +7132张) | ΔOI/Volume 79.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7132张（+251.8% vs前日OI），连续性待观察（方向未知）
01-22 42.0C — Vol 5,766 | 最新价 $0.54 | OI 865→6271 (ΔOI +5406张) | ΔOI/Volume 93.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5406张（+625.0% vs前日OI），连续性待观察（方向未知）
01-22 44.0C — Vol 5,560 | 最新价 $0.33 | OI 679→5920 (ΔOI +5241张) | ΔOI/Volume 94.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5241张（+771.9% vs前日OI），连续性待观察（方向未知）
12-23 38.0C — Vol 11,746 | 最新价 $0.18 | OI 1646→6708 (ΔOI +5062张) | ΔOI/Volume 43.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5062张（+307.5% vs前日OI），连续性待观察（方向未知）
01-15 71.5C — Vol 2,773 | 最新价 $0.01 | OI 801→3514 (ΔOI +2713张) | ΔOI/Volume 97.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2713张（+338.7% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 25,554 张（Put 0 / Call 25,554），跨 3 个期限——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 30.8k / P 15.1k，今日成交量: C 6.9k / P 2.2k，平值价格ATM: C $0.13 / P $0.21 ｜ ATM IV 42.4%，预期波动 ±0.9%，Max Pain 38
Top ΔOI: C 38 +5,062 ｜ C 37 +1,599 ｜ C 41 +957

📆 Forward Expiration Structure

12-24  C +3.3k / P +1.2k ｜ Activity HIGH ｜ 1D
12-28  C +1.2k / P +0.6k ｜ Activity MEDIUM △ ｜ 5D
12-30  C +0.4k / P +0.9k ｜ Activity HIGH ｜ 7D
12-31  C +4.4k / P -6.3k ｜ Activity MEDIUM △ ｜ 8D

📆 12-24 Forward Structure
存量OI: C 68.6k / P 29.0k，今日变化ΔOI: C +3.3k / P +1.2k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 61.5%，净 delta 敞口 25k shares
Top ΔOI: P 37 +930 ｜ C 38 +810 ｜ C 37 +627
仓位参考: Max Pain 38 ｜ Call Wall 40（+8.2%，弱）（OI 10.5k） ｜ Put Wall 35（-5.3%）（OI 7.3k）
量化解读： 存量 Call 重｜ATM IV 61.5%｜历史 Rank 66%（近端代理）｜IV/RV 1.47×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 24,717 股

12-28（MEDIUM △）Top ΔOI: 35P +215 ｜ 39C +162
12-28（MEDIUM △）仓位参考: Max Pain 38 ｜ Call Wall 40（+8.2%，弱）（OI 1.7k） ｜ Put Wall 37（+0.1%）（OI 5.0k）

📆 12-30 Forward Structure
存量OI: C 3.0k / P 2.6k，今日变化ΔOI: C +0.4k / P +0.9k，平值价格ATM: C $0.83 / P $0.85 ｜ ATM IV 40.7%，净 delta 敞口 -6k shares
Top ΔOI: P 35 +217 ｜ C 40 +111
仓位参考: Max Pain 38 ｜ Call Wall 40（+8.2%）（OI 1.0k） ｜ Put Wall 35（-5.3%，弱）（OI 0.3k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 40.7%｜历史 Rank 66%（近端代理）｜IV/RV 0.98×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 6,023 股

12-31（MEDIUM △）Top ΔOI: 50P -6,292 ｜ 49P -1,372
12-31（MEDIUM △）仓位参考: Max Pain 40 ｜ Call Wall 40（+8.2%，弱）（OI 7.1k） ｜ Put Wall 35（-5.3%，弱）（OI 5.3k）

📅 事件差分（观察，非因果）: 12-24（1D）ATM IV 61.5% vs 12-28 34.0%（差 +27.5pp）——覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-23/SLV_morning.json