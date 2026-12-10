# 期权晨报 2026-12-10（快照 10:20 ET）

📊 市场环境

SPY $702.34 ｜ QQQ $632.60
VIX 21.64 ↑4.4%（5D +17.2%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 24.1（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-10 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周四 12-10 08:30　【高】Core Inflation Rate MoM　预测 0.2 ｜ 实际 0.2 ｜ 前值 0.3　✅ 今日已公布
- 周四 12-10 08:30　【高】Core Inflation Rate YoY　预测 2.9 ｜ 实际 2.9 ｜ 前值 2.6　✅ 今日已公布
- 周四 12-10 08:30　【高】Inflation Rate MoM　预测 -0.1 ｜ 实际 -0.1 ｜ 前值 0.4　✅ 今日已公布
- 周四 12-10 08:30　【高】Inflation Rate YoY　预测 3.7 ｜ 实际 3.7 ｜ 前值 3.7　✅ 今日已公布

🔍 重点速览
🔴 **事件差分**: 12-11（1D）ATM IV 129.3% vs 12-18 108.5%（差 +20.8pp），覆盖 Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🔴 **Gamma Regime 切换**: POSITIVE → NEGATIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）
🟡 **近现价集中开仓**: 12-11 65P ΔOI -3,825（距现价 -2.4%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## MSTR---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
MSTR  昨收 70.10 → 今开 67.70（-3.4%） | 较昨收变动（含盘初走势） ｜ 今日高 69.13 ｜ 低 65.83

Options: P/C成交量 1.02 | OI比 0.76 | ATM IV 129.3% | Skew 9.4pp | Term 0.74 | ExpMove ±6.0%（近端） | Rank 92%
量化视角： IV 历史高位（Rank 92%，期权偏贵）｜期限结构倒挂（Term 0.74，近月 IV 高于远月）｜保护溢价显著（Skew 9.4pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.76）——观察点，非方向信号
   ⇒ Put/Call Volume: 1.02×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.76×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-11（1D）±6.0% ｜ 12-18（8D）±13.3% ｜ 12-24（14D）±19.8% ｜ 12-31（21D）±18.8%
   ⇒ IV–VIX Spread: +107.6pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -120,242 | GEX Change vs 上次快照 -31,782,404 | Flip: Primary Flip: 66.59（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 481 / LOW 262 / INVALID 425
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 66.59（全链重定价，覆盖 100%）
最近结构参考: Flip 67（现价低于该位 0.0%）
量化视角： 负 Gamma（12万，无历史分位）｜由正转负（3178万）｜现价位于 Flip 下方 0.01%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 69（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 67（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 69.0P — Vol 6,060 | 最新价 $2.21 | OI 582→3071 (ΔOI +2489张) | ΔOI/Volume 41.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2489张（+427.7% vs前日OI），连续性待观察（方向未知）
12-24 67.5P — Vol 2,411 | 最新价 $4.60 | OI 0→2409 (ΔOI +2409张) | ΔOI/Volume 99.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2409张（前日OI缺失），连续性待观察（方向未知）
12-24 68.0P — Vol 2,008 | 最新价 $4.90 | OI 0→1985 (ΔOI +1985张) | ΔOI/Volume 98.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1985张（前日OI缺失），连续性待观察（方向未知）
12-11 75.0C — Vol 18,455 | 最新价 $1.02 | OI 31162→32651 (ΔOI +1489张) | ΔOI/Volume 8.1% | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增1489张（+4.8% vs前日OI），值得跟踪（方向未知）
12-11 72.0C — Vol 10,646 | 最新价 $1.93 | OI 1937→3348 (ΔOI +1411张) | ΔOI/Volume 13.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1411张（+72.8% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 9,783 张（Put 6,883 / Call 2,900），跨 2 个期限｜近端保护（3 档，距现价 ≤5%，权利金合计约 $3M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-11  C +5.6k / P -2.5k ｜ Activity HIGH ｜ 1D
12-18  C +4.9k / P +7.6k ｜ Activity MEDIUM △ ｜ 8D
12-24  C -0.3k / P +9.2k ｜ Activity HIGH ｜ 14D
12-31  C +0.8k / P +2.9k ｜ Activity MEDIUM △ ｜ 21D

📆 12-11 Forward Structure
存量OI: C 267.1k / P 203.3k，今日变化ΔOI: C +5.6k / P -2.5k，平值价格ATM: C $1.75 / P $2.26 ｜ ATM IV 129.3%，净 delta 敞口 -22k shares
Top ΔOI: P 65 -3,825 ｜ P 69 +2,489
仓位参考: Max Pain 69 ｜ Call Wall 69（+3.6%，弱）（OI 24.8k） ｜ Put Wall 60（-9.9%，弱）（OI 16.5k）
量化解读： 存量 Call 重｜ATM IV 129.3%｜历史 Rank 92%（近端代理）｜IV/RV 1.25×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 21,683 股

12-18（MEDIUM △）Top ΔOI: 67P +1,302 ｜ 80C +1,025
12-18（MEDIUM △）仓位参考: Max Pain 85 ｜ Put Wall 70（+5.1%，弱）（OI 17.4k）

📆 12-24 Forward Structure
存量OI: C 22.5k / P 50.5k，今日变化ΔOI: C -0.3k / P +9.2k，平值价格ATM: C $8.00 / P $5.20 ｜ ATM IV 111.2%，净 delta 敞口 -313k shares
Top ΔOI: P 67 +2,409 ｜ P 68 +1,985 ｜ P 60 +1,038
仓位参考: Max Pain 75 ｜ Call Wall 66（-0.9%，弱）（OI 2.5k） ｜ Put Wall 60（-9.9%，弱）（OI 4.9k）
量化解读： 存量 Put 重｜ATM IV 111.2%｜历史 Rank 92%（近端代理）｜IV/RV 1.08×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 313,471 股

12-31（MEDIUM △）Top ΔOI: 50P +635 ｜ 55P +409
12-31（MEDIUM △）仓位参考: Max Pain 85 ｜ Call Wall 70（+5.1%，弱）（OI 0.7k）

📅 事件差分（观察，非因果）: 12-11（1D）ATM IV 129.3% vs 12-18 108.5%（差 +20.8pp）——覆盖 Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-10/MSTR_morning.json