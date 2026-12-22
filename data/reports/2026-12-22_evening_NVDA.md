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
🔴 **事件差分**: 12-23（1D）ATM IV 50.7% vs 12-24 0.0%（差 +50.7pp），覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-28 140C ΔOI +9,578（距现价 +3.8%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-28 140C ΔOI +9,578 占该期限总 OI 15.7%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## NVDA---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
NVDA: 今开 134.91 → 收盘 134.93（+0.0%） ｜ 今日高 136.45 ｜ 低 133.89 ｜ 昨收 141.44 → 收盘 134.93（-4.6%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.91 | OI比 0.43 | ATM IV 50.7% | Skew 0.1pp | Term 1.13 | ExpMove ±2.1%（近端） | Rank 69%
量化视角： IV 中性（Rank 69%）｜期限结构正常（Term 1.13）｜保护溢价薄（Skew 0.1pp）｜存量 Call 偏重（OI比 0.43）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.91×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.43×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-23（1D）±2.1% ｜ 12-24（2D）±0.0% ｜ 12-28（6D）±3.9% ｜ 12-30（8D）±5.2%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 118,390,556 | GEX Change vs 上次快照 -32,734,871 | Flip: Primary Flip: 131.51（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 943 / LOW 295 / INVALID 1584
结构观察区: Primary Flip 131.51（全链重定价，覆盖 99%）
最近结构参考: Flip 132（现价高于该位 2.6%）
量化视角： 正 Gamma（1.18亿，无历史分位）｜正 Gamma 减弱（3273万）｜现价位于 Flip 上方 2.60%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 137（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 132（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-24 139.0C — Vol 788 | 最新价 $4.05 | OI 1343→33526 (ΔOI +32183张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增32183张（+2396.3% vs前日OI），连续性待观察（方向未知）
12-24 145.0C — Vol 45,639 | 最新价 $1.26 | OI 13083→44815 (ΔOI +31732张) | ΔOI/Volume 69.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增31732张（+242.5% vs前日OI），连续性待观察（方向未知）
01-08 80.0P — Vol 22 | 最新价 $0.02 | OI 1633→30354 (ΔOI +28721张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增28721张（+1758.8% vs前日OI），连续性待观察（方向未知）
12-24 138.0C — Vol 742 | 最新价 $4.76 | OI 1966→27223 (ΔOI +25257张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增25257张（+1284.7% vs前日OI），连续性待观察（方向未知）
12-24 144.0C — Vol 12,582 | 最新价 $1.58 | OI 7867→32272 (ΔOI +24405张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增24405张（+310.2% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 142,298 张（Put 28,721 / Call 113,577），跨 2 个期限｜远端彩票/名义（1 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-23  C +108.9k / P +50.9k ｜ Activity HIGH ｜ 1D
12-24  C +58.0k / P +23.6k ｜ Activity HIGH ｜ 2D
12-28  C +19.4k / P +6.7k ｜ Activity HIGH ｜ 6D
12-30  C +8.5k / P +4.6k ｜ Activity HIGH ｜ 8D

📆 12-23 Forward Structure
存量OI: C 213.6k / P 92.4k，今日变化ΔOI: C +108.9k / P +50.9k，平值价格ATM: C $1.39 / P $1.47 ｜ ATM IV 50.7%，净 delta 敞口 -2.4M shares
仓位参考: Max Pain 137 ｜ Call Wall 140（+3.8%，弱）（OI 10.9k） ｜ Put Wall 135（+0.1%，弱）（OI 6.9k）
量化解读： 存量 Call 重｜ATM IV 50.7%｜历史 Rank 69%（近端代理）｜IV/RV 0.70×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 2,353,433 股

📆 12-24 Forward Structure
存量OI: C 541.5k / P 239.7k，今日变化ΔOI: C +58.0k / P +23.6k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 0.0%，净 delta 敞口 -1.6M shares
Top ΔOI: C 150 +13,487
仓位参考: Max Pain 133 ｜ Call Wall 145（+7.5%，弱）（OI 47.5k） ｜ Put Wall 130（-3.7%，弱）（OI 14.6k）
量化解读： 存量 Call 重｜净 delta 敞口 负 1,582,171 股

📆 12-28 Forward Structure
存量OI: C 41.9k / P 19.1k，今日变化ΔOI: C +19.4k / P +6.7k，平值价格ATM: C $2.61 / P $2.60 ｜ ATM IV 38.3%，净 delta 敞口 -15k shares
Top ΔOI: C 140 +9,578
仓位参考: Max Pain 135 ｜ Call Wall 140（+3.8%）（OI 11.4k） ｜ Put Wall 130（-3.7%，弱）（OI 1.6k）
量化解读： 存量 Call 重｜ATM IV 38.3%｜历史 Rank 69%（近端代理）｜IV/RV 0.53×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 15,187 股

📆 12-30 Forward Structure
存量OI: C 26.5k / P 16.8k，今日变化ΔOI: C +8.5k / P +4.6k，平值价格ATM: C $3.53 / P $3.54 ｜ ATM IV 44.0%，净 delta 敞口 -118k shares
Top ΔOI: P 137 +2,406 ｜ C 145 +1,559
仓位参考: Max Pain 135 ｜ Call Wall 145（+7.5%，弱）（OI 2.6k） ｜ Put Wall 135（+0.1%，弱）（OI 3.2k）
量化解读： 存量 Call 重｜ATM IV 44.0%｜历史 Rank 69%（近端代理）｜IV/RV 0.60×（近似）｜净 delta 敞口 负 117,784 股

📅 事件差分（观察，非因果）: 12-23（1D）ATM IV 50.7% vs 12-24 0.0%（差 +50.7pp）——覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-22/NVDA_evening.json