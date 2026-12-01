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


## USAR

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
USAR: 今开 6.82 → 收盘 7.29（+6.9%） ｜ 今日高 7.51 ｜ 低 6.66 ｜ 昨收 6.75 → 收盘 7.29（+8.0%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.06 | OI比 0.56 | ATM IV 111.8% | Skew 15.0pp | Term 0.93 | ExpMove ±17.0%（近端） | Rank 43%
量化视角： IV 中性（Rank 43%）｜期限结构正常（Term 0.93）｜保护溢价显著（Skew 15.0pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.56）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.06×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.56×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-04（3D）±17.0% ｜ 12-11（10D）±21.3% ｜ 12-18（17D）±23.6% ｜ 12-24（23D）±23.1%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -852,176 | GEX Change vs 上次快照 107,545 | Flip: Primary Flip: 8.04（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 183 / LOW 67 / INVALID 88
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 8.04（全链重定价，覆盖 100%）
最近结构参考: Flip 8（现价低于该位 9.3%）
量化视角： 负 Gamma（85万，无历史分位）｜负 Gamma 缓解（+11万）｜现价位于 Flip 下方 9.29%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 8（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 8（全链重定价，覆盖 100%）。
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
存量OI: C 4.1k / P 2.3k，今日变化ΔOI: C +0 / P +0，平值价格ATM: C $0.33 / P $0.91 ｜ ATM IV 111.8%，净 delta 敞口 0 shares
仓位参考: Max Pain 8 ｜ Call Wall 8（+9.7%，弱）（OI 0.3k） ｜ Put Wall 7（-4.0%）（OI 0.6k）
量化解读： 存量 Call 重｜ATM IV 111.8%｜历史 Rank 43%（近端代理）｜IV/RV 1.21×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 0 股

12-11（Activity LOW）仓位参考: Max Pain 8 ｜ Put Wall 8（+9.7%，弱）（OI 0.2k）

12-18（Activity LOW）仓位参考: Max Pain 10 ｜ Put Wall 8（+9.7%，弱）（OI 10.8k）

12-24（Activity LOW）仓位参考: Max Pain 8 ｜ Call Wall 8（+9.7%）（OI 0.7k） ｜ Put Wall 7（-4.0%，弱）（OI 80）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-01/USAR_evening.json