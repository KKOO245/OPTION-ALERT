# 期权晚报 2026-12-03（快照 16:40 ET）

📊 市场环境

SPY $739.18 ｜ QQQ $672.16
VIX 18.46 ↑0.4%（5D -31.1%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 47.2（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据来源：全部更新自 2026-12-03

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周四 12-03 10:00　【高】ISM 非制造业 PMI　预测 54.5 ｜ 实际 55.8 ｜ 前值 54.5　✅ 今日已公布
- 周五 12-04 08:30　【高】Non Farm Payrolls　预测 90 ｜ 实际 待公布 ｜ 前值 165
- 周五 12-04 08:30　【高】失业率　预测 4.1 ｜ 实际 待公布 ｜ 前值 4.1
- 周五 12-04 10:00　【高】密歇根消费者信心 Consumer Sentiment Prel　预测 53 ｜ 实际 待公布 ｜ 前值 51

🔍 重点速览
🔴 **事件差分**: 12-04（1D）ATM IV 142.9% vs 12-11 112.5%（差 +30.4pp），覆盖 ISM 非制造业 PMI、Non Farm Payrolls、失业率、密歇根消费者信心 Consumer Sentiment Prel
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-11 100C ΔOI +1,760（距现价 -1.1%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SNDK

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SNDK: 今开 93.76 → 收盘 101.12（+7.8%） ｜ 今日高 102.91 ｜ 低 93.75 ｜ 昨收 90.07 → 收盘 101.12（+12.3%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-10，窗口结束前不做对错判定）

Options: P/C成交量 0.58 | OI比 0.51 | ATM IV 142.9% | Skew -5.7pp | Term 0.68 | ExpMove ±5.9%（近端） | Rank 89%
量化视角： IV 历史高位（Rank 89%，期权偏贵）｜期限结构倒挂（Term 0.68，近月 IV 高于远月）｜Put 保护异常便宜（Skew -5.7pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.51）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.58×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.51×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-04（1D）±5.9% ｜ 12-11（8D）±13.2% ｜ 12-18（15D）±17.4% ｜ 12-24（21D）±19.6%
   ⇒ IV–VIX Spread: +124.4pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 36,849,984 | GEX Change vs 上次快照 7,068,230 | Flip: Primary Flip: 90.77（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 1076 / LOW 712 / INVALID 686
结构观察区: Primary Flip 90.77（全链重定价，覆盖 99%）
Call Wall 100（弱结构｜现价高于该位 1.1%）
最近结构参考: Call Wall 100（现价高于该位 1.1%）
量化视角： 正 Gamma（3685万，无历史分位）｜正 Gamma 增强（+707万）｜现价位于 Flip 上方 11.40%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 89（MaxPain，仅结算参考） / 100（Call Wall，弱结构）。
• Gamma 区域：切换参考 91（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-04  C +15.1k / P +5.7k ｜ Activity HIGH ｜ 1D
12-11  C +9.9k / P +5.9k ｜ Activity HIGH ｜ 8D
12-18  C +3.3k / P +3.6k ｜ Activity MEDIUM △ ｜ 15D
12-24  C +0.9k / P +1.3k ｜ Activity HIGH ｜ 21D

📆 12-04 Forward Structure
存量OI: C 244.1k / P 125.2k，今日变化ΔOI: C +15.1k / P +5.7k，平值价格ATM: C $2.99 / P $2.98 ｜ ATM IV 142.9%，净 delta 敞口 1.2M shares
Top ΔOI: C 100 +2,300 ｜ C 92 +1,816 ｜ C 95 +1,461
仓位参考: Max Pain 89 ｜ Call Wall 100（-1.1%）（OI 23.0k） ｜ Put Wall 110（+8.8%，弱）（OI 5.6k）
量化解读： 存量 Call 重｜ATM IV 142.9%｜历史 Rank 89%（近端代理）｜IV/RV 0.18×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 1,233,042 股

📆 12-11 Forward Structure
存量OI: C 107.0k / P 60.7k，今日变化ΔOI: C +9.9k / P +5.9k，平值价格ATM: C $6.73 / P $6.64 ｜ ATM IV 112.5%，净 delta 敞口 560k shares
Top ΔOI: C 95 +3,835 ｜ C 100 +1,760 ｜ P 85 +1,643
仓位参考: Max Pain 92 ｜ Call Wall 110（+8.8%，弱）（OI 7.6k）
量化解读： 存量 Call 重｜ATM IV 112.5%｜历史 Rank 89%（近端代理）｜IV/RV 0.14×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 559,973 股

12-18（MEDIUM △）Top ΔOI: 110C +1,269 ｜ 85P +1,179
12-18（MEDIUM △）仓位参考: Max Pain 102 ｜ Call Wall 110（+8.8%，弱）（OI 13.9k） ｜ Put Wall 100（-1.1%，弱）（OI 8.9k）

📆 12-24 Forward Structure
存量OI: C 37.5k / P 31.1k，今日变化ΔOI: C +0.9k / P +1.3k，平值价格ATM: C $9.48 / P $10.30 ｜ ATM IV 103.8%，净 delta 敞口 31k shares
Top ΔOI: P 67 +1,004 ｜ C 95 +158 ｜ C 120 +154
仓位参考: Max Pain 103 ｜ Put Wall 100（-1.1%，弱）（OI 0.6k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 103.8%｜历史 Rank 89%（近端代理）｜IV/RV 0.13×（近似）｜净 delta 敞口 正 30,508 股

📅 事件差分（观察，非因果）: 12-04（1D）ATM IV 142.9% vs 12-11 112.5%（差 +30.4pp）——覆盖 ISM 非制造业 PMI、Non Farm Payrolls、失业率、密歇根消费者信心 Consumer Sentiment Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location near_call_concentration | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-03/SNDK_evening.json