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
🔴 **事件差分**: 12-11（1D）ATM IV 156.2% vs 12-18 136.9%（差 +19.2pp），覆盖 Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🔴 **Vol Regime 升档**: ELEVATED → STRESS（vol_regime_v1）
   ⇒ 波动环境升档仅作环境标签，不判方向、不参与 Gate
🟡 **近现价集中开仓**: 12-18 90P ΔOI -477（距现价 -0.3%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## NBIS---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
NBIS: 今开 96.45 → 收盘 90.23（-6.4%） ｜ 今日高 100.21 ｜ 低 89.39 ｜ 昨收 100.11 → 收盘 90.23（-9.9%）
Target 等待验证: 3D 收盘涨跌 <= -0.02（3D） — PENDING（评估日 ≈ 2026-12-15，窗口结束前不做对错判定）

Options: P/C成交量 0.80 | OI比 0.73 | ATM IV 156.2% | Skew 6.0pp | Term 0.75 | ExpMove ±6.6%（近端） | Rank 92%
量化视角： IV 历史高位（Rank 92%，期权偏贵）｜期限结构倒挂（Term 0.75，近月 IV 高于远月）｜保护溢价显著（Skew 6.0pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.73）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.80×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.73×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-11（1D）±6.6% ｜ 12-18（8D）±16.2% ｜ 12-24（14D）±19.3% ｜ 12-31（21D）±22.6%
   ⇒ IV–VIX Spread: +129.9pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -7,099,545 | GEX Change vs 上次快照 -8,853,281 | Flip: Primary Flip: 95.43（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 551 / LOW 129 / INVALID 264
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 95.43（全链重定价，覆盖 100%）
最近结构参考: Flip 95（现价低于该位 5.4%）
量化视角： 负 Gamma（710万，无历史分位）｜由正转负（885万）｜现价位于 Flip 下方 5.45%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 97（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 95（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 88.0P — Vol 178 | 最新价 $3.59 | OI 703→5335 (ΔOI +4632张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4632张（+658.9% vs前日OI），连续性待观察（方向未知）
12-11 110.0C — Vol 3,749 | 最新价 $1.60 | OI 1759→2900 (ΔOI +1141张) | ΔOI/Volume 30.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1141张（+64.9% vs前日OI），连续性待观察（方向未知）
12-11 69.0P — Vol 17 | 最新价 $0.04 | OI 65→1102 (ΔOI +1037张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1037张（+1595.4% vs前日OI），连续性待观察（方向未知）
12-11 100.0C — Vol 3,576 | 最新价 $5.00 | OI 1633→2476 (ΔOI +843张) | ΔOI/Volume 23.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增843张（+51.6% vs前日OI），连续性待观察（方向未知）
12-11 115.0C — Vol 2,486 | 最新价 $0.82 | OI 3210→3945 (ΔOI +735张) | ΔOI/Volume 29.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增735张（+22.9% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 8,388 张（Put 5,669 / Call 2,719），跨 2 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $2M，买/卖方向不可观测）｜远端彩票/名义（1 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-11  C +5.2k / P +3.8k ｜ Activity HIGH ｜ 1D
12-18  C +1.9k / P -1.3k ｜ Activity MEDIUM △ ｜ 8D
12-24  C +0.8k / P +1.3k ｜ Activity HIGH ｜ 14D
12-31  C +0.4k / P +0.2k ｜ Activity MEDIUM △ ｜ 21D

📆 12-11 Forward Structure
存量OI: C 54.9k / P 40.2k，今日变化ΔOI: C +5.2k / P +3.8k，平值价格ATM: C $3.10 / P $2.86 ｜ ATM IV 156.2%，净 delta 敞口 -88k shares
仓位参考: Max Pain 97 ｜ Call Wall 96（+6.4%，弱）（OI 2.9k） ｜ Put Wall 95（+5.3%，弱）（OI 1.9k）
量化解读： 存量 Call 重｜ATM IV 156.2%｜历史 Rank 92%（近端代理）｜IV/RV 1.13×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 87,912 股

12-18（MEDIUM △）Top ΔOI: 110C +554 ｜ 90P -477
12-18（MEDIUM △）仓位参考: Max Pain 120 ｜ Put Wall 88（-2.5%，弱）（OI 5.3k）

📆 12-24 Forward Structure
存量OI: C 13.0k / P 8.6k，今日变化ΔOI: C +0.8k / P +1.3k，平值价格ATM: C $9.00 / P $8.38 ｜ ATM IV 127.4%，净 delta 敞口 -48k shares
Top ΔOI: P 87 +979
仓位参考: Max Pain 105 ｜ Call Wall 95（+5.3%，弱）（OI 0.3k） ｜ Put Wall 87（-3.6%，弱）（OI 1.0k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 127.4%｜历史 Rank 92%（近端代理）｜IV/RV 0.92×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 47,996 股

12-31（MEDIUM △）仓位参考: Max Pain 105 ｜ Call Wall 95（+5.3%，弱）（OI 0.3k） ｜ Put Wall 85（-5.8%，弱）（OI 0.5k）

📅 事件差分（观察，非因果）: 12-11（1D）ATM IV 156.2% vs 12-18 136.9%（差 +19.2pp）——覆盖 Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 1（? put_buy_confirmation）
验证状态: N=118 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=118）
环境: Vol STRESS（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-10/NBIS_evening.json