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
🟡 **近现价集中开仓**: 12-24 210P ΔOI +1,021（距现价 +1.4%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## BE---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
BE: 今开 201.42 → 收盘 207.01（+2.8%） ｜ 今日高 207.22 ｜ 低 197.44 ｜ 昨收 210.72 → 收盘 207.01（-1.8%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.59 | OI比 0.91 | ATM IV 77.9% | Skew 0.9pp | Term 0.96 | ExpMove ±4.5%（近端） | Rank 32%
量化视角： IV 中性（Rank 32%）｜期限结构正常（Term 0.96）｜保护溢价薄（Skew 0.9pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.59×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.91×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-24（2D）±4.5% ｜ 12-31（9D）±8.6% ｜ 01-08（17D）±12.8% ｜ 01-15（24D）±16.1%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 4,435,706 | GEX Change vs 上次快照 791,155 | Flip: Primary Flip: 199.42（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 97%（带内） ｜ IV 有效性: VALID 438 / LOW 173 / INVALID 263
结构观察区: Primary Flip 199.42（全链重定价，覆盖 97%）
Call Wall 220（弱结构｜现价低于该位 5.9%）
最近结构参考: Flip 199（现价高于该位 3.8%）
量化视角： 正 Gamma（444万，无历史分位）｜正 Gamma 增强（+79万）｜现价位于 Flip 上方 3.81%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 200（MaxPain，仅结算参考）；上方 220（Call Wall，弱结构）。
• Gamma 区域：切换参考 199（全链重定价，覆盖 97%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-24 185.0C — Vol 15 | 最新价 $23.70 | OI 542→1694 (ΔOI +1152张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1152张（+212.6% vs前日OI），连续性待观察（方向未知）
12-24 220.0C — Vol 2,737 | 最新价 $2.36 | OI 1761→2827 (ΔOI +1066张) | ΔOI/Volume 39.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1066张（+60.5% vs前日OI），连续性待观察（方向未知）
01-15 250.0C — Vol 602 | 最新价 $4.20 | OI 6715→7075 (ΔOI +360张) | ΔOI/Volume 59.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增360张（+5.4% vs前日OI），连续性待观察（方向未知）
01-15 210.0P — Vol 248 | 最新价 $15.60 | OI 1876→2225 (ΔOI +349张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增349张（+18.6% vs前日OI），值得跟踪（方向未知）
12-24 200.0P — Vol 1,570 | 最新价 $1.85 | OI 670→996 (ΔOI +326张) | ΔOI/Volume 20.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增326张（+48.7% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 3,253 张（Put 675 / Call 2,578），跨 2 个期限｜近端保护（2 档，距现价 ≤5%，权利金合计约 $1M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +2.4k / P +3.5k ｜ Activity HIGH ｜ 2D
12-31  C +2.0k / P +0.9k ｜ Activity HIGH ｜ 9D
01-08  C +0.2k / P +0.4k ｜ Activity HIGH ｜ 17D
01-15  C +0.2k / P -2.1k ｜ Activity HIGH ｜ 24D

📆 12-24 Forward Structure
存量OI: C 25.7k / P 23.4k，今日变化ΔOI: C +2.4k / P +3.5k，平值价格ATM: C $4.40 / P $4.85 ｜ ATM IV 77.9%，净 delta 敞口 -102k shares
Top ΔOI: P 210 +1,021 ｜ P 200 +631
仓位参考: Max Pain 200 ｜ Call Wall 220（+6.3%，弱）（OI 2.8k） ｜ Put Wall 210（+1.4%，弱）（OI 1.6k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 77.9%｜历史 Rank 32%（近端代理）｜IV/RV 0.67×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 102,350 股

📆 12-31 Forward Structure
存量OI: C 19.6k / P 9.4k，今日变化ΔOI: C +2.0k / P +0.9k，平值价格ATM: C $8.78 / P $9.00 ｜ ATM IV 71.2%，净 delta 敞口 4k shares
Top ΔOI: C 220 +310 ｜ P 210 +174
仓位参考: Max Pain 195 ｜ Call Wall 220（+6.3%，弱）（OI 1.5k） ｜ Put Wall 190（-8.2%，弱）（OI 0.5k）
量化解读： 存量 Call 重｜ATM IV 71.2%｜历史 Rank 32%（近端代理）｜IV/RV 0.61×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 3,616 股

📆 01-08 Forward Structure
存量OI: C 5.3k / P 3.8k，今日变化ΔOI: C +0.2k / P +0.4k，平值价格ATM: C $12.92 / P $13.56 ｜ ATM IV 73.9%，净 delta 敞口 -6k shares
Top ΔOI: P 207 +57 ｜ P 225 +50
仓位参考: Max Pain 200 ｜ Call Wall 210（+1.4%，弱）（OI 0.6k） ｜ Put Wall 190（-8.2%，弱）（OI 0.4k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 73.9%｜历史 Rank 32%（近端代理）｜IV/RV 0.63×（近似）｜净 delta 敞口 负 6,429 股

📆 01-15 Forward Structure
存量OI: C 167.9k / P 179.3k，今日变化ΔOI: C +0.2k / P -2.1k，平值价格ATM: C $16.10 / P $17.20 ｜ ATM IV 75.1%，净 delta 敞口 181k shares
Top ΔOI: P 260 -2,274 ｜ C 260 -225
仓位参考: Max Pain 165 ｜ Call Wall 200（-3.4%，弱）（OI 8.6k） ｜ Put Wall 220（+6.3%，弱）（OI 4.3k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 75.1%｜历史 Rank 32%（近端代理）｜IV/RV 0.64×（近似）｜净 delta 敞口 正 181,438 股

📅 事件差分（观察，非因果）: 12-24（2D）ATM IV 77.9% vs 12-31 71.2%（差 +6.7pp）——覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-22/BE_evening.json