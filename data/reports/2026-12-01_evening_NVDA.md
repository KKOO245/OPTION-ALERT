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
🟡 **近现价集中开仓**: 12-02 160C ΔOI +9,835（距现价 +2.1%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）

📦 月度归档提醒：上个月的数据归档已上传 GitHub Releases，请在 D:\git\Option Alert-数据储存 下载解压保存（以后仓库做月度清理时，归档就是完整副本）。


## NVDA

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
NVDA: 今开 157.10 → 收盘 156.67（-0.3%） ｜ 今日高 159.98 ｜ 低 155.57 ｜ 昨收 152.55 → 收盘 156.67（+2.7%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-08，窗口结束前不做对错判定）

Options: P/C成交量 0.56 | OI比 0.43 | ATM IV 79.9% | Skew -3.9pp | Term 0.66 | ExpMove ±3.5%（近端） | Rank 91%
量化视角： IV 历史高位（Rank 91%，期权偏贵）｜期限结构倒挂（Term 0.66，近月 IV 高于远月）｜Put 保护异常便宜（Skew -3.9pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.43）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.56×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.43×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-02（1D）±3.5% ｜ 12-04（3D）±6.1% ｜ 12-07（6D）±6.6% ｜ 12-09（8D）±7.7%
   ⇒ IV–VIX Spread: +60.7pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 220,482,249 | GEX Change vs 上次快照 -12,227,981 | Flip: Primary Flip: 144.31（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 1241 / LOW 334 / INVALID 777
结构观察区: Primary Flip 144.31（全链重定价，覆盖 99%）
最近结构参考: Flip 144（现价高于该位 8.6%）
量化视角： 正 Gamma（2.20亿，无历史分位）｜正 Gamma 减弱（1223万）｜现价位于 Flip 上方 8.56%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 148（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 144（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-02  C +116.3k / P +42.5k ｜ Activity HIGH ｜ 1D
12-04  C +82.1k / P +39.8k ｜ Activity HIGH ｜ 3D
12-07  C +21.0k / P +7.1k ｜ Activity HIGH ｜ 6D
12-09  C +6.0k / P +2.1k ｜ Activity HIGH ｜ 8D

📆 12-02 Forward Structure
存量OI: C 214.9k / P 92.0k，今日变化ΔOI: C +116.3k / P +42.5k，平值价格ATM: C $2.20 / P $3.30 ｜ ATM IV 79.9%，净 delta 敞口 3.5M shares
Top ΔOI: C 160 +9,835 ｜ C 167 +9,600
仓位参考: Max Pain 148 ｜ Call Wall 167.5（+6.9%，弱）（OI 20.8k） ｜ Put Wall 145（-7.4%，弱）（OI 7.0k）
量化解读： 存量 Call 重｜ATM IV 79.9%｜历史 Rank 91%（近端代理）｜IV/RV 0.65×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 3,518,331 股

📆 12-04 Forward Structure
存量OI: C 543.8k / P 367.0k，今日变化ΔOI: C +82.1k / P +39.8k，平值价格ATM: C $4.20 / P $5.30 ｜ ATM IV 84.8%，净 delta 敞口 1.5M shares
Top ΔOI: C 170 +9,089 ｜ C 160 +8,545 ｜ C 172 +8,288
仓位参考: Max Pain 150 ｜ Call Wall 160（+2.1%）（OI 62.3k） ｜ Put Wall 150（-4.3%，弱）（OI 11.9k）
量化解读： 存量 Call 重｜ATM IV 84.8%｜历史 Rank 91%（近端代理）｜IV/RV 0.69×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 1,488,569 股

📆 12-07 Forward Structure
存量OI: C 47.6k / P 19.9k，今日变化ΔOI: C +21.0k / P +7.1k，平值价格ATM: C $4.56 / P $5.80 ｜ ATM IV 65.2%，净 delta 敞口 402k shares
Top ΔOI: C 180 +5,299 ｜ C 160 +2,252 ｜ C 155 +2,134
仓位参考: Max Pain 150 ｜ Call Wall 160（+2.1%，弱）（OI 4.9k） ｜ Put Wall 150（-4.3%，弱）（OI 1.6k）
量化解读： 存量 Call 重｜ATM IV 65.2%｜历史 Rank 91%（近端代理）｜IV/RV 0.53×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 402,282 股

📆 12-09 Forward Structure
存量OI: C 13.5k / P 7.9k，今日变化ΔOI: C +6.0k / P +2.1k，平值价格ATM: C $5.45 / P $6.65 ｜ ATM IV 62.6%，净 delta 敞口 142k shares
Top ΔOI: C 160 +1,771 ｜ C 165 +1,124
仓位参考: Max Pain 152 ｜ Call Wall 160（+2.1%，弱）（OI 2.1k） ｜ Put Wall 142（-9.4%，弱）（OI 1.1k）
量化解读： 存量 Call 重｜ATM IV 62.6%｜历史 Rank 91%（近端代理）｜IV/RV 0.51×（近似）｜净 delta 敞口 正 142,051 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime DOWN | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-01/NVDA_evening.json