# 期权晨报 2026-12-01（快照 12:03 ET）

📊 市场环境

SPY $739.09 ｜ QQQ $670.01
VIX 19.90 ↓9.4%（5D -24.5%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 35.0（fear）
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
🟡 **近现价集中开仓**: 12-04 150C ΔOI +370（距现价 +4.6%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-11 134P ΔOI +5,049 占该期限总 OI 14.4%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## SOXX

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SOXX  昨收 137.91 → 今开 141.04（+2.3%） | 较昨收变动（含盘初走势） ｜ 今日高 144.03 ｜ 低 139.72

Options: P/C成交量 1.02 | OI比 2.24 | ATM IV 62.0% | Skew 12.1pp | Term 0.83 | ExpMove ±5.0%（近端） | Rank 90%
量化视角： IV 历史高位（Rank 90%，期权偏贵）｜期限结构倒挂（Term 0.83，近月 IV 高于远月）｜保护溢价显著（Skew 12.1pp，Put 明显贵于 Call）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 1.02×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 2.24×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 12-04（3D）±5.0% ｜ 12-11（10D）±7.1% ｜ 12-18（17D）±9.8% ｜ 12-24（23D）±10.6%
   ⇒ IV–VIX Spread: +42.1pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 14,689,138 | GEX Change vs 上次快照 16,664,039 | Flip: Primary Flip: 139.08（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 572 / LOW 253 / INVALID 599
结构观察区: Primary Flip 139.08（全链重定价，覆盖 99%）
Call Wall 145（弱结构｜现价低于该位 1.1%）
最近结构参考: Call Wall 145（现价低于该位 1.1%）
量化视角： 正 Gamma（1469万，无历史分位）｜由负转正（+1666万）｜现价位于 Flip 上方 3.11%——观察点，非方向信号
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
量化视角： 5 个事件合计 ΔOI ≈ 58,870 张（Put 9,669 / Call 49,201），跨 3 个期限｜有实质成本保护 3 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-04  C +0.2k / P +0.9k ｜ Activity HIGH ｜ 3D
12-11  C +1.2k / P +7.2k ｜ Activity HIGH ｜ 10D
12-18  C +18.9k / P +2.4k ｜ Activity HIGH ｜ 17D
12-24  C +94 / P +0.4k ｜ Activity MEDIUM △ ｜ 23D

📆 12-04 Forward Structure
存量OI: C 25.5k / P 57.1k，今日变化ΔOI: C +0.2k / P +0.9k，平值价格ATM: C $3.35 / P $3.85 ｜ ATM IV 62.0%，净 delta 敞口 -26k shares
Top ΔOI: C 150 +370 ｜ C 125 -265
仓位参考: Max Pain 140 ｜ Call Wall 145（+1.1%，弱）（OI 2.3k） ｜ Put Wall 140（-2.4%，弱）（OI 4.2k）
量化解读： 存量 Put 重｜ATM IV 62.0%｜历史 Rank 90%（近端代理）｜IV/RV 0.74×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 25,996 股

📆 12-11 Forward Structure
存量OI: C 11.1k / P 24.0k，今日变化ΔOI: C +1.2k / P +7.2k，平值价格ATM: C $5.00 / P $5.20 ｜ ATM IV 53.9%，净 delta 敞口 -127k shares
Top ΔOI: P 134 +5,049 ｜ P 135 +966
仓位参考: Max Pain 135 ｜ Call Wall 135（-5.9%）（OI 2.8k） ｜ Put Wall 135（-5.9%，弱）（OI 1.1k）
量化解读： 存量 Put 重｜ATM IV 53.9%｜历史 Rank 90%（近端代理）｜IV/RV 0.64×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 126,972 股

📆 12-18 Forward Structure
存量OI: C 306.0k / P 215.2k，今日变化ΔOI: C +18.9k / P +2.4k，平值价格ATM: C $6.33 / P $7.67 ｜ ATM IV 57.5%，净 delta 敞口 1.5M shares
Top ΔOI: C 145 +47,846 ｜ C 155 -29,882 ｜ P 120 -3,978
仓位参考: Max Pain 145 ｜ Call Wall 145（+1.1%，弱）（OI 59.0k） ｜ Put Wall 150（+4.6%，弱）（OI 13.6k）
量化解读： 存量 Call 重｜ATM IV 57.5%｜历史 Rank 90%（近端代理）｜IV/RV 0.68×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 1,507,015 股

12-24（MEDIUM △）Top ΔOI: 165P +55
12-24（MEDIUM △）仓位参考: Max Pain 131

📅 事件差分（观察，非因果）: 12-04（3D）ATM IV 62.0% vs 12-11 53.9%（差 +8.2pp）——覆盖 ISM 制造业 PMI、职位空缺(JOLTS) Job Openings 等
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location near_call_concentration | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-01/SOXX_morning.json