# 期权晚报 2026-11-30（快照 16:40 ET）

📊 市场环境

SPY $732.92 ｜ QQQ $658.15
VIX 21.96 ↓7.8%（5D -17.5%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 29.1（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据来源：无更新，来源自 2026-11-28

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周二 12-01 10:00　【高】ISM 制造业 PMI　预测 55 ｜ 实际 待公布 ｜ 前值 55.5
- 周二 12-01 10:00　【高】职位空缺(JOLTS) Job Openings　预测 7.45 ｜ 实际 待公布 ｜ 前值 7.523
- 周四 12-03 10:00　【高】ISM 非制造业 PMI　预测 54.5 ｜ 实际 待公布 ｜ 前值 54.5
- 周五 12-04 08:30　【高】Non Farm Payrolls　预测 90 ｜ 实际 待公布 ｜ 前值 165
- 周五 12-04 08:30　【高】失业率　预测 4.1 ｜ 实际 待公布 ｜ 前值 4.1
- 周五 12-04 10:00　【高】密歇根消费者信心 Consumer Sentiment Prel　预测 53 ｜ 实际 待公布 ｜ 前值 51

🔍 重点速览: 今日无重点项（机械检查 highlight_v1）


## NNE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
NNE: 今开 9.57 → 收盘 10.17（+6.3%） ｜ 今日高 10.30 ｜ 低 9.42 ｜ 昨收 9.54 → 收盘 10.17（+6.6%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 1.24 | OI比 0.60 | ATM IV 103.8% | Skew 5.7pp | Term 0.92 | ExpMove ±14.1%（近端） | Rank 50%
量化视角： IV 中性（Rank 50%）｜期限结构正常（Term 0.92）｜保护溢价中性（Skew 5.7pp）｜⚠️ 重点观察：存量 Call 重（OI比 0.60）+ 当日成交偏 Put（P/C量 1.24）——结构背离，买/卖方向不可观测——观察点，非方向信号
   ⇒ Put/Call Volume: 1.24×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 0.60×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-04（4D）±14.1% ｜ 12-11（11D）±25.2% ｜ 12-18（18D）±19.7% ｜ 12-24（24D）±11.3%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 40,969 | GEX Change vs 上次快照 21,274 | Flip: Primary Flip: 9.89（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 92 / LOW 38 / INVALID 176
结构观察区: Primary Flip 9.89（全链重定价，覆盖 100%）
Put Wall 11（弱结构｜现价低于该位 7.5%） | Call Wall 11（弱结构｜现价低于该位 7.5%）
最近结构参考: Flip 10（现价高于该位 2.8%）
量化视角： 正 Gamma（4万，无历史分位）｜正 Gamma 增强（+2万）｜现价位于 Flip 上方 2.81%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 11（Put Wall，弱结构） / 11（MaxPain，仅结算参考） / 11（Call Wall，弱结构）。
• Gamma 区域：切换参考 10（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-04  C +0 / P +0 ｜ Activity LOW ｜ 4D
12-11  C +0 / P +0 ｜ Activity LOW ｜ 11D
12-18  C +0 / P +0 ｜ Activity LOW ｜ 18D
12-24  C +0 / P +0 ｜ Activity LOW ｜ 24D

📆 12-04 Forward Structure
存量OI: C 0.8k / P 0.5k，今日变化ΔOI: C +0 / P +0，平值价格ATM: C $0.68 / P $0.75 ｜ ATM IV 103.8%，净 delta 敞口 0 shares
仓位参考: Max Pain 11 ｜ Call Wall 11（+8.2%，弱）（OI 0.2k） ｜ Put Wall 9.5（-6.6%）（OI 0.2k）
量化解读： 存量 Call 重｜ATM IV 103.8%｜历史 Rank 50%（近端代理）｜IV/RV 1.12×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 0 股

12-11（Activity LOW）仓位参考: Max Pain 11 ｜ Call Wall 11（+8.2%，弱）（OI 45） ｜ Put Wall 11（+8.2%，弱）（OI 31）

12-18（Activity LOW）仓位参考: Max Pain 11 ｜ Call Wall 11（+8.2%，弱）（OI 0.2k） ｜ Put Wall 11（+8.2%，弱）（OI 0.1k）

12-24（Activity LOW）仓位参考: Max Pain 12 ｜ Put Wall 11（+8.2%）（OI 72）

📅 事件差分（观察，非因果）: 12-04（4D）ATM IV 103.8% vs 12-11 98.1%（差 +5.7pp）——覆盖 ISM 制造业 PMI、职位空缺(JOLTS) Job Openings 等
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-11-30/NNE_evening.json