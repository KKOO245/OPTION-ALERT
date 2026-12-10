# 期权晨报 2026-12-10（快照 10:20 ET）

📊 市场环境

SPY $702.34 ｜ QQQ $632.60
VIX 21.64 ↑4.4%（5D +17.2%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 24.1（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-11-26 01:05） —— 已自动降级 ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周四 12-10 08:30　【高】Core Inflation Rate MoM　预测 0.2 ｜ 实际 0.2 ｜ 前值 0.3　✅ 今日已公布
- 周四 12-10 08:30　【高】Core Inflation Rate YoY　预测 2.9 ｜ 实际 2.9 ｜ 前值 2.6　✅ 今日已公布
- 周四 12-10 08:30　【高】Inflation Rate MoM　预测 -0.1 ｜ 实际 -0.1 ｜ 前值 0.4　✅ 今日已公布
- 周四 12-10 08:30　【高】Inflation Rate YoY　预测 3.7 ｜ 实际 3.7 ｜ 前值 3.7　✅ 今日已公布

🔍 重点速览
🔴 **事件差分**: 12-11（1D）ATM IV 61.2% vs 12-18 42.8%（差 +18.4pp），覆盖 Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-24 158P ΔOI +5（距现价 +0.1%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## XBI---YAHOO

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
XBI  昨收 160.52 → 今开 159.16（-0.8%） | 较昨收变动（含盘初走势） ｜ 今日高 160.65 ｜ 低 157.55

Options: P/C成交量 0.91 | OI比 1.73 | ATM IV 61.2% | Skew -6.6pp | Term 0.61 | ExpMove ±2.9%（近端） | Rank 99%
量化视角： IV 历史高位（Rank 99%，期权偏贵）｜期限结构倒挂（Term 0.61，近月 IV 高于远月）｜Put 保护异常便宜（Skew -6.6pp，Put IV < Call IV）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.91×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 1.73×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 12-11（1D）±2.9% ｜ 12-18（8D）±4.3% ｜ 12-24（14D）±7.5% ｜ 12-31（21D）±6.0%
   ⇒ IV–VIX Spread: +39.6pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 5,314,769 | GEX Change vs 上次快照 -21,201,353 | Flip: Primary Flip: 157.12（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 91%（带内） ｜ IV 有效性: VALID 496 / LOW 181 / INVALID 68
结构观察区: Primary Flip 157.12（全链重定价，覆盖 91%）
Put Wall 150（弱结构｜现价高于该位 5.2%）
最近结构参考: Flip 157（现价高于该位 0.4%）
量化视角： 正 Gamma（531万，无历史分位）｜正 Gamma 减弱（2120万）｜现价位于 Flip 上方 0.44%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 150（Put Wall，弱结构）；上方 160（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 157（全链重定价，覆盖 91%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 149.0P — Vol 105 | 最新价 $0.06 | OI 23→42 (ΔOI +19张) | ΔOI/Volume 18.1% | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增19张（+82.6% vs前日OI），值得跟踪（方向未知）
01-08 170.0C — Vol 8 | 最新价 $2.28 | OI 44→50 (ΔOI +6张) | ΔOI/Volume 75.0% | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增6张（+13.6% vs前日OI），值得跟踪（方向未知）
12-24 158.0P — Vol 7 | 最新价 $3.43 | OI 22→27 (ΔOI +5张) | ΔOI/Volume 71.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5张（+22.7% vs前日OI），连续性待观察（方向未知）
12-24 157.0P — Vol 3 | 最新价 $2.65 | OI 3→6 (ΔOI +3张) | ΔOI/Volume 100.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3张（+100.0% vs前日OI），连续性待观察（方向未知）
12-11 149.5P — Vol 3 | 最新价 $0.12 | OI 56→59 (ΔOI +3张) | ΔOI/Volume 100.0% | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增3张（+5.4% vs前日OI），值得跟踪（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 36 张（Put 30 / Call 6），跨 3 个期限｜近端保护（2 档，距现价 ≤5%，权利金合计约 $0M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-11  C -3 / P +22 ｜ Activity LOW ｜ 1D
12-18  C -1 / P -6 ｜ Activity LOW ｜ 8D
12-24  C +0 / P +8 ｜ Activity LOW ｜ 14D
12-31  C +0 / P +0 ｜ Activity LOW ｜ 21D

📆 12-11 Forward Structure
存量OI: C 16.2k / P 28.1k，今日变化ΔOI: C -3 / P +22，平值价格ATM: C $3.54 / P $1.00 ｜ ATM IV 61.2%，净 delta 敞口 -326 shares
Top ΔOI: P 149 +19 ｜ C 154 -3 ｜ P 149 +3
仓位参考: Max Pain 160 ｜ Call Wall 161（+2.0%）（OI 4.2k） ｜ Put Wall 150（-4.9%，弱）（OI 4.0k）
量化解读： 存量 Put 重｜ATM IV 61.2%｜历史 Rank 99%（近端代理）｜IV/RV 1.78×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 326 股

12-18（Activity LOW）仓位参考: Max Pain 144 ｜ Put Wall 150（-4.9%，弱）（OI 5.4k）

12-24（Activity LOW）仓位参考: Max Pain 153 ｜ Call Wall 155（-1.8%）（OI 0.3k） ｜ Put Wall 148（-6.2%，弱）（OI 0.2k）

12-31（Activity LOW）仓位参考: Max Pain 159 ｜ Call Wall 162（+2.7%，弱）（OI 0.1k） ｜ Put Wall 150（-4.9%，弱）（OI 0.3k）

📅 事件差分（观察，非因果）: 12-11（1D）ATM IV 61.2% vs 12-18 42.8%（差 +18.4pp）——覆盖 Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime RANGE | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 3 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-10/XBI_morning.json