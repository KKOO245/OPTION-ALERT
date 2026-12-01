# 期权晚报 2026-12-01（快照 16:40 ET）

📊 市场环境

SPY $739.05 ｜ QQQ $670.01
VIX 19.26 ↓12.3%（5D -26.9%） ｜ Vol Regime: NORMAL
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

🔍 重点速览: 今日无重点项（机械检查 highlight_v1）

📦 月度归档提醒：上个月的数据归档已上传 GitHub Releases，请在 D:\git\Option Alert-数据储存 下载解压保存（以后仓库做月度清理时，归档就是完整副本）。


## MP

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
MP: 今开 38.18 → 收盘 39.23（+2.8%） ｜ 今日高 40.10 ｜ 低 37.68 ｜ 昨收 37.14 → 收盘 39.23（+5.6%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.15 | OI比 0.43 | ATM IV 71.5% | Skew 9.5pp | Term 0.99 | ExpMove ±14.0%（近端） | Rank 55%
量化视角： IV 中性（Rank 55%）｜期限结构正常（Term 0.99）｜保护溢价显著（Skew 9.5pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.43）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.15×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.43×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-04（3D）±14.0% ｜ 12-11（10D）±14.3% ｜ 12-18（17D）±3.7% ｜ 12-24（23D）±16.0%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 4,962,236 | GEX Change vs 上次快照 -244,699 | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 190 / LOW 39 / INVALID 165
结构观察区: NO_CROSS
量化视角： 正 Gamma（496万，无历史分位）｜正 Gamma 减弱（24万）｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 36（MaxPain，仅结算参考）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-04  C +0 / P +0 ｜ Activity LOW ｜ 3D
12-11  C +0 / P +0 ｜ Activity LOW ｜ 10D
12-18  C +0 / P +0 ｜ Activity LOW ｜ 17D
12-24  C +0 / P +0 ｜ Activity LOW ｜ 23D

📆 12-04 Forward Structure
存量OI: C 3.1k / P 1.3k，今日变化ΔOI: C +0 / P +0，平值价格ATM: C $0.58 / P $4.90 ｜ ATM IV 71.5%，净 delta 敞口 0 shares
仓位参考: Max Pain 36 ｜ Call Wall 40（+2.0%，弱）（OI 0.5k） ｜ Put Wall 42（+7.1%，弱）（OI 0.3k）
量化解读： 存量 Call 重｜ATM IV 71.5%｜历史 Rank 55%（近端代理）｜IV/RV 1.26×（近似）｜净 delta 敞口 正 0 股

12-11（Activity LOW）仓位参考: Max Pain 38 ｜ Call Wall 38（-3.1%，弱）（OI 0.8k） ｜ Put Wall 42（+7.1%）（OI 0.5k）

12-18（Activity LOW）仓位参考: Max Pain 45 ｜ Call Wall 40（+2.0%，弱）（OI 11.8k） ｜ Put Wall 40（+2.0%，弱）（OI 4.6k）

12-24（Activity LOW）仓位参考: Max Pain 40 ｜ Call Wall 43（+9.6%）（OI 0.1k） ｜ Put Wall 38（-3.1%，弱）（OI 97）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-01/MP_evening.json