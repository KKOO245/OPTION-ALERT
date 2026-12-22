# 期权晚报 2026-12-22（快照 16:40 ET）

📊 市场环境

SPY $728.70 ｜ QQQ $669.19
VIX 17.35 ↑2.1%（5D -31.7%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 44.1（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-22 21:40） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-23 08:30　【高】Personal Spending MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】PCE 物价 Price Index MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】Personal Income MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.7
- 周三 12-23 08:30　【高】GDP 增速 Rate QoQ Final　预测 4.3 ｜ 实际 待公布 ｜ 前值 2.2
- 周三 12-23 08:30　【高】耐用品订单 Orders MoM　预测 -0.6 ｜ 实际 待公布 ｜ 前值 0.2

🔍 重点速览
🔴 **事件差分**: 12-24（2D）ATM IV 108.4% vs 12-31 92.5%（差 +15.9pp），覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-24 60C ΔOI +1,990（距现价 -2.5%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## MSTR---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
MSTR: 今开 58.13 → 收盘 61.51（+5.8%） ｜ 今日高 61.76 ｜ 低 57.11 ｜ 昨收 57.98 → 收盘 61.51（+6.1%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-29，窗口结束前不做对错判定）

Options: P/C成交量 0.39 | OI比 0.63 | ATM IV 108.4% | Skew -4.5pp | Term 0.87 | ExpMove ±6.3%（近端） | Rank 83%
量化视角： IV 历史高位（Rank 83%，期权偏贵）｜期限结构倒挂（Term 0.87，近月 IV 高于远月）｜Put 保护异常便宜（Skew -4.5pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.63）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.39×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.63×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-24（2D）±6.3% ｜ 12-31（9D）±11.4% ｜ 01-08（17D）±7.6% ｜ 01-15（24D）±19.7%
   ⇒ IV–VIX Spread: +91.1pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 47,184,382 | GEX Change vs 上次快照 10,356,917 | Flip: Primary Flip: 55.67（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 536 / LOW 208 / INVALID 248
结构观察区: Primary Flip 55.67（全链重定价，覆盖 100%）
Call Wall 60（弱结构｜现价高于该位 2.5%）
最近结构参考: Call Wall 60（现价高于该位 2.5%）
量化视角： 正 Gamma（4718万，无历史分位）｜正 Gamma 增强（+1036万）｜现价位于 Flip 上方 10.50%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 56（MaxPain，仅结算参考） / 60（Call Wall，弱结构）。
• Gamma 区域：切换参考 56（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-24 63.5C — Vol 2,487 | 最新价 $0.46 | OI 13629→24018 (ΔOI +10389张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增10389张（+76.2% vs前日OI），连续性待观察（方向未知）
12-24 60.0C — Vol 7,531 | 最新价 $1.27 | OI 19659→29948 (ΔOI +10289张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增10289张（+52.3% vs前日OI），连续性待观察（方向未知）
12-31 30.0P — Vol 249 | 最新价 $0.04 | OI 30→8536 (ΔOI +8506张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8506张（+28353.3% vs前日OI），连续性待观察（方向未知）
12-24 61.5C — Vol 668 | 最新价 $0.82 | OI 234→6389 (ΔOI +6155张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6155张（+2630.3% vs前日OI），连续性待观察（方向未知）
12-24 50.0P — Vol 3,358 | 最新价 $0.23 | OI 11507→17626 (ΔOI +6119张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6119张（+53.2% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 41,458 张（Put 14,625 / Call 26,833），跨 2 个期限｜远端彩票/名义（2 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +16.1k / P +6.4k ｜ Activity HIGH ｜ 2D
12-31  C +11.8k / P +29.3k ｜ Activity HIGH ｜ 9D
01-08  C +1.4k / P +2.6k ｜ Activity HIGH ｜ 17D
01-15  C +3.8k / P +8.8k ｜ Activity HIGH ｜ 24D

📆 12-24 Forward Structure
存量OI: C 224.1k / P 140.9k，今日变化ΔOI: C +16.1k / P +6.4k，平值价格ATM: C $1.95 / P $1.91 ｜ ATM IV 108.4%，净 delta 敞口 810k shares
Top ΔOI: C 67 +2,072 ｜ C 60 +1,990
仓位参考: Max Pain 56 ｜ Call Wall 60（-2.5%，弱）（OI 31.9k） ｜ Put Wall 57（-7.3%，弱）（OI 8.0k）
量化解读： 存量 Call 重｜ATM IV 108.4%｜历史 Rank 83%（近端代理）｜IV/RV 1.20×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 810,235 股

📆 12-31 Forward Structure
存量OI: C 48.4k / P 118.7k，今日变化ΔOI: C +11.8k / P +29.3k，平值价格ATM: C $3.55 / P $3.49 ｜ ATM IV 92.5%，净 delta 敞口 -162k shares
Top ΔOI: P 53 +11,161 ｜ P 58 +8,746 ｜ C 65 +5,898
仓位参考: Max Pain 65 ｜ Call Wall 65（+5.7%）（OI 10.4k） ｜ Put Wall 58（-5.7%，弱）（OI 9.4k）
量化解读： 存量 Put 重｜ATM IV 92.5%｜历史 Rank 83%（近端代理）｜IV/RV 1.03×（近似）｜净 delta 敞口 负 161,885 股

📆 01-08 Forward Structure
存量OI: C 19.5k / P 39.3k，今日变化ΔOI: C +1.4k / P +2.6k，平值价格ATM: C $4.65 / P $0.00 ｜ ATM IV 94.2%，净 delta 敞口 33k shares
Top ΔOI: P 50 +741 ｜ C 60 +380
仓位参考: Max Pain 65 ｜ Call Wall 65（+5.7%）（OI 6.1k） ｜ Put Wall 60（-2.5%，弱）（OI 2.0k）
量化解读： 存量 Put 重｜ATM IV 94.2%｜历史 Rank 83%（近端代理）｜IV/RV 1.05×（近似）｜净 delta 敞口 正 32,998 股

📆 01-15 Forward Structure
存量OI: C 451.8k / P 240.0k，今日变化ΔOI: C +3.8k / P +8.8k，平值价格ATM: C $6.10 / P $6.00 ｜ ATM IV 95.5%，净 delta 敞口 33k shares
Top ΔOI: P 35 +2,428 ｜ P 50 +1,574 ｜ P 65 +1,078
仓位参考: Max Pain 80 ｜ Call Wall 60（-2.5%，弱）（OI 8.9k） ｜ Put Wall 60（-2.5%，弱）（OI 10.6k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 95.5%｜历史 Rank 83%（近端代理）｜IV/RV 1.06×（近似）｜净 delta 敞口 正 32,675 股

📅 事件差分（观察，非因果）: 12-24（2D）ATM IV 108.4% vs 12-31 92.5%（差 +15.9pp）——覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-22/MSTR_evening.json