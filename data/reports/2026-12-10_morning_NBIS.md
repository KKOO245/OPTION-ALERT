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
🔴 **事件差分**: 12-11（1D）ATM IV 148.1% vs 12-18 126.7%（差 +21.4pp），覆盖 Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🔴 **Gamma Regime 切换**: POSITIVE → NEGATIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）


## NBIS---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
NBIS  昨收 100.11 → 今开 96.45（-3.7%） | 较昨收变动（含盘初走势） ｜ 今日高 100.21 ｜ 低 94.28

Options: P/C成交量 0.69 | OI比 0.73 | ATM IV 148.1% | Skew 7.5pp | Term 0.75 | ExpMove ±7.1%（近端） | Rank 88%
量化视角： IV 历史高位（Rank 88%，期权偏贵）｜期限结构倒挂（Term 0.75，近月 IV 高于远月）｜保护溢价显著（Skew 7.5pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.73）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.69×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.73×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-11（1D）±7.1% ｜ 12-18（8D）±17.1% ｜ 12-24（14D）±19.2% ｜ 12-31（21D）±22.5%
   ⇒ IV–VIX Spread: +126.5pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) 1,753,736 | GEX Change vs 上次快照 34,764 | Flip: Primary Flip: 95.47（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 529 / LOW 117 / INVALID 298
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 95.47（全链重定价，覆盖 99%）
最近结构参考: Flip 95（现价高于该位 1.2%）
量化视角： 正 Gamma（175万，无历史分位）｜正 Gamma 增强（+3万）｜现价位于 Flip 上方 1.19%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 97（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 95（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 110.0C — Vol 3,749 | 最新价 $1.60 | OI 2900→4224 (ΔOI +1324张) | ΔOI/Volume 35.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1324张（+45.7% vs前日OI），连续性待观察（方向未知）
12-11 80.0P — Vol 2,510 | 最新价 $0.25 | OI 1737→2913 (ΔOI +1176张) | ΔOI/Volume 46.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1176张（+67.7% vs前日OI），连续性待观察（方向未知）
12-11 75.0P — Vol 1,584 | 最新价 $0.10 | OI 1452→2480 (ΔOI +1028张) | ΔOI/Volume 64.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1028张（+70.8% vs前日OI），连续性待观察（方向未知）
12-24 87.0P — Vol 1,056 | 最新价 $5.21 | OI 70→1049 (ΔOI +979张) | ΔOI/Volume 92.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增979张（+1398.6% vs前日OI），连续性待观察（方向未知）
12-11 105.0C — Vol 4,369 | 最新价 $2.89 | OI 2061→2748 (ΔOI +687张) | ΔOI/Volume 15.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增687张（+33.3% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 5,194 张（Put 3,183 / Call 2,011），跨 2 个期限｜有实质成本保护 1 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-11  C +5.2k / P +3.8k ｜ Activity HIGH ｜ 1D
12-18  C +1.9k / P -1.3k ｜ Activity HIGH ｜ 8D
12-24  C +0.8k / P +1.3k ｜ Activity MEDIUM △ ｜ 14D
12-31  C +0.4k / P +0.2k ｜ Activity LOW ｜ 21D

📆 12-11 Forward Structure
存量OI: C 54.9k / P 40.2k，今日变化ΔOI: C +5.2k / P +3.8k，平值价格ATM: C $3.15 / P $3.69 ｜ ATM IV 148.1%，净 delta 敞口 525 shares
仓位参考: Max Pain 97 ｜ Call Wall 96（-0.6%，弱）（OI 2.9k） ｜ Put Wall 95（-1.7%，弱）（OI 1.9k）
量化解读： 存量 Call 重｜ATM IV 148.1%｜历史 Rank 88%（近端代理）｜IV/RV 1.07×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 525 股

📆 12-18 Forward Structure
存量OI: C 174.1k / P 120.8k，今日变化ΔOI: C +1.9k / P -1.3k，平值价格ATM: C $8.92 / P $7.55 ｜ ATM IV 126.7%，净 delta 敞口 158k shares
Top ΔOI: C 110 +554 ｜ P 90 -477 ｜ P 80 -464
仓位参考: Max Pain 120 ｜ Call Wall 100（+3.5%，弱）（OI 5.5k） ｜ Put Wall 88（-8.9%，弱）（OI 5.3k）
量化解读： 存量 Call 重｜ATM IV 126.7%｜历史 Rank 88%（近端代理）｜IV/RV 0.92×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 158,189 股

12-24（MEDIUM △）Top ΔOI: 87P +979
12-24（MEDIUM △）仓位参考: Max Pain 105 ｜ Call Wall 105（+8.7%，弱）（OI 0.5k） ｜ Put Wall 87（-9.9%，弱）（OI 1.0k）

12-31（Activity LOW）仓位参考: Max Pain 105 ｜ Call Wall 105（+8.7%，弱）（OI 0.4k） ｜ Put Wall 90（-6.8%，弱）（OI 0.4k）

📅 事件差分（观察，非因果）: 12-11（1D）ATM IV 148.1% vs 12-18 126.7%（差 +21.4pp）——覆盖 Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location above_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 3 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-10/NBIS_morning.json