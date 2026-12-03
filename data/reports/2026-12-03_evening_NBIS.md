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
🔴 **事件差分**: 12-04（1D）ATM IV 142.3% vs 12-11 116.7%（差 +25.6pp），覆盖 ISM 非制造业 PMI、Non Farm Payrolls、失业率、密歇根消费者信心 Consumer Sentiment Prel
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-11 115C ΔOI +1,823（距现价 +0.1%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## NBIS

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
NBIS: 今开 102.96 → 收盘 114.85（+11.6%） ｜ 今日高 116.93 ｜ 低 102.60 ｜ 昨收 102.32 → 收盘 114.85（+12.2%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-10，窗口结束前不做对错判定）

Options: P/C成交量 0.86 | OI比 0.61 | ATM IV 142.3% | Skew -3.7pp | Term 0.73 | ExpMove ±6.0%（近端） | Rank 84%
量化视角： IV 历史高位（Rank 84%，期权偏贵）｜期限结构倒挂（Term 0.73，近月 IV 高于远月）｜Put 保护异常便宜（Skew -3.7pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.61）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.86×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.61×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-04（1D）±6.0% ｜ 12-11（8D）±13.7% ｜ 12-18（15D）±18.5% ｜ 12-24（21D）±20.5%
   ⇒ IV–VIX Spread: +123.8pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 17,892,929 | GEX Change vs 上次快照 2,147,589 | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 536 / LOW 129 / INVALID 193
结构观察区: NO_CROSS
量化视角： 正 Gamma（1789万，无历史分位）｜正 Gamma 增强（+215万）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 95（MaxPain，仅结算参考）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-04  C +6.6k / P +2.2k ｜ Activity HIGH ｜ 1D
12-11  C +4.7k / P +1.8k ｜ Activity HIGH ｜ 8D
12-18  C +1.0k / P +2.3k ｜ Activity MEDIUM △ ｜ 15D
12-24  C +69 / P +0.2k ｜ Activity MEDIUM △ ｜ 21D

📆 12-04 Forward Structure
存量OI: C 75.4k / P 45.8k，今日变化ΔOI: C +6.6k / P +2.2k，平值价格ATM: C $3.40 / P $3.50 ｜ ATM IV 142.3%，净 delta 敞口 358k shares
Top ΔOI: C 105 +945
仓位参考: Max Pain 95 ｜ Call Wall 110（-4.2%，弱）（OI 6.5k） ｜ Put Wall 105（-8.6%，弱）（OI 1.2k）
量化解读： 存量 Call 重｜ATM IV 142.3%｜历史 Rank 84%（近端代理）｜IV/RV 0.94×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 358,309 股

📆 12-11 Forward Structure
存量OI: C 23.9k / P 22.0k，今日变化ΔOI: C +4.7k / P +1.8k，平值价格ATM: C $7.87 / P $7.90 ｜ ATM IV 116.7%，净 delta 敞口 209k shares
Top ΔOI: C 115 +1,823 ｜ C 120 +667
仓位参考: Max Pain 100 ｜ Call Wall 115（+0.1%）（OI 3.2k）
量化解读： 存量两侧均衡｜ATM IV 116.7%｜历史 Rank 84%（近端代理）｜IV/RV 0.77×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 209,272 股

12-18（MEDIUM △）Top ΔOI: 90P +1,218 ｜ 80P +942
12-18（MEDIUM △）仓位参考: Max Pain 130 ｜ Call Wall 125（+8.8%，弱）（OI 4.8k） ｜ Put Wall 125（+8.8%，弱）（OI 3.8k）

12-24（MEDIUM △）Top ΔOI: 85C +30
12-24（MEDIUM △）仓位参考: Max Pain 110 ｜ Call Wall 125（+8.8%，弱）（OI 0.8k）

📅 事件差分（观察，非因果）: 12-04（1D）ATM IV 142.3% vs 12-11 116.7%（差 +25.6pp）——覆盖 ISM 非制造业 PMI、Non Farm Payrolls、失业率、密歇根消费者信心 Consumer Sentiment Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location ? | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-03/NBIS_evening.json