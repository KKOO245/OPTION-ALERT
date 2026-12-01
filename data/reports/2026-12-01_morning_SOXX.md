# 期权晨报 2026-12-01（快照 10:20 ET）

📊 市场环境

SPY $734.87 ｜ QQQ $661.86
VIX 20.39 ↓7.2%（5D -22.6%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 33.9（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据来源：全部更新自 2026-12-01

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周二 12-01 10:00　【高】ISM 制造业 PMI　预测 55 ｜ 实际 55.4 ｜ 前值 55.5　✅ 今日已公布
- 周二 12-01 10:00　【高】职位空缺(JOLTS) Job Openings　预测 7.45 ｜ 实际 7.739 ｜ 前值 7.525　✅ 今日已公布
- 周四 12-03 10:00　【高】ISM 非制造业 PMI　预测 54.5 ｜ 实际 待公布 ｜ 前值 54.5
- 周五 12-04 08:30　【高】Non Farm Payrolls　预测 90 ｜ 实际 待公布 ｜ 前值 165
- 周五 12-04 08:30　【高】失业率　预测 4.1 ｜ 实际 待公布 ｜ 前值 4.1
- 周五 12-04 10:00　【高】密歇根消费者信心 Consumer Sentiment Prel　预测 53 ｜ 实际 待公布 ｜ 前值 51

🔍 重点速览
🔴 **Gamma Regime 切换**: NEGATIVE → POSITIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）
🟡 **事件差分**: 12-04 ATM IV 73.6% vs 12-11 59.6%（差 +14.1pp）
   ⇒ 覆盖事件的期限隐含波动相对相邻期限偏高（观察，非因果）
🟡 **近现价集中开仓**: 12-11 135P ΔOI +966（距现价 -4.4%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SOXX

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SOXX  昨收 137.91 → 今开 141.04（+2.3%） | 较昨收变动（含盘初走势） ｜ 今日高 143.08 ｜ 低 139.72

Options: P/C成交量 0.66 | OI比 2.24 | ATM IV 73.6% | Skew 3.7pp | Term 0.73 | ExpMove ±5.0%（近端） | Rank 95%
量化视角： IV 历史高位（Rank 95%，期权偏贵）｜期限结构倒挂（Term 0.73，近月 IV 高于远月）｜保护溢价中性（Skew 3.7pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.66×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 2.24×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 12-04（3D）±5.0% ｜ 12-11（10D）±7.8% ｜ 12-18（17D）±10.6% ｜ 12-24（23D）±13.4%
   ⇒ IV–VIX Spread: +53.3pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 7,772,434 | GEX Change vs 上次快照 9,747,335 | Flip: Primary Flip: 138.73（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 598 / LOW 280 / INVALID 546
结构观察区: Primary Flip 138.73（全链重定价，覆盖 99%）
Call Wall 145（弱结构｜现价低于该位 2.6%）
最近结构参考: Flip 139（现价高于该位 1.8%）
量化视角： 正 Gamma（777万，无历史分位）｜由负转正（+975万）｜现价位于 Flip 上方 1.75%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 140（MaxPain，仅结算参考）；上方 145（Call Wall，弱结构）。
• Gamma 区域：切换参考 139（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 145.0C — Vol 51,098 | 最新价 $4.26 | OI 11153→58999 (ΔOI +47846张) | ΔOI/Volume 93.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增47846张（+429.0% vs前日OI），连续性待观察（方向未知）
12-11 134.0P — Vol 5,280 | 最新价 $4.02 | OI 15→5064 (ΔOI +5049张) | ΔOI/Volume 95.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5049张（+33660.0% vs前日OI），连续性待观察（方向未知）
12-18 125.0P — Vol 2,663 | 最新价 $2.85 | OI 24750→28404 (ΔOI +3654张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增3654张（+14.8% vs前日OI），值得跟踪（方向未知）
12-31 145.0C — Vol 1,387 | 最新价 $5.90 | OI 1839→3194 (ΔOI +1355张) | ΔOI/Volume 97.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1355张（+73.7% vs前日OI），连续性待观察（方向未知）
12-11 135.0P — Vol 1,069 | 最新价 $4.40 | OI 134→1100 (ΔOI +966张) | ΔOI/Volume 90.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增966张（+720.9% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 58,870 张（Put 9,669 / Call 49,201），跨 3 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $3M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-04  C +0.2k / P +0.9k ｜ Activity HIGH ｜ 3D
12-11  C +1.2k / P +7.2k ｜ Activity HIGH ｜ 10D
12-18  C +18.9k / P +2.4k ｜ Activity HIGH ｜ 17D
12-24  C +94 / P +0.4k ｜ Activity LOW ｜ 23D

📆 12-04 Forward Structure
存量OI: C 25.5k / P 57.1k，今日变化ΔOI: C +0.2k / P +0.9k，平值价格ATM: C $4.00 / P $2.99 ｜ ATM IV 73.6%，净 delta 敞口 -33k shares
Top ΔOI: C 150 +370 ｜ C 125 -265
仓位参考: Max Pain 140 ｜ Call Wall 145（+2.7%，弱）（OI 2.3k） ｜ Put Wall 140（-0.8%，弱）（OI 4.2k）
量化解读： 存量 Put 重｜ATM IV 73.6%｜历史 Rank 95%（近端代理）｜IV/RV 0.88×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 33,361 股

📆 12-11 Forward Structure
存量OI: C 11.1k / P 24.0k，今日变化ΔOI: C +1.2k / P +7.2k，平值价格ATM: C $6.50 / P $4.50 ｜ ATM IV 59.6%，净 delta 敞口 -166k shares
Top ΔOI: P 134 +5,049 ｜ P 135 +966
仓位参考: Max Pain 135 ｜ Call Wall 135（-4.4%）（OI 2.8k） ｜ Put Wall 134（-5.1%，弱）（OI 5.1k）
量化解读： 存量 Put 重｜ATM IV 59.6%｜历史 Rank 95%（近端代理）｜IV/RV 0.71×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 166,276 股

📆 12-18 Forward Structure
存量OI: C 306.0k / P 215.2k，今日变化ΔOI: C +18.9k / P +2.4k，平值价格ATM: C $8.00 / P $6.90 ｜ ATM IV 56.4%，净 delta 敞口 1.4M shares
Top ΔOI: C 145 +47,846 ｜ C 155 -29,882 ｜ P 120 -3,978
仓位参考: Max Pain 145 ｜ Call Wall 145（+2.7%，弱）（OI 59.0k） ｜ Put Wall 150（+6.3%，弱）（OI 13.6k）
量化解读： 存量 Call 重｜ATM IV 56.4%｜历史 Rank 95%（近端代理）｜IV/RV 0.67×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 1,381,212 股

12-24（Activity LOW）仓位参考: Max Pain 131

📅 事件差分（观察，非因果）: 12-04（3D）ATM IV 73.6% vs 12-11 59.6%（差 +14.1pp）——覆盖 ISM 制造业 PMI、职位空缺(JOLTS) Job Openings 等
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-01/SOXX_morning.json