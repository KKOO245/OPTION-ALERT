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

🔍 重点速览
🟡 **近现价集中开仓**: 12-04 150C ΔOI +370（距现价 +3.5%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-11 134P ΔOI +5,049 占该期限总 OI 14.4%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）

📦 月度归档提醒：上个月的数据归档已上传 GitHub Releases，请在 D:\git\Option Alert-数据储存 下载解压保存（以后仓库做月度清理时，归档就是完整副本）。


## SOXX

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SOXX: 今开 141.04 → 收盘 144.86（+2.7%） ｜ 今日高 145.72 ｜ 低 139.72 ｜ 昨收 137.91 → 收盘 144.86（+5.0%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-08，窗口结束前不做对错判定）

Options: P/C成交量 3.17 | OI比 2.24 | ATM IV 48.7% | Skew -1.6pp | Term 1.10 | ExpMove ±4.6%（近端） | Rank 80%
量化视角： IV 历史高位（Rank 80%，期权偏贵）｜期限结构正常（Term 1.10）｜Put 保护异常便宜（Skew -1.6pp，Put IV < Call IV）｜当日成交偏 Put（P/C量 3.17）——观察点，非方向信号
   ⇒ Put/Call Volume: 3.17×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 2.24×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 12-04（3D）±4.6% ｜ 12-11（10D）±7.3% ｜ 12-18（17D）±9.3% ｜ 12-24（23D）±10.4%
   ⇒ IV–VIX Spread: +29.4pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 17,981,793 | GEX Change vs 上次快照 3,292,654 | Flip: Primary Flip: 138.81（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 97%（带内） ｜ IV 有效性: VALID 541 / LOW 328 / INVALID 555
结构观察区: Primary Flip 138.81（全链重定价，覆盖 97%）
Call Wall 145（弱结构｜现价低于该位 0.1%）
最近结构参考: Call Wall 145（现价低于该位 0.1%）
量化视角： 正 Gamma（1798万，无历史分位）｜正 Gamma 增强（+329万）｜现价位于 Flip 上方 4.36%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 140（MaxPain，仅结算参考）；上方 145（Call Wall，弱结构）。
• Gamma 区域：切换参考 139（全链重定价，覆盖 97%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-04  C +0.2k / P +0.9k ｜ Activity MEDIUM △ ｜ 3D
12-11  C +1.2k / P +7.2k ｜ Activity HIGH ｜ 10D
12-18  C +18.9k / P +2.4k ｜ Activity HIGH ｜ 17D
12-24  C +94 / P +0.4k ｜ Activity MEDIUM △ ｜ 23D

📆 12-04 Forward Structure
存量OI: C 25.5k / P 57.1k，今日变化ΔOI: C +0.2k / P +0.9k，平值价格ATM: C $3.25 / P $3.40 ｜ ATM IV 48.7%，净 delta 敞口 -24k shares
Top ΔOI: C 150 +370 ｜ C 125 -265
仓位参考: Max Pain 140 ｜ Call Wall 145（+0.1%，弱）（OI 2.3k） ｜ Put Wall 140（-3.4%，弱）（OI 4.2k）
量化解读： 存量 Put 重｜ATM IV 48.7%｜历史 Rank 80%（近端代理）｜IV/RV 0.58×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 23,793 股

📆 12-11 Forward Structure
存量OI: C 11.1k / P 24.0k，今日变化ΔOI: C +1.2k / P +7.2k，平值价格ATM: C $5.37 / P $5.25 ｜ ATM IV 55.6%，净 delta 敞口 -115k shares
Top ΔOI: P 134 +5,049 ｜ P 135 +966 ｜ C 160 +639
仓位参考: Max Pain 135 ｜ Call Wall 147（+1.5%，弱）（OI 1.0k）
量化解读： 存量 Put 重｜ATM IV 55.6%｜历史 Rank 80%（近端代理）｜IV/RV 0.66×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 114,894 股

📆 12-18 Forward Structure
存量OI: C 306.0k / P 215.2k，今日变化ΔOI: C +18.9k / P +2.4k，平值价格ATM: C $6.72 / P $6.70 ｜ ATM IV 58.2%，净 delta 敞口 1.6M shares
Top ΔOI: C 145 +47,846 ｜ C 155 -29,882 ｜ P 120 -3,978
仓位参考: Max Pain 145 ｜ Call Wall 145（+0.1%，弱）（OI 59.0k） ｜ Put Wall 150（+3.5%，弱）（OI 13.6k）
量化解读： 存量 Call 重｜ATM IV 58.2%｜历史 Rank 80%（近端代理）｜IV/RV 0.69×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 1,565,207 股

12-24（MEDIUM △）Top ΔOI: 165P +55
12-24（MEDIUM △）仓位参考: Max Pain 131

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location near_call_concentration | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 3 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-01/SOXX_evening.json