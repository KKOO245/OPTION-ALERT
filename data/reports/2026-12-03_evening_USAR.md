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
🔴 **事件差分**: 12-04（1D）ATM IV 129.0% vs 12-11 112.8%（差 +16.2pp），覆盖 ISM 非制造业 PMI、Non Farm Payrolls、失业率、密歇根消费者信心 Consumer Sentiment Prel
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-04 8C ΔOI +6,093（距现价 +0.0%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-04 8C ΔOI +6,093 占该期限总 OI 22.9%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## USAR

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
USAR: 今开 8.13 → 收盘 8.00（-1.6%） ｜ 今日高 8.25 ｜ 低 7.61 ｜ 昨收 8.14 → 收盘 8.00（-1.7%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.32 | OI比 0.25 | ATM IV 129.0% | Skew -10.5pp | Term 0.78 | ExpMove ±5.6%（近端） | Rank 68%
量化视角： IV 中性（Rank 68%）｜期限结构倒挂（Term 0.78，近月 IV 高于远月）｜Put 保护异常便宜（Skew -10.5pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.25）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.32×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.25×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-04（1D）±5.6% ｜ 12-11（8D）±13.5% ｜ 12-18（15D）±17.6% ｜ 12-24（21D）±17.6%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 8,867,548 | GEX Change vs 上次快照 390,211 | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 97%（带内） ｜ IV 有效性: VALID 187 / LOW 83 / INVALID 118
结构观察区: NO_CROSS
量化视角： 正 Gamma（887万，无历史分位）｜正 Gamma 增强（+39万）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 8（MaxPain，仅结算参考）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-04  C +17.3k / P +3.0k ｜ Activity HIGH ｜ 1D
12-11  C +8.6k / P +1.1k ｜ Activity HIGH ｜ 8D
12-18  C +6.8k / P -2.8k ｜ Activity MEDIUM △ ｜ 15D
12-24  C +2.2k / P +0.4k ｜ Activity HIGH ｜ 21D

📆 12-04 Forward Structure
存量OI: C 21.4k / P 5.2k，今日变化ΔOI: C +17.3k / P +3.0k，平值价格ATM: C $0.22 / P $0.23 ｜ ATM IV 129.0%，净 delta 敞口 852k shares
Top ΔOI: C 8 +6,093 ｜ C 7 +4,564 ｜ C 8 +1,990
仓位参考: Max Pain 8 ｜ Call Wall 8（+0.0%，弱）（OI 6.4k） ｜ Put Wall 8（+0.0%，弱）（OI 1.0k）
量化解读： 存量 Call 重｜ATM IV 129.0%｜历史 Rank 68%（近端代理）｜IV/RV 1.25×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 852,350 股

📆 12-11 Forward Structure
存量OI: C 14.0k / P 2.4k，今日变化ΔOI: C +8.6k / P +1.1k，平值价格ATM: C $0.51 / P $0.57 ｜ ATM IV 112.8%，净 delta 敞口 349k shares
Top ΔOI: C 8 +2,516 ｜ C 7 +1,117
仓位参考: Max Pain 7 ｜ Call Wall 8.5（+6.2%）（OI 4.6k） ｜ Put Wall 8（+0.0%，弱）（OI 0.2k）
量化解读： 存量 Call 重｜ATM IV 112.8%｜历史 Rank 68%（近端代理）｜IV/RV 1.09×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 348,575 股

12-18（MEDIUM △）Top ΔOI: 16P -3,245 ｜ 9C +2,072
12-18（MEDIUM △）仓位参考: Max Pain 10 ｜ Put Wall 8（+0.0%，弱）（OI 9.6k）

📆 12-24 Forward Structure
存量OI: C 4.2k / P 1.0k，今日变化ΔOI: C +2.2k / P +0.4k，平值价格ATM: C $0.69 / P $0.72 ｜ ATM IV 98.7%，净 delta 敞口 74k shares
Top ΔOI: C 8 +637
仓位参考: Max Pain 8 ｜ Call Wall 8（+0.0%，弱）（OI 0.9k） ｜ Put Wall 8（+0.0%，弱）（OI 0.1k）
量化解读： 存量 Call 重｜ATM IV 98.7%｜历史 Rank 68%（近端代理）｜IV/RV 0.96×（近似）｜净 delta 敞口 正 73,554 股

📅 事件差分（观察，非因果）: 12-04（1D）ATM IV 129.0% vs 12-11 112.8%（差 +16.2pp）——覆盖 ISM 非制造业 PMI、Non Farm Payrolls、失业率、密歇根消费者信心 Consumer Sentiment Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-03/USAR_evening.json