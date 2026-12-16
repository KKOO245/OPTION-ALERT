# 期权晚报 2026-12-16（快照 16:40 ET）

📊 市场环境

SPY $696.15 ｜ QQQ $638.94
VIX 23.77 ↓6.4%（5D +14.7%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 22.6（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-16 21:40） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-16 08:30　【高】零售销售 MoM　预测 0 ｜ 实际 0 ｜ 前值 0.3　✅ 今日已公布
- 周四 12-17 08:30　【高】新屋开工　预测 1.254 ｜ 实际 待公布 ｜ 前值 1.309
- 周四 12-17 08:30　【高】建筑许可 Prel　预测 1.31 ｜ 实际 待公布 ｜ 前值 1.295

🔍 重点速览
🔴 **事件差分**: 12-18（2D）ATM IV 144.5% vs 12-24 119.0%（差 +25.4pp），覆盖 零售销售 MoM、新屋开工、建筑许可 Prel
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🔴 **Gamma Regime 切换**: NEGATIVE → POSITIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）
🟡 **近现价集中开仓**: 12-18 95C ΔOI +867（距现价 +1.7%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## NBIS---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
NBIS: 今开 86.90 → 收盘 93.40（+7.5%） ｜ 今日高 94.24 ｜ 低 84.87 ｜ 昨收 85.57 → 收盘 93.40（+9.2%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-23，窗口结束前不做对错判定）

Options: P/C成交量 0.67 | OI比 0.53 | ATM IV 144.5% | Skew 6.9pp | Term 0.75 | ExpMove ±8.7%（近端） | Rank 84%
量化视角： IV 历史高位（Rank 84%，期权偏贵）｜期限结构倒挂（Term 0.75，近月 IV 高于远月）｜保护溢价显著（Skew 6.9pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.53）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.67×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.53×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-18（2D）±8.7% ｜ 12-24（8D）±13.6% ｜ 12-31（15D）±17.2% ｜ 01-08（23D）±21.7%
   ⇒ IV–VIX Spread: +120.7pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 2,346,492 | GEX Change vs 上次快照 7,037,920 | Flip: Primary Flip: 91.89（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 524 / LOW 126 / INVALID 174
结构观察区: Primary Flip 91.89（全链重定价，覆盖 100%）
最近结构参考: Flip 92（现价高于该位 1.6%）
量化视角： 正 Gamma（235万，无历史分位）｜由负转正（+704万）｜现价位于 Flip 上方 1.65%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 95（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 92（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 107.0C — Vol 193 | 最新价 $0.18 | OI 690→2892 (ΔOI +2202张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2202张（+319.1% vs前日OI），连续性待观察（方向未知）
12-18 100.0C — Vol 5,463 | 最新价 $0.58 | OI 6890→8893 (ΔOI +2003张) | ΔOI/Volume 36.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2003张（+29.1% vs前日OI），连续性待观察（方向未知）
01-15 125.0C — Vol 118 | 最新价 $1.70 | OI 4936→6323 (ΔOI +1387张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1387张（+28.1% vs前日OI），连续性待观察（方向未知）
12-18 90.0C — Vol 2,400 | 最新价 $2.53 | OI 2423→3498 (ΔOI +1075张) | ΔOI/Volume 44.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1075张（+44.4% vs前日OI），连续性待观察（方向未知）
12-18 80.0P — Vol 2,135 | 最新价 $2.07 | OI 8328→9180 (ΔOI +852张) | ΔOI/Volume 39.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增852张（+10.2% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 7,519 张（Put 852 / Call 6,667），跨 2 个期限｜有实质成本保护 1 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-18  C +6.5k / P -2.3k ｜ Activity HIGH ｜ 2D
12-24  C +2.3k / P +1.4k ｜ Activity HIGH ｜ 8D
12-31  C +0.4k / P +0.3k ｜ Activity MEDIUM △ ｜ 15D
01-08  C +0.7k / P +0.3k ｜ Activity HIGH ｜ 23D

📆 12-18 Forward Structure
存量OI: C 201.2k / P 107.3k，今日变化ΔOI: C +6.5k / P -2.3k，平值价格ATM: C $4.41 / P $3.70 ｜ ATM IV 144.5%，净 delta 敞口 613k shares
Top ΔOI: P 125 -2,542 ｜ C 95 +867
仓位参考: Max Pain 95 ｜ Call Wall 100（+7.1%，弱）（OI 9.8k） ｜ Put Wall 88（-5.8%，弱）（OI 5.5k）
量化解读： 存量 Call 重｜ATM IV 144.5%｜历史 Rank 84%（近端代理）｜IV/RV 1.37×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 613,190 股

📆 12-24 Forward Structure
存量OI: C 23.4k / P 13.8k，今日变化ΔOI: C +2.3k / P +1.4k，平值价格ATM: C $6.71 / P $6.00 ｜ ATM IV 119.0%，净 delta 敞口 80k shares
Top ΔOI: C 90 +511 ｜ P 85 +356
仓位参考: Max Pain 95 ｜ Call Wall 100（+7.1%，弱）（OI 1.9k） ｜ Put Wall 87（-6.9%，弱）（OI 1.4k）
量化解读： 存量 Call 重｜ATM IV 119.0%｜历史 Rank 84%（近端代理）｜IV/RV 1.13×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 80,273 股

12-31（MEDIUM △）Top ΔOI: 105C +221 ｜ 85P +112
12-31（MEDIUM △）仓位参考: Max Pain 95 ｜ Call Wall 100（+7.1%，弱）（OI 1.3k） ｜ Put Wall 85（-9.0%，弱）（OI 0.8k）

📆 01-08 Forward Structure
存量OI: C 5.0k / P 4.3k，今日变化ΔOI: C +0.7k / P +0.3k，平值价格ATM: C $9.40 / P $10.85 ｜ ATM IV 105.8%，净 delta 敞口 15k shares
Top ΔOI: C 105 +551 ｜ P 85 +112
仓位参考: Max Pain 95 ｜ Put Wall 90（-3.6%）（OI 1.2k）
量化解读： 存量两侧均衡｜ATM IV 105.8%｜历史 Rank 84%（近端代理）｜IV/RV 1.01×（近似）｜净 delta 敞口 正 15,041 股

📅 事件差分（观察，非因果）: 12-18（2D）ATM IV 144.5% vs 12-24 119.0%（差 +25.4pp）——覆盖 零售销售 MoM、新屋开工、建筑许可 Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-16/NBIS_evening.json