# 期权晚报 2026-12-04（快照 16:40 ET）

📊 市场环境

SPY $728.08 ｜ QQQ $654.41
VIX 21.67 ↑17.4%（5D -9.0%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 39.8（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据来源：全部更新自 2026-12-04

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周五 12-04 08:30　【高】Non Farm Payrolls　预测 90 ｜ 实际 -6 ｜ 前值 144　✅ 今日已公布
- 周五 12-04 08:30　【高】失业率　预测 4.1 ｜ 实际 4 ｜ 前值 4.1　✅ 今日已公布
- 周五 12-04 10:00　【高】密歇根消费者信心 Consumer Sentiment Prel　预测 53 ｜ 实际 55.7 ｜ 前值 51　✅ 今日已公布

🔍 重点速览
🔴 **Gamma Regime 切换**: NEGATIVE → POSITIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）
🟡 **近现价集中开仓**: 12-18 100C ΔOI +891（距现价 -1.6%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **Flip 状态**: CONDITIONAL（Candidates: 96.9）｜ Primary: N/A
   ⇒ Top-3 近似 + 有效覆盖待盘点，Gamma 层不作方向/强度解读

📌 周末待办：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull
• 数据归档：明天（周六）10:30 自动运行，请保持电脑开机；若未自动运行，手动执行：D:\git\python\python.exe C:\Users\Kody\Documents\Codex\2026-08-17\xian\work\OPTION-ALERT\scripts\archive_eod.py


## NBIS

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
NBIS: 今开 106.81 → 收盘 101.65（-4.8%） ｜ 今日高 107.30 ｜ 低 99.50 ｜ 昨收 114.85 → 收盘 101.65（-11.5%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-11，窗口结束前不做对错判定）

Options: P/C成交量 0.66 | OI比 0.74 | ATM IV 241.1% | Skew -4.7pp | Term 0.47 | ExpMove ±13.5%（近端） | Rank 100%
量化视角： IV 历史高位（Rank 100%，期权偏贵）｜期限结构倒挂（Term 0.47，近月 IV 高于远月）｜Put 保护异常便宜（Skew -4.7pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.74）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.66×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.74×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-11（7D）±13.5% ｜ 12-18（14D）±18.9% ｜ 12-24（20D）±21.1% ｜ 12-31（27D）±23.9%
   ⇒ IV–VIX Spread: +219.4pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 2,324,723 | GEX Change vs 上次快照 -3,422,322 | Flip: Candidates 96.85 ｜ Primary: N/A（CONDITIONAL）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 76%（带内） ｜ IV 有效性: VALID 477 / LOW 95 / INVALID 286
结构观察区: ≈97（全链重定价，覆盖 76%，CONDITIONAL）
最近结构参考: Flip 97（现价高于该位 5.0%）
量化视角： 正 Gamma（232万，无历史分位）｜正 Gamma 减弱（342万）｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 100（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 97（全链重定价，覆盖 76%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-11  C +2.8k / P +3.3k ｜ Activity HIGH ｜ 7D
12-18  C +2.5k / P +2.2k ｜ Activity MEDIUM △ ｜ 14D
12-24  C +0.5k / P +0.2k ｜ Activity HIGH ｜ 20D
12-31  C +1.6k / P +0.2k ｜ Activity HIGH ｜ 27D

📆 12-11 Forward Structure
存量OI: C 26.7k / P 25.3k，今日变化ΔOI: C +2.8k / P +3.3k，平值价格ATM: C $6.75 / P $6.95 ｜ ATM IV 122.7%，净 delta 敞口 -177k shares
Top ΔOI: C 115 -1,253
仓位参考: Max Pain 105 ｜ Call Wall 110（+8.2%，弱）（OI 1.5k） ｜ Put Wall 100（-1.6%，弱）（OI 2.0k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 122.7%｜历史 Rank 100%（近端代理）｜IV/RV 0.78×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 177,017 股

12-18（MEDIUM △）Top ΔOI: 100C +891 ｜ 70P +867
12-18（MEDIUM △）仓位参考: Max Pain 125 ｜ Call Wall 100（-1.6%，弱）（OI 4.9k） ｜ Put Wall 100（-1.6%，弱）（OI 3.7k）

📆 12-24 Forward Structure
存量OI: C 10.8k / P 6.4k，今日变化ΔOI: C +0.5k / P +0.2k，平值价格ATM: C $11.80 / P $9.70 ｜ ATM IV 114.6%，净 delta 敞口 4k shares
Top ΔOI: C 120 +170 ｜ P 105 +159 ｜ C 125 +129
仓位参考: Max Pain 110 ｜ Call Wall 110（+8.2%，弱）（OI 0.6k） ｜ Put Wall 100（-1.6%，弱）（OI 0.5k）
量化解读： 存量 Call 重｜ATM IV 114.6%｜历史 Rank 100%（近端代理）｜IV/RV 0.73×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 3,585 股

📆 12-31 Forward Structure
存量OI: C 11.8k / P 6.0k，今日变化ΔOI: C +1.6k / P +0.2k，平值价格ATM: C $13.50 / P $10.80 ｜ ATM IV 112.9%，净 delta 敞口 22k shares
Top ΔOI: C 145 +296
仓位参考: Max Pain 105 ｜ Call Wall 110（+8.2%，弱）（OI 1.0k） ｜ Put Wall 100（-1.6%，弱）（OI 0.3k）
量化解读： 存量 Call 重｜ATM IV 112.9%｜历史 Rank 100%（近端代理）｜IV/RV 0.72×（近似）｜净 delta 敞口 正 22,466 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime DOWN | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-04/NBIS_evening.json