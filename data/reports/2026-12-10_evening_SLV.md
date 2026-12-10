# 期权晚报 2026-12-10（快照 16:40 ET）

📊 市场环境

SPY $703.50 ｜ QQQ $632.60
VIX 26.23 ↑26.5%（5D +42.1%） ｜ Vol Regime: STRESS
CNN 恐惧贪婪 24.1（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-10 21:40） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周四 12-10 08:30　【高】Core Inflation Rate MoM　预测 0.2 ｜ 实际 0.2 ｜ 前值 0.3　✅ 今日已公布
- 周四 12-10 08:30　【高】Core Inflation Rate YoY　预测 2.9 ｜ 实际 2.9 ｜ 前值 2.6　✅ 今日已公布
- 周四 12-10 08:30　【高】Inflation Rate MoM　预测 -0.1 ｜ 实际 -0.1 ｜ 前值 0.4　✅ 今日已公布
- 周四 12-10 08:30　【高】Inflation Rate YoY　预测 3.7 ｜ 实际 3.7 ｜ 前值 3.7　✅ 今日已公布

🔍 重点速览
🔴 **事件差分**: 12-11（1D）ATM IV 71.2% vs 12-14 52.0%（差 +19.2pp），覆盖 Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🔴 **Vol Regime 升档**: ELEVATED → STRESS（vol_regime_v1）
   ⇒ 波动环境升档仅作环境标签，不判方向、不参与 Gate


## SLV---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SLV: 今开 40.93 → 收盘 39.27（-4.1%） ｜ 今日高 41.14 ｜ 低 39.25 ｜ 昨收 42.51 → 收盘 39.27（-7.6%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-17，窗口结束前不做对错判定）

Options: P/C成交量 0.66 | OI比 0.46 | ATM IV 71.2% | Skew 5.0pp | Term 0.72 | ExpMove ±3.1%（近端） | Rank 94%
量化视角： IV 历史高位（Rank 94%，期权偏贵）｜期限结构倒挂（Term 0.72，近月 IV 高于远月）｜保护溢价中性（Skew 5.0pp）｜存量 Call 偏重（OI比 0.46）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.66×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.46×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-11（1D）±3.1% ｜ 12-14（4D）±4.2% ｜ 12-16（6D）±6.1% ｜ 12-18（8D）±7.2%
   ⇒ IV–VIX Spread: +45.0pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 19,538,138 | GEX Change vs 上次快照 -28,259,306 | Flip: Primary Flip: 38.34（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 98%（带内） ｜ IV 有效性: VALID 881 / LOW 322 / INVALID 733
结构观察区: Primary Flip 38.34（全链重定价，覆盖 98%）
最近结构参考: Flip 38（现价高于该位 2.4%）
量化视角： 正 Gamma（1954万，无历史分位）｜正 Gamma 减弱（2826万）｜现价位于 Flip 上方 2.42%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 40（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 38（全链重定价，覆盖 98%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-08 47.0C — Vol 117 | 最新价 $0.98 | OI 133→5339 (ΔOI +5206张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5206张（+3914.3% vs前日OI），连续性待观察（方向未知）
01-08 49.0C — Vol 115 | 最新价 $0.61 | OI 17→5215 (ΔOI +5198张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5198张（+30576.5% vs前日OI），连续性待观察（方向未知）
12-18 47.0C — Vol 399 | 最新价 $0.39 | OI 9858→11537 (ΔOI +1679张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增1679张（+17.0% vs前日OI），值得跟踪（方向未知）
12-31 47.0C — Vol 84 | 最新价 $0.75 | OI 1864→2917 (ΔOI +1053张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1053张（+56.5% vs前日OI），连续性待观察（方向未知）
12-16 32.0P — Vol 467 | 最新价 $0.02 | OI 49→810 (ΔOI +761张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增761张（+1553.1% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 13,897 张（Put 761 / Call 13,136），跨 4 个期限｜远端彩票/名义（1 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-11  C +14.1k / P +4.1k ｜ Activity HIGH ｜ 1D
12-14  C +2.6k / P +0.8k ｜ Activity HIGH ｜ 4D
12-16  C +1.8k / P +1.7k ｜ Activity HIGH ｜ 6D
12-18  C -4.6k / P +3.2k ｜ Activity MEDIUM △ ｜ 8D

📆 12-11 Forward Structure
存量OI: C 119.6k / P 55.3k，今日变化ΔOI: C +14.1k / P +4.1k，平值价格ATM: C $0.51 / P $0.70 ｜ ATM IV 71.2%，净 delta 敞口 -217k shares
仓位参考: Max Pain 40 ｜ Call Wall 42（+7.0%，弱）（OI 7.3k） ｜ Put Wall 40（+1.9%）（OI 12.1k）
量化解读： 存量 Call 重｜ATM IV 71.2%｜历史 Rank 94%（近端代理）｜IV/RV 1.33×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 216,755 股

📆 12-14 Forward Structure
存量OI: C 10.5k / P 8.5k，今日变化ΔOI: C +2.6k / P +0.8k，平值价格ATM: C $0.77 / P $0.89 ｜ ATM IV 52.0%，净 delta 敞口 -25k shares
Top ΔOI: C 42 +814 ｜ C 43 +569 ｜ P 40 +440
仓位参考: Max Pain 40 ｜ Call Wall 42（+7.0%）（OI 2.3k） ｜ Put Wall 40（+1.9%，弱）（OI 0.8k）
量化解读： 存量 Call 重｜ATM IV 52.0%｜历史 Rank 94%（近端代理）｜IV/RV 0.97×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 24,607 股

📆 12-16 Forward Structure
存量OI: C 5.7k / P 5.5k，今日变化ΔOI: C +1.8k / P +1.7k，平值价格ATM: C $1.18 / P $1.23 ｜ ATM IV 57.8%，净 delta 敞口 -25k shares
Top ΔOI: P 37 +336
仓位参考: Max Pain 40 ｜ Call Wall 40（+1.9%，弱）（OI 0.7k） ｜ Put Wall 39.5（+0.6%，弱）（OI 0.7k）
量化解读： 存量两侧均衡｜ATM IV 57.8%｜历史 Rank 94%（近端代理）｜IV/RV 1.08×（近似）｜净 delta 敞口 负 25,258 股

12-18（MEDIUM △）仓位参考: Max Pain 45 ｜ Call Wall 40（+1.9%，弱）（OI 11.4k） ｜ Put Wall 43（+9.5%，弱）（OI 12.8k）

📅 事件差分（观察，非因果）: 12-11（1D）ATM IV 71.2% vs 12-14 52.0%（差 +19.2pp）——覆盖 Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime DOWN | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol STRESS（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-10/SLV_evening.json