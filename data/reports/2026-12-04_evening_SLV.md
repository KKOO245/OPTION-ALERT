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
🟡 **近现价集中开仓**: 12-07 43C ΔOI +952（距现价 +3.1%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）

📌 周末待办：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull
• 数据归档：明天（周六）10:30 自动运行，请保持电脑开机；若未自动运行，手动执行：D:\git\python\python.exe C:\Users\Kody\Documents\Codex\2026-08-17\xian\work\OPTION-ALERT\scripts\archive_eod.py


## SLV

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SLV: 今开 40.82 → 收盘 41.72（+2.2%） ｜ 今日高 41.93 ｜ 低 40.66 ｜ 昨收 41.53 → 收盘 41.72（+0.5%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-11，窗口结束前不做对错判定）

Options: P/C成交量 0.36 | OI比 0.30 | ATM IV 55.4% | Skew -14.0pp | Term 0.87 | ExpMove ±2.8%（近端） | Rank 86%
量化视角： IV 历史高位（Rank 86%，期权偏贵）｜期限结构倒挂（Term 0.87，近月 IV 高于远月）｜Put 保护异常便宜（Skew -14.0pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.30）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.36×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.30×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-07（3D）±2.8% ｜ 12-09（5D）±4.8% ｜ 12-11（7D）±6.2% ｜ 12-14（10D）±6.5%
   ⇒ IV–VIX Spread: +33.8pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 48,784,405 | GEX Change vs 上次快照 -15,012,627 | Flip: Primary Flip: 38.73（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 86%（带内） ｜ IV 有效性: VALID 759 / LOW 178 / INVALID 819
结构观察区: Primary Flip 38.73（全链重定价，覆盖 86%）
最近结构参考: Flip 39（现价高于该位 7.7%）
量化视角： 正 Gamma（4878万，无历史分位）｜正 Gamma 减弱（1501万）｜现价位于 Flip 上方 7.72%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 40（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 39（全链重定价，覆盖 86%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-07  C +2.5k / P +1.7k ｜ Activity HIGH ｜ 3D
12-09  C +2.7k / P +1.1k ｜ Activity HIGH ｜ 5D
12-11  C +1.3k / P +4.7k ｜ Activity HIGH ｜ 7D
12-14  C +1.0k / P +0.9k ｜ Activity HIGH ｜ 10D

📆 12-07 Forward Structure
存量OI: C 13.8k / P 9.5k，今日变化ΔOI: C +2.5k / P +1.7k，平值价格ATM: C $0.69 / P $0.47 ｜ ATM IV 39.3%，净 delta 敞口 -33k shares
Top ΔOI: C 43 +952 ｜ P 40 +637 ｜ C 43 +624
仓位参考: Max Pain 38 ｜ Call Wall 42（+0.7%，弱）（OI 2.1k） ｜ Put Wall 40（-4.1%，弱）（OI 0.8k）
量化解读： 存量 Call 重｜ATM IV 39.3%｜历史 Rank 86%（近端代理）｜IV/RV 0.73×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 33,101 股

📆 12-09 Forward Structure
存量OI: C 8.4k / P 6.0k，今日变化ΔOI: C +2.7k / P +1.1k，平值价格ATM: C $1.11 / P $0.87 ｜ ATM IV 50.8%，净 delta 敞口 30k shares
Top ΔOI: C 45 +563 ｜ C 44 +536 ｜ C 43 +525
仓位参考: Max Pain 39 ｜ Call Wall 43.5（+4.3%，弱）（OI 0.8k） ｜ Put Wall 39（-6.5%，弱）（OI 0.6k）
量化解读： 存量 Call 重｜ATM IV 50.8%｜历史 Rank 86%（近端代理）｜IV/RV 0.94×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 30,197 股

📆 12-11 Forward Structure
存量OI: C 84.8k / P 41.7k，今日变化ΔOI: C +1.3k / P +4.7k，平值价格ATM: C $1.41 / P $1.16 ｜ ATM IV 55.2%，净 delta 敞口 -340k shares
Top ΔOI: C 40 -2,804 ｜ C 42 -2,482
仓位参考: Max Pain 40 ｜ Call Wall 42（+0.7%，弱）（OI 6.4k） ｜ Put Wall 40（-4.1%）（OI 10.8k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 55.2%｜历史 Rank 86%（近端代理）｜IV/RV 1.03×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 340,480 股

📆 12-14 Forward Structure
存量OI: C 3.3k / P 3.7k，今日变化ΔOI: C +1.0k / P +0.9k，平值价格ATM: C $1.48 / P $1.25 ｜ ATM IV 50.5%，净 delta 敞口 18k shares
Top ΔOI: C 43 +266 ｜ P 40 +236 ｜ C 42 +186
仓位参考: Max Pain 40 ｜ Call Wall 42（+0.7%，弱）（OI 0.4k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 50.5%｜历史 Rank 86%（近端代理）｜IV/RV 0.94×（近似）｜净 delta 敞口 正 18,435 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 3 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-04/SLV_evening.json