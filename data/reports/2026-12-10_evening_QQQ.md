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
🔴 **Vol Regime 升档**: ELEVATED → STRESS（vol_regime_v1）
   ⇒ 波动环境升档仅作环境标签，不判方向、不参与 Gate
🟡 **事件差分**: 12-11 ATM IV 43.9% vs 12-14 32.8%（差 +11.0pp）
   ⇒ 覆盖事件的期限隐含波动相对相邻期限偏高（观察，非因果）
🟡 **近现价集中开仓**: 12-11 640P ΔOI +31,498（距现价 +1.2%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## QQQ---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
QQQ: 今开 646.87 → 收盘 632.60（-2.2%） ｜ 今日高 657.43 ｜ 低 631.67 ｜ 昨收 653.69 → 收盘 632.60（-3.2%）
Target 等待验证: 3D 收盘涨跌 <= -0.02（3D） — PENDING（评估日 ≈ 2026-12-15，窗口结束前不做对错判定）

Options: P/C成交量 0.85 | OI比 1.67 | ATM IV 50.0% | Skew 6.6pp | Term 0.61 | ExpMove ±1.9%（近端） | Rank 98%
量化视角： IV 历史高位（Rank 98%，期权偏贵）｜期限结构倒挂（Term 0.61，近月 IV 高于远月）｜保护溢价显著（Skew 6.6pp，Put 明显贵于 Call）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.85×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 1.67×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Put-dominant
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 9% ｜ P/C OI(近端) 54%
量化视角的组合解读： Gamma 异常偏负（GEX 分位 9%）｜近端持仓结构中性（P/C OI 分位 54%）——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-11（1D）±1.9% ｜ 12-14（4D）±2.7% ｜ 12-15（5D）±3.2% ｜ 12-16（6D）±3.6%
   ⇒ IV–VIX Spread: +23.8pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -880,788,466 | GEX Change vs 上次快照 -426,140,368 | Flip: Primary Flip: 656.62（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 92%（带内） ｜ IV 有效性: VALID 2972 / LOW 705 / INVALID 2829
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 656.62（全链重定价，覆盖 92%）
Put Wall 640（弱结构｜现价低于该位 1.2%）
最近结构参考: Put Wall 640（现价低于该位 1.2%）
量化视角： 负 Gamma（8.81亿，历史分位偏负区，比 91% 的交易日更负）｜负 Gamma 加深（4.26亿）｜现价位于 Flip 下方 3.66%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 640（Put Wall，弱结构） / 650（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 657（全链重定价，覆盖 92%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 645.0P — Vol 14,380 | 最新价 $4.49 | OI 4020→17311 (ΔOI +13291张) | ΔOI/Volume 92.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增13291张（+330.6% vs前日OI），连续性待观察（方向未知）
12-11 627.0P — Vol 804 | 最新价 $1.23 | OI 1974→12072 (ΔOI +10098张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增10098张（+511.6% vs前日OI），连续性待观察（方向未知）
12-11 637.0P — Vol 1,261 | 最新价 $2.61 | OI 866→10691 (ΔOI +9825张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9825张（+1134.5% vs前日OI），连续性待观察（方向未知）
量化视角： 3 个事件合计 ΔOI ≈ 33,214 张（Put 33,214 / Call 0），跨 1 个期限｜近端保护（3 档，距现价 ≤5%，权利金合计约 $10M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-11  C +40.8k / P +74.9k ｜ Activity HIGH ｜ 1D
12-14  C +9.7k / P +23.3k ｜ Activity HIGH ｜ 4D
12-15  C +5.3k / P +3.8k ｜ Activity HIGH ｜ 5D
12-16  C +5.2k / P +9.1k ｜ Activity HIGH ｜ 6D

📆 12-11 Forward Structure
存量OI: C 236.3k / P 423.9k，今日变化ΔOI: C +40.8k / P +74.9k，平值价格ATM: C $5.47 / P $6.21 ｜ ATM IV 43.9%，净 delta 敞口 -2.9M shares
Top ΔOI: P 640 +31,498 ｜ C 660 +9,400
仓位参考: Max Pain 655 ｜ Call Wall 650（+2.8%，弱）（OI 5.5k） ｜ Put Wall 640（+1.2%，弱）（OI 45.7k）
量化解读： 存量 Put 重｜ATM IV 43.9%｜历史 Rank 98%（近端代理）｜IV/RV 1.13×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 2,884,640 股

📆 12-14 Forward Structure
存量OI: C 39.6k / P 60.2k，今日变化ΔOI: C +9.7k / P +23.3k，平值价格ATM: C $8.41 / P $8.95 ｜ ATM IV 32.8%，净 delta 敞口 -110k shares
Top ΔOI: C 660 +3,511
仓位参考: Max Pain 654 ｜ Put Wall 640（+1.2%，弱）（OI 1.6k）
量化解读： 存量 Put 重｜ATM IV 32.8%｜历史 Rank 98%（近端代理）｜IV/RV 0.85×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 110,297 股

📆 12-15 Forward Structure
存量OI: C 21.8k / P 34.1k，今日变化ΔOI: C +5.3k / P +3.8k，平值价格ATM: C $10.09 / P $10.48 ｜ ATM IV 34.7%，净 delta 敞口 -129k shares
Top ΔOI: C 681 +1,176 ｜ C 677 +623
仓位参考: Max Pain 653 ｜ Call Wall 650（+2.8%，弱）（OI 0.6k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 34.7%｜历史 Rank 98%（近端代理）｜IV/RV 0.89×（近似）｜净 delta 敞口 负 129,367 股

📆 12-16 Forward Structure
存量OI: C 17.4k / P 25.4k，今日变化ΔOI: C +5.2k / P +9.1k，平值价格ATM: C $11.28 / P $11.73 ｜ ATM IV 35.4%，净 delta 敞口 -213k shares
Top ΔOI: P 615 +786 ｜ C 650 +699
仓位参考: Max Pain 651 ｜ Call Wall 650（+2.8%，弱）（OI 0.9k） ｜ Put Wall 640（+1.2%，弱）（OI 1.6k）
量化解读： 存量 Put 重｜ATM IV 35.4%｜历史 Rank 98%（近端代理）｜IV/RV 0.91×（近似）｜净 delta 敞口 负 213,281 股

📅 事件差分（观察，非因果）: 12-11（1D）ATM IV 43.9% vs 12-14 32.8%（差 +11.0pp）——覆盖 Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location near_put_concentration | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 1（? put_buy_confirmation）
验证状态: N=118 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=118）
环境: Vol STRESS（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-10/QQQ_evening.json