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
🟡 **近现价集中开仓**: 12-31 135P ΔOI +7,916（距现价 -1.9%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-31 135P ΔOI +7,916 占该期限总 OI 23.2%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）

📌 周末待办：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull
• 数据归档：明天（周六）10:30 自动运行，请保持电脑开机；若未自动运行，手动执行：D:\git\python\python.exe C:\Users\Kody\Documents\Codex\2026-08-17\xian\work\OPTION-ALERT\scripts\archive_eod.py


## SOXX

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SOXX: 今开 139.87 → 收盘 137.60（-1.6%） ｜ 今日高 140.28 ｜ 低 136.39 ｜ 昨收 147.30 → 收盘 137.60（-6.6%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-11，窗口结束前不做对错判定）

Options: P/C成交量 0.92 | OI比 2.05 | ATM IV 168.5% | Skew -85.3pp | Term 0.33 | ExpMove ±7.5%（近端） | Rank 100%
量化视角： IV 历史高位（Rank 100%，期权偏贵）｜期限结构倒挂（Term 0.33，近月 IV 高于远月）｜Put 保护异常便宜（Skew -85.3pp，Put IV < Call IV）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.92×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 2.05×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 12-11（7D）±7.5% ｜ 12-18（14D）±9.9% ｜ 12-24（20D）±11.5% ｜ 12-31（27D）±12.4%
   ⇒ IV–VIX Spread: +146.9pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) 2,983,866 | GEX Change vs 上次快照 7,699,480 | Flip: Primary Flip: 136.54（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 90%（带内） ｜ IV 有效性: VALID 502 / LOW 245 / INVALID 695
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 136.54（全链重定价，覆盖 90%）
Call Wall 145（弱结构｜现价低于该位 5.1%）
最近结构参考: Flip 137（现价高于该位 0.8%）
量化视角： 正 Gamma（298万，无历史分位）｜由负转正（+770万）｜现价位于 Flip 上方 0.78%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 140（MaxPain，仅结算参考） / 145（Call Wall，弱结构）。
• Gamma 区域：切换参考 137（全链重定价，覆盖 90%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-11  C +1.6k / P +1.9k ｜ Activity HIGH ｜ 7D
12-18  C +3.7k / P +2.7k ｜ Activity MEDIUM △ ｜ 14D
12-24  C +0.5k / P +45 ｜ Activity HIGH ｜ 20D
12-31  C +0.8k / P +8.3k ｜ Activity HIGH ｜ 27D

📆 12-11 Forward Structure
存量OI: C 15.2k / P 33.1k，今日变化ΔOI: C +1.6k / P +1.9k，平值价格ATM: C $5.50 / P $4.88 ｜ ATM IV 65.4%，净 delta 敞口 -97k shares
Top ΔOI: P 145 +919 ｜ C 148 +595
仓位参考: Max Pain 140 ｜ Call Wall 135（-1.9%）（OI 2.7k） ｜ Put Wall 134（-2.6%）（OI 10.1k）
量化解读： 存量 Put 重｜ATM IV 65.4%｜历史 Rank 100%（近端代理）｜IV/RV 0.78×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 97,266 股

12-18（MEDIUM △）Top ΔOI: 130P +2,720 ｜ 155C +1,708
12-18（MEDIUM △）仓位参考: Max Pain 145 ｜ Call Wall 145（+5.4%，弱）（OI 58.8k） ｜ Put Wall 130（-5.5%，弱）（OI 14.9k）

📆 12-24 Forward Structure
存量OI: C 17.6k / P 14.9k，今日变化ΔOI: C +0.5k / P +45，平值价格ATM: C $8.00 / P $7.80 ｜ ATM IV 61.1%，净 delta 敞口 5k shares
Top ΔOI: P 130 -120 ｜ P 129 +77
仓位参考: Max Pain 131 ｜ Call Wall 131（-4.8%）（OI 10.0k）
量化解读： 存量 Call 重｜ATM IV 61.1%｜历史 Rank 100%（近端代理）｜IV/RV 0.73×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 4,510 股

📆 12-31 Forward Structure
存量OI: C 13.6k / P 20.5k，今日变化ΔOI: C +0.8k / P +8.3k，平值价格ATM: C $7.55 / P $9.50 ｜ ATM IV 55.7%，净 delta 敞口 -330k shares
Top ΔOI: P 135 +7,916 ｜ C 148 +244 ｜ P 146 +227
仓位参考: Max Pain 140 ｜ Call Wall 145（+5.4%，弱）（OI 3.2k） ｜ Put Wall 135（-1.9%）（OI 15.5k）
量化解读： 存量 Put 重｜ATM IV 55.7%｜历史 Rank 100%（近端代理）｜IV/RV 0.67×（近似）｜净 delta 敞口 负 329,780 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime DOWN | Location above_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-04/SOXX_evening.json