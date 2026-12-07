# 期权晨报 2026-12-07（快照 10:20 ET）

📊 市场环境

SPY $723.28 ｜ QQQ $646.59
VIX 22.86 ↑5.5%（5D +4.1%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 33.3（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据来源：全部更新自 2026-12-07

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-09 10:00　【高】成屋销售　预测 3.65 ｜ 实际 待公布 ｜ 前值 3.75
- 周三 12-09 14:00　【高】美联储利率决议　预测 4.25 ｜ 实际 待公布
- 周四 12-10 08:30　【高】Core Inflation Rate MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周四 12-10 08:30　【高】Core Inflation Rate YoY　预测 2.9 ｜ 实际 待公布 ｜ 前值 2.6
- 周四 12-10 08:30　【高】Inflation Rate MoM　预测 -0.1 ｜ 实际 待公布 ｜ 前值 0.4
- 周四 12-10 08:30　【高】Inflation Rate YoY　预测 3.7 ｜ 实际 待公布 ｜ 前值 3.7

🔍 重点速览
🔴 **事件差分**: 12-11（4D）ATM IV 126.6% vs 12-18 109.6%（差 +17.0pp），覆盖 成屋销售、美联储利率决议、Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🔴 **Gamma Regime 切换**: POSITIVE → NEGATIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）


## BE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
BE  昨收 215.51 → 今开 201.49（-6.5%） | 较昨收变动（含盘初走势） ｜ 今日高 202.00 ｜ 低 189.64

Options: P/C成交量 0.70 | OI比 0.81 | ATM IV 126.6% | Skew 8.4pp | Term 0.74 | ExpMove ±11.0%（近端） | Rank 80%
量化视角： IV 历史高位（Rank 80%，期权偏贵）｜期限结构倒挂（Term 0.74，近月 IV 高于远月）｜保护溢价显著（Skew 8.4pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.81）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.70×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.81×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-11（4D）±11.0% ｜ 12-18（11D）±16.2% ｜ 12-24（17D）±15.8% ｜ 12-31（24D）±19.7%
   ⇒ IV–VIX Spread: +103.8pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -1,677,956 | GEX Change vs 上次快照 -3,634,973 | Flip: Primary Flip: 201.67（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 569 / LOW 143 / INVALID 266
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 201.67（全链重定价，覆盖 100%）
Call Wall 200（弱结构｜现价低于该位 1.5%）
最近结构参考: Call Wall 200（现价低于该位 1.5%）
量化视角： 负 Gamma（168万，无历史分位）｜由正转负（363万）｜现价位于 Flip 下方 2.30%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 205（MaxPain，仅结算参考） / 200（Call Wall，弱结构）。
• Gamma 区域：切换参考 202（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 150.0C — Vol 1,302 | 最新价 $66.28 | OI 56→1355 (ΔOI +1299张) | ΔOI/Volume 99.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1299张（+2319.6% vs前日OI），连续性待观察（方向未知）
12-18 170.0P — Vol 2,362 | 最新价 $2.63 | OI 3671→4695 (ΔOI +1024张) | ΔOI/Volume 43.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1024张（+27.9% vs前日OI），连续性待观察（方向未知）
12-11 118.0P — Vol 1,000 | 最新价 $0.04 | OI 2→1002 (ΔOI +1000张) | ΔOI/Volume 100.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1000张（+50000.0% vs前日OI），连续性待观察（方向未知）
12-11 227.5P — Vol 765 | 最新价 $18.40 | OI 21→740 (ΔOI +719张) | ΔOI/Volume 94.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增719张（+3423.8% vs前日OI），连续性待观察（方向未知）
12-11 237.5C — Vol 733 | 最新价 $4.30 | OI 49→728 (ΔOI +679张) | ΔOI/Volume 92.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增679张（+1385.7% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 4,721 张（Put 2,743 / Call 1,978），跨 2 个期限｜有实质成本保护 2 档（权利金 >$1，买/卖方向不可观测）｜远端彩票/名义（3 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-11  C +6.5k / P +5.7k ｜ Activity HIGH ｜ 4D
12-18  C +1.2k / P +2.1k ｜ Activity HIGH ｜ 11D
12-24  C +0.4k / P -1 ｜ Activity MEDIUM △ ｜ 17D
12-31  C +0.2k / P +0.6k ｜ Activity MEDIUM △ ｜ 24D

📆 12-11 Forward Structure
存量OI: C 25.7k / P 20.9k，今日变化ΔOI: C +6.5k / P +5.7k，平值价格ATM: C $10.60 / P $11.06 ｜ ATM IV 126.6%，净 delta 敞口 -70k shares
Top ΔOI: C 150 +1,299 ｜ P 227 +719
仓位参考: Max Pain 205 ｜ Call Wall 200（+1.5%，弱）（OI 1.0k） ｜ Put Wall 200（+1.5%，弱）（OI 1.1k）
量化解读： 存量 Call 重｜ATM IV 126.6%｜历史 Rank 80%（近端代理）｜IV/RV 0.94×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 70,357 股

📆 12-18 Forward Structure
存量OI: C 76.7k / P 91.3k，今日变化ΔOI: C +1.2k / P +2.1k，平值价格ATM: C $14.84 / P $17.00 ｜ ATM IV 109.6%，净 delta 敞口 -44k shares
Top ΔOI: P 170 +1,024 ｜ C 230 +247 ｜ P 190 +236
仓位参考: Max Pain 200 ｜ Call Wall 200（+1.5%，弱）（OI 5.6k） ｜ Put Wall 200（+1.5%，弱）（OI 7.1k）
量化解读： 存量 Put 重｜ATM IV 109.6%｜历史 Rank 80%（近端代理）｜IV/RV 0.81×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 44,375 股

12-24（MEDIUM △）Top ΔOI: 250C +228
12-24（MEDIUM △）仓位参考: Max Pain 180 ｜ Call Wall 180（-8.6%，弱）（OI 0.5k）

12-31（MEDIUM △）Top ΔOI: 170P +150 ｜ 155P +135
12-31（MEDIUM △）仓位参考: Max Pain 190 ｜ Call Wall 200（+1.5%，弱）（OI 0.5k） ｜ Put Wall 180（-8.6%，弱）（OI 0.4k）

📅 事件差分（观察，非因果）: 12-11（4D）ATM IV 126.6% vs 12-18 109.6%（差 +17.0pp）——覆盖 成屋销售、美联储利率决议、Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime DOWN | Location near_call_concentration | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-07/BE_morning.json