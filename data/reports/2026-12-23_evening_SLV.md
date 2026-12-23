# 期权晚报 2026-12-23（快照 16:40 ET）

📊 市场环境

SPY $734.44 ｜ QQQ $677.26
VIX 15.68 ↓7.8%（5D -38.3%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 48.7（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-23 21:40） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-23 08:30　【高】Personal Spending MoM　预测 0.3 ｜ 实际 0.4 ｜ 前值 0.2　✅ 今日已公布
- 周三 12-23 08:30　【高】PCE 物价 Price Index MoM　预测 0.2 ｜ 实际 0.2 ｜ 前值 0.3　✅ 今日已公布
- 周三 12-23 08:30　【高】Personal Income MoM　预测 0.3 ｜ 实际 0.3 ｜ 前值 0.8　✅ 今日已公布
- 周三 12-23 08:30　【高】GDP 增速 Rate QoQ Final　预测 4.3 ｜ 实际 4.3 ｜ 前值 2.2　✅ 今日已公布
- 周三 12-23 08:30　【高】耐用品订单 Orders MoM　预测 -0.6 ｜ 实际 -1.6 ｜ 前值 0.2　✅ 今日已公布

🔍 重点速览
🔴 **事件差分**: 12-24（1D）ATM IV 55.6% vs 12-28 33.6%（差 +22.1pp），覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-24 37P ΔOI +930（距现价 -2.3%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SLV---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SLV: 今开 36.74 → 收盘 37.86（+3.0%） ｜ 今日高 37.89 ｜ 低 36.74 ｜ 昨收 37.42 → 收盘 37.86（+1.2%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.33 | OI比 0.49 | ATM IV 49.1% | Skew 118.1pp | Term 0.87 | ExpMove ±0.0%（近端） | Rank 78%
量化视角： IV 历史高位（Rank 78%，期权偏贵）｜期限结构倒挂（Term 0.87，近月 IV 高于远月）｜保护溢价显著（Skew 118.1pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.49）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.33×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.49×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-24（1D）±0.0% ｜ 12-28（5D）±3.1% ｜ 12-30（7D）±4.5% ｜ 12-31（8D）±0.0%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 47,562,761 | GEX Change vs 上次快照 30,230,509 | Flip: Primary Flip: 36.66（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 94%（带内） ｜ IV 有效性: VALID 729 / LOW 325 / INVALID 878
结构观察区: Primary Flip 36.66（全链重定价，覆盖 94%）
Put Wall 35（弱结构｜现价高于该位 8.2%）
最近结构参考: Flip 37（现价高于该位 3.3%）
量化视角： 正 Gamma（4756万，无历史分位）｜正 Gamma 增强（+3023万）｜现价位于 Flip 上方 3.28%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 35（Put Wall，弱结构） / 38（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 37（全链重定价，覆盖 94%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 43.0C — Vol 163 | 最新价 $0.06 | OI 4013→13685 (ΔOI +9672张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9672张（+241.0% vs前日OI），连续性待观察（方向未知）
12-28 37.0P — Vol 214 | 最新价 $0.57 | OI 86→4960 (ΔOI +4874张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4874张（+5667.4% vs前日OI），连续性待观察（方向未知）
01-15 30.0P — Vol 125 | 最新价 $0.13 | OI 25905→29031 (ΔOI +3126张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增3126张（+12.1% vs前日OI），值得跟踪（方向未知）
12-24 40.0C — Vol 2,846 | 最新价 $0.02 | OI 7587→10486 (ΔOI +2899张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2899张（+38.2% vs前日OI），连续性待观察（方向未知）
量化视角： 4 个事件合计 ΔOI ≈ 20,571 张（Put 8,000 / Call 12,571），跨 4 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +3.3k / P +1.2k ｜ Activity MEDIUM △ ｜ 1D
12-28  C +1.2k / P +0.6k ｜ Activity HIGH ｜ 5D
12-30  C +0.4k / P +0.9k ｜ Activity HIGH ｜ 7D
12-31  C +4.4k / P -6.3k ｜ Activity HIGH ｜ 8D

📆 12-24 Forward Structure
存量OI: C 68.6k / P 29.0k，今日变化ΔOI: C +3.3k / P +1.2k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 55.6%，净 delta 敞口 135k shares
Top ΔOI: P 37 +930 ｜ C 38 +810 ｜ C 37 +627
仓位参考: Max Pain 38 ｜ Call Wall 40（+5.7%，弱）（OI 10.5k） ｜ Put Wall 35（-7.6%）（OI 7.3k）
量化解读： 存量 Call 重｜ATM IV 55.6%｜历史 Rank 78%（近端代理）｜IV/RV 1.33×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 135,062 股

📆 12-28 Forward Structure
存量OI: C 10.8k / P 9.2k，今日变化ΔOI: C +1.2k / P +0.6k，平值价格ATM: C $0.54 / P $0.65 ｜ ATM IV 33.6%，净 delta 敞口 10k shares
Top ΔOI: C 41 +421 ｜ P 35 +215 ｜ C 39 +162
仓位参考: Max Pain 38 ｜ Call Wall 40（+5.7%，弱）（OI 1.7k） ｜ Put Wall 37（-2.3%）（OI 5.0k）
量化解读： 存量两侧均衡｜ATM IV 33.6%｜历史 Rank 78%（近端代理）｜IV/RV 0.81×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 9,870 股

📆 12-30 Forward Structure
存量OI: C 3.0k / P 2.6k，今日变化ΔOI: C +0.4k / P +0.9k，平值价格ATM: C $0.79 / P $0.90 ｜ ATM IV 40.3%，净 delta 敞口 4k shares
Top ΔOI: P 35 +217 ｜ C 40 +111
仓位参考: Max Pain 38 ｜ Call Wall 40（+5.7%）（OI 1.0k） ｜ Put Wall 35（-7.6%，弱）（OI 0.3k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 40.3%｜历史 Rank 78%（近端代理）｜IV/RV 0.97×（近似）｜净 delta 敞口 正 3,975 股

📆 12-31 Forward Structure
存量OI: C 356.0k / P 53.9k，今日变化ΔOI: C +4.4k / P -6.3k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 0.0%，净 delta 敞口 948k shares
Top ΔOI: P 50 -6,292 ｜ P 49 -1,372
仓位参考: Max Pain 40 ｜ Call Wall 40（+5.7%，弱）（OI 7.1k） ｜ Put Wall 35（-7.6%，弱）（OI 5.3k）
量化解读： 存量 Call 重｜净 delta 敞口 正 947,659 股

📅 事件差分（观察，非因果）: 12-24（1D）ATM IV 55.6% vs 12-28 33.6%（差 +22.1pp）——覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-23/SLV_evening.json