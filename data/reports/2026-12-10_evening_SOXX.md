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
🟡 **事件差分**: 12-11 ATM IV 85.3% vs 12-18 75.0%（差 +10.3pp）
   ⇒ 覆盖事件的期限隐含波动相对相邻期限偏高（观察，非因果）
🟡 **近现价集中开仓**: 12-11 125P ΔOI +419（距现价 -2.9%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SOXX---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SOXX: 今开 133.48 → 收盘 128.74（-3.6%） ｜ 今日高 137.20 ｜ 低 128.58 ｜ 昨收 135.55 → 收盘 128.74（-5.0%）
Target 等待验证: 3D 收盘涨跌 <= -0.02（3D） — PENDING（评估日 ≈ 2026-12-15，窗口结束前不做对错判定）

Options: P/C成交量 0.27 | OI比 1.53 | ATM IV 85.3% | Skew 18.6pp | Term 0.69 | ExpMove ±4.4%（近端） | Rank 98%
量化视角： IV 历史高位（Rank 98%，期权偏贵）｜期限结构倒挂（Term 0.69，近月 IV 高于远月）｜保护溢价显著（Skew 18.6pp，Put 明显贵于 Call）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.27×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 1.53×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 12-11（1D）±4.4% ｜ 12-18（8D）±9.3% ｜ 12-24（14D）±16.3% ｜ 12-31（21D）±5.6%
   ⇒ IV–VIX Spread: +59.1pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -33,942,173 | GEX Change vs 上次快照 -19,463,513 | Flip: Primary Flip: 135.38（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 98%（带内） ｜ IV 有效性: VALID 527 / LOW 448 / INVALID 545
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 135.38（全链重定价，覆盖 98%）
最近结构参考: Flip 135（现价低于该位 4.9%）
量化视角： 负 Gamma（3394万，无历史分位）｜负 Gamma 加深（1946万）｜现价位于 Flip 下方 4.90%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 137（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 135（全链重定价，覆盖 98%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 150.0C — Vol 1,457 | 最新价 $1.08 | OI 4684→5563 (ΔOI +879张) | ΔOI/Volume 60.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增879张（+18.8% vs前日OI），连续性待观察（方向未知）
12-11 130.0P — Vol 1,195 | 最新价 $1.61 | OI 1215→1911 (ΔOI +696张) | ΔOI/Volume 58.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增696张（+57.3% vs前日OI），连续性待观察（方向未知）
12-18 120.0P — Vol 1,755 | 最新价 $1.90 | OI 12958→13394 (ΔOI +436张) | ΔOI/Volume 24.8% | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增436张（+3.4% vs前日OI），值得跟踪（方向未知）
12-18 126.0P — Vol 1 | 最新价 $2.90 | OI 1217→1616 (ΔOI +399张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增399张（+32.8% vs前日OI），值得跟踪（方向未知）
12-18 137.0C — Vol 454 | 最新价 $3.25 | OI 535→826 (ΔOI +291张) | ΔOI/Volume 64.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增291张（+54.4% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 2,701 张（Put 1,531 / Call 1,170），跨 2 个期限｜近端保护（2 档，距现价 ≤5%，权利金合计约 $0M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-11  C +0.6k / P -0.2k ｜ Activity MEDIUM △ ｜ 1D
12-18  C +1.0k / P +8.0k ｜ Activity HIGH ｜ 8D
12-24  C +12.8k / P +11.9k ｜ Activity HIGH ｜ 14D
12-31  C +0.6k / P +0.3k ｜ Activity HIGH ｜ 21D

📆 12-11 Forward Structure
存量OI: C 19.6k / P 29.9k，今日变化ΔOI: C +0.6k / P -0.2k，平值价格ATM: C $3.38 / P $2.25 ｜ ATM IV 85.3%，净 delta 敞口 54k shares
Top ΔOI: P 140 -590 ｜ P 125 +419 ｜ P 129 +193
仓位参考: Max Pain 137 ｜ Call Wall 135（+4.9%，弱）（OI 2.5k） ｜ Put Wall 134（+4.1%，弱）（OI 2.3k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 85.3%｜历史 Rank 98%（近端代理）｜IV/RV 1.02×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 53,801 股

📆 12-18 Forward Structure
存量OI: C 303.0k / P 205.4k，今日变化ΔOI: C +1.0k / P +8.0k，平值价格ATM: C $6.35 / P $5.57 ｜ ATM IV 75.0%，净 delta 敞口 -221k shares
Top ΔOI: P 110 +4,354 ｜ P 125 +2,323 ｜ P 136 +1,445
仓位参考: Max Pain 145 ｜ Put Wall 125（-2.9%，弱）（OI 22.1k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 75.0%｜历史 Rank 98%（近端代理）｜IV/RV 0.90×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 220,623 股

📆 12-24 Forward Structure
存量OI: C 30.9k / P 27.5k，今日变化ΔOI: C +12.8k / P +11.9k，平值价格ATM: C $14.20 / P $6.75 ｜ ATM IV 64.6%，净 delta 敞口 3k shares
Top ΔOI: C 139 +14,965 ｜ P 120 +11,562 ｜ C 131 -2,289
仓位参考: Max Pain 131 ｜ Call Wall 131（+1.8%，弱）（OI 7.7k）
量化解读： 存量两侧均衡｜ATM IV 64.6%｜历史 Rank 98%（近端代理）｜IV/RV 0.77×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 3,469 股

📆 12-31 Forward Structure
存量OI: C 15.9k / P 21.5k，今日变化ΔOI: C +0.6k / P +0.3k，平值价格ATM: C $0.00 / P $7.26 ｜ ATM IV 62.4%，净 delta 敞口 -9k shares
Top ΔOI: C 142 +128 ｜ P 147 +121
仓位参考: Max Pain 140 ｜ Put Wall 135（+4.9%）（OI 15.4k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 62.4%｜历史 Rank 98%（近端代理）｜IV/RV 0.75×（近似）｜净 delta 敞口 负 8,545 股

📅 事件差分（观察，非因果）: 12-11（1D）ATM IV 85.3% vs 12-18 75.0%（差 +10.3pp）——覆盖 Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 1（? put_buy_confirmation）
验证状态: N=118 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=118）
环境: Vol STRESS（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-10/SOXX_evening.json