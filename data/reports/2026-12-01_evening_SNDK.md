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
🔴 **Gamma Regime 切换**: NEGATIVE → POSITIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）
🟡 **事件差分**: 12-04 ATM IV 129.3% vs 12-11 115.5%（差 +13.8pp）
   ⇒ 覆盖事件的期限隐含波动相对相邻期限偏高（观察，非因果）
🟡 **近现价集中开仓**: 12-18 93P ΔOI -1,728（距现价 -0.1%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）

📦 月度归档提醒：上个月的数据归档已上传 GitHub Releases，请在 D:\git\Option Alert-数据储存 下载解压保存（以后仓库做月度清理时，归档就是完整副本）。


## SNDK

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SNDK: 今开 89.56 → 收盘 93.87（+4.8%） ｜ 今日高 94.15 ｜ 低 85.26 ｜ 昨收 89.83 → 收盘 93.87（+4.5%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-08，窗口结束前不做对错判定）

Options: P/C成交量 0.47 | OI比 0.53 | ATM IV 129.3% | Skew -0.6pp | Term 0.76 | ExpMove ±9.5%（近端） | Rank 82%
量化视角： IV 历史高位（Rank 82%，期权偏贵）｜期限结构倒挂（Term 0.76，近月 IV 高于远月）｜Put 保护异常便宜（Skew -0.6pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.53）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.47×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.53×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-04（3D）±9.5% ｜ 12-11（10D）±15.0% ｜ 12-18（17D）±18.6% ｜ 12-24（23D）±20.7%
   ⇒ IV–VIX Spread: +110.0pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 5,658,790 | GEX Change vs 上次快照 11,057,896 | Flip: Primary Flip: 91.56（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 1099 / LOW 684 / INVALID 687
结构观察区: Primary Flip 91.56（全链重定价，覆盖 100%）
最近结构参考: Flip 92（现价高于该位 2.5%）
量化视角： 正 Gamma（566万，无历史分位）｜由负转正（+1106万）｜现价位于 Flip 上方 2.53%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 90（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 92（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-04  C +30.2k / P +24.4k ｜ Activity HIGH ｜ 3D
12-11  C +11.3k / P +5.7k ｜ Activity HIGH ｜ 10D
12-18  C +5.4k / P -0.8k ｜ Activity MEDIUM △ ｜ 17D
12-24  C +1.8k / P +1.3k ｜ Activity HIGH ｜ 23D

📆 12-04 Forward Structure
存量OI: C 206.2k / P 109.5k，今日变化ΔOI: C +30.2k / P +24.4k，平值价格ATM: C $4.50 / P $4.44 ｜ ATM IV 129.3%，净 delta 敞口 404k shares
Top ΔOI: C 75 +5,666 ｜ P 110 +5,388 ｜ C 100 +3,792
仓位参考: Max Pain 90 ｜ Call Wall 100（+6.5%）（OI 13.2k） ｜ Put Wall 90（-4.1%，弱）（OI 4.7k）
量化解读： 存量 Call 重｜ATM IV 129.3%｜历史 Rank 82%（近端代理）｜IV/RV 0.16×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 404,319 股

📆 12-11 Forward Structure
存量OI: C 82.3k / P 51.2k，今日变化ΔOI: C +11.3k / P +5.7k，平值价格ATM: C $7.10 / P $7.00 ｜ ATM IV 115.5%，净 delta 敞口 -31k shares
Top ΔOI: C 120 +7,385 ｜ P 73 +2,090 ｜ C 85 -1,801
仓位参考: Max Pain 96 ｜ Call Wall 100（+6.5%，弱）（OI 2.2k）
量化解读： 存量 Call 重｜ATM IV 115.5%｜历史 Rank 82%（近端代理）｜IV/RV 0.14×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 30,833 股

12-18（MEDIUM △）Top ΔOI: 110C +2,470 ｜ 93P -1,728
12-18（MEDIUM △）仓位参考: Max Pain 104 ｜ Call Wall 100（+6.5%，弱）（OI 9.6k） ｜ Put Wall 87.5（-6.8%，弱）（OI 24.6k）

📆 12-24 Forward Structure
存量OI: C 34.6k / P 29.0k，今日变化ΔOI: C +1.8k / P +1.3k，平值价格ATM: C $9.60 / P $9.80 ｜ ATM IV 103.0%，净 delta 敞口 29k shares
Top ΔOI: P 77 +869 ｜ C 103 +364 ｜ C 120 +272
仓位参考: Max Pain 106 ｜ Put Wall 87.5（-6.8%，弱）（OI 1.8k）
量化解读： 存量 Call 重｜ATM IV 103.0%｜历史 Rank 82%（近端代理）｜IV/RV 0.13×（近似）｜净 delta 敞口 正 28,540 股

📅 事件差分（观察，非因果）: 12-04（3D）ATM IV 129.3% vs 12-11 115.5%（差 +13.8pp）——覆盖 ISM 制造业 PMI、职位空缺(JOLTS) Job Openings 等
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 3 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-01/SNDK_evening.json