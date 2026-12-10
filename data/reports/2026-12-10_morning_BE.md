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
🔴 **事件差分**: 12-11（1D）ATM IV 119.8% vs 12-18 99.8%（差 +20.0pp），覆盖 Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）


## BE---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
BE  昨收 193.59 → 今开 189.32（-2.2%） | 较昨收变动（含盘初走势） ｜ 今日高 194.80 ｜ 低 185.62

Options: P/C成交量 0.54 | OI比 0.80 | ATM IV 119.9% | Skew 8.1pp | Term 0.73 | ExpMove ±5.5%（近端） | Rank 76%
量化视角： IV 历史高位（Rank 76%，期权偏贵）｜期限结构倒挂（Term 0.73，近月 IV 高于远月）｜保护溢价显著（Skew 8.1pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.80）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.54×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.80×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-11（1D）±5.5% ｜ 12-18（8D）±12.0% ｜ 12-24（14D）±14.5% ｜ 12-31（21D）±17.3%
   ⇒ IV–VIX Spread: +98.2pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -3,036,169 | GEX Change vs 上次快照 -1,722,233 | Flip: Primary Flip: 193.98（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 588 / LOW 198 / INVALID 262
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 193.98（全链重定价，覆盖 99%）
Call Wall 200（弱结构｜现价低于该位 5.3%）
最近结构参考: Flip 194（现价低于该位 2.3%）
量化视角： 负 Gamma（304万，无历史分位）｜负 Gamma 加深（172万）｜现价位于 Flip 下方 2.33%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 198（MaxPain，仅结算参考） / 200（Call Wall，弱结构）。
• Gamma 区域：切换参考 194（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 155.0P — Vol 1,548 | 最新价 $4.75 | OI 342→1752 (ΔOI +1410张) | ΔOI/Volume 91.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1410张（+412.3% vs前日OI），连续性待观察（方向未知）
12-11 217.5C — Vol 2,072 | 最新价 $0.98 | OI 288→1132 (ΔOI +844张) | ΔOI/Volume 40.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增844张（+293.1% vs前日OI），连续性待观察（方向未知）
12-18 230.0C — Vol 1,371 | 最新价 $2.31 | OI 5074→5752 (ΔOI +678张) | ΔOI/Volume 49.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增678张（+13.4% vs前日OI），连续性待观察（方向未知）
12-11 210.0C — Vol 2,821 | 最新价 $2.05 | OI 1045→1525 (ΔOI +480张) | ΔOI/Volume 17.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增480张（+45.9% vs前日OI），连续性待观察（方向未知）
12-11 197.5P — Vol 1,751 | 最新价 $10.00 | OI 273→740 (ΔOI +467张) | ΔOI/Volume 26.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增467张（+171.1% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 3,879 张（Put 1,877 / Call 2,002），跨 3 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $1M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-11  C +2.4k / P +2.0k ｜ Activity HIGH ｜ 1D
12-18  C +1.5k / P -0.5k ｜ Activity HIGH ｜ 8D
12-24  C +0.2k / P +0.5k ｜ Activity MEDIUM △ ｜ 14D
12-31  C +0.8k / P +1.7k ｜ Activity HIGH ｜ 21D

📆 12-11 Forward Structure
存量OI: C 37.8k / P 30.2k，今日变化ΔOI: C +2.4k / P +2.0k，平值价格ATM: C $4.90 / P $5.45 ｜ ATM IV 119.8%，净 delta 敞口 -51k shares
Top ΔOI: P 197 +467
仓位参考: Max Pain 198 ｜ Call Wall 200（+5.6%，弱）（OI 2.1k） ｜ Put Wall 175（-7.6%）（OI 2.6k）
量化解读： 存量 Call 重｜ATM IV 119.8%｜历史 Rank 76%（近端代理）｜IV/RV 0.90×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 51,399 股

📆 12-18 Forward Structure
存量OI: C 82.3k / P 86.9k，今日变化ΔOI: C +1.5k / P -0.5k，平值价格ATM: C $10.90 / P $11.82 ｜ ATM IV 99.8%，净 delta 敞口 13k shares
Top ΔOI: P 175 -1,301 ｜ C 230 +678 ｜ C 200 -672
仓位参考: Max Pain 200 ｜ Call Wall 200（+5.6%，弱）（OI 5.6k） ｜ Put Wall 200（+5.6%，弱）（OI 6.8k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 99.8%｜历史 Rank 76%（近端代理）｜IV/RV 0.75×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 13,433 股

12-24（MEDIUM △）Top ΔOI: 175P +216 ｜ 180P +158
12-24（MEDIUM △）仓位参考: Max Pain 185 ｜ Call Wall 200（+5.6%，弱）（OI 0.5k） ｜ Put Wall 180（-5.0%，弱）（OI 0.8k）

📆 12-31 Forward Structure
存量OI: C 10.5k / P 8.0k，今日变化ΔOI: C +0.8k / P +1.7k，平值价格ATM: C $17.15 / P $15.70 ｜ ATM IV 89.4%，净 delta 敞口 420 shares
Top ΔOI: P 155 +1,410 ｜ C 205 +271 ｜ C 200 +202
仓位参考: Max Pain 190 ｜ Call Wall 200（+5.6%，弱）（OI 0.7k） ｜ Put Wall 175（-7.6%，弱）（OI 0.8k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 89.4%｜历史 Rank 76%（近端代理）｜IV/RV 0.67×（近似）｜净 delta 敞口 正 420 股

📅 事件差分（观察，非因果）: 12-11（1D）ATM IV 119.8% vs 12-18 99.8%（差 +20.0pp）——覆盖 Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime RANGE | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-10/BE_morning.json