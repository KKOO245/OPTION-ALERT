# 期权晚报 2026-12-21（快照 21:35 ET）

📊 市场环境

SPY $731.48 ｜ QQQ $677.99
VIX 17.00 ↓2.2%（5D -30.9%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 40.1（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-22 01:04） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-23 08:30　【高】Personal Spending MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】PCE 物价 Price Index MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】Personal Income MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.7
- 周三 12-23 08:30　【高】GDP 增速 Rate QoQ Final　预测 4.3 ｜ 实际 待公布 ｜ 前值 2.2
- 周三 12-23 08:30　【高】耐用品订单 Orders MoM　预测 -0.6 ｜ 实际 待公布 ｜ 前值 0.2

🔍 重点速览
🔴 **事件差分**: 12-23（2D）ATM IV 45.8% vs 12-24 19.4%（差 +26.4pp），覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-23 155C ΔOI +903（距现价 +2.1%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SPCX---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SPCX: 今开 154.90 → 收盘 151.77（-2.0%） ｜ 今日高 156.76 ｜ 低 150.83 ｜ 昨收 154.00 → 收盘 151.77（-1.4%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.55 | OI比 1.23 | ATM IV 45.8% | Skew 1.9pp | Term 1.26 | ExpMove ±2.8%（近端） | Rank 13%
量化视角： IV 历史低位（Rank 13%，期权偏便宜）｜期限结构正常偏陡（Term 1.26）｜保护溢价薄（Skew 1.9pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.55×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 1.23×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 12-23（2D）±2.8% ｜ 12-24（3D）±0.6% ｜ 12-28（7D）±3.8% ｜ 12-30（9D）±4.7%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 118,273,582 | GEX Change vs 上次快照 -34,115,439 | Flip: Primary Flip: 143.33（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 567 / LOW 215 / INVALID 1462
结构观察区: Primary Flip 143.33（全链重定价，覆盖 100%）
Call Wall 155（弱结构｜现价低于该位 2.1%）
最近结构参考: Call Wall 155（现价低于该位 2.1%）
量化视角： 正 Gamma（1.18亿，无历史分位）｜正 Gamma 减弱（3412万）｜现价位于 Flip 上方 5.89%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 149（MaxPain，仅结算参考）；上方 155（Call Wall，弱结构）。
• Gamma 区域：切换参考 143（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 125.0P — Vol 4,705 | 最新价 $0.54 | OI 37632→45272 (ΔOI +7640张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7640张（+20.3% vs前日OI），连续性待观察（方向未知）
12-31 130.0P — Vol 3,055 | 最新价 $0.15 | OI 3256→10016 (ΔOI +6760张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6760张（+207.6% vs前日OI），连续性待观察（方向未知）
01-15 165.0P — Vol 447 | 最新价 $14.75 | OI 2151→7643 (ΔOI +5492张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5492张（+255.3% vs前日OI），连续性待观察（方向未知）
12-24 157.5C — Vol 5,414 | 最新价 $0.60 | OI 1121→5748 (ΔOI +4627张) | ΔOI/Volume 85.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4627张（+412.8% vs前日OI），连续性待观察（方向未知）
12-31 155.0C — Vol 3,891 | 最新价 $2.57 | OI 6462→10795 (ΔOI +4333张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4333张（+67.0% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 28,852 张（Put 19,892 / Call 8,960），跨 3 个期限｜有实质成本保护 1 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-23  C +5.8k / P +3.7k ｜ Activity HIGH ｜ 2D
12-24  C +22.0k / P +17.8k ｜ Activity HIGH ｜ 3D
12-28  C +2.9k / P +1.1k ｜ Activity HIGH ｜ 7D
12-30  C +0.9k / P +0.3k ｜ Activity HIGH ｜ 9D

📆 12-23 Forward Structure
存量OI: C 14.6k / P 18.0k，今日变化ΔOI: C +5.8k / P +3.7k，平值价格ATM: C $1.73 / P $2.46 ｜ ATM IV 45.8%，净 delta 敞口 83k shares
Top ΔOI: C 155 +903
仓位参考: Max Pain 149 ｜ Call Wall 155（+2.1%，弱）（OI 2.3k） ｜ Put Wall 145（-4.5%）（OI 5.6k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 45.8%｜历史 Rank 13%（近端代理）｜IV/RV 1.26×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 82,532 股

📆 12-24 Forward Structure
存量OI: C 107.0k / P 69.8k，今日变化ΔOI: C +22.0k / P +17.8k，平值价格ATM: C $0.48 / P $0.45 ｜ ATM IV 19.4%，净 delta 敞口 318k shares
Top ΔOI: C 157 +4,627 ｜ C 160 +3,933 ｜ C 152 +3,799
仓位参考: Max Pain 144 ｜ Call Wall 160（+5.4%，弱）（OI 17.2k） ｜ Put Wall 140（-7.8%）（OI 9.3k）
量化解读： 存量 Call 重｜ATM IV 19.4%｜历史 Rank 13%（近端代理）｜IV/RV 0.53×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 317,684 股

📆 12-28 Forward Structure
存量OI: C 10.3k / P 3.3k，今日变化ΔOI: C +2.9k / P +1.1k，平值价格ATM: C $2.56 / P $3.14 ｜ ATM IV 33.7%，净 delta 敞口 46k shares
Top ΔOI: C 160 +359 ｜ C 150 +256
仓位参考: Max Pain 140 ｜ Call Wall 140（-7.8%）（OI 3.0k） ｜ Put Wall 147（-3.1%，弱）（OI 0.4k）
量化解读： 存量 Call 重｜ATM IV 33.7%｜历史 Rank 13%（近端代理）｜IV/RV 0.93×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 45,838 股

📆 12-30 Forward Structure
存量OI: C 2.3k / P 1.4k，今日变化ΔOI: C +0.9k / P +0.3k，平值价格ATM: C $3.40 / P $3.70 ｜ ATM IV 36.8%，净 delta 敞口 31k shares
Top ΔOI: C 155 +229 ｜ C 160 +224 ｜ C 152 +122
仓位参考: Max Pain 145 ｜ Call Wall 160（+5.4%，弱）（OI 0.4k） ｜ Put Wall 137（-9.7%，弱）（OI 0.3k）
量化解读： 存量 Call 重｜ATM IV 36.8%｜历史 Rank 13%（近端代理）｜IV/RV 1.01×（近似）｜净 delta 敞口 正 30,523 股

📅 事件差分（观察，非因果）: 12-23（2D）ATM IV 45.8% vs 12-24 19.4%（差 +26.4pp）——覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-21/SPCX_evening.json