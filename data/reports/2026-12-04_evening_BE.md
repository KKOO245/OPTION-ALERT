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
🔴 **Gamma Regime 切换**: POSITIVE → NEGATIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）

📌 周末待办：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull
• 数据归档：明天（周六）10:30 自动运行，请保持电脑开机；若未自动运行，手动执行：D:\git\python\python.exe C:\Users\Kody\Documents\Codex\2026-08-17\xian\work\OPTION-ALERT\scripts\archive_eod.py


## BE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
BE: 今开 214.97 → 收盘 215.51（+0.3%） ｜ 今日高 221.11 ｜ 低 208.82 ｜ 昨收 227.18 → 收盘 215.51（-5.1%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-11，窗口结束前不做对错判定）

Options: P/C成交量 0.71 | OI比 0.90 | ATM IV 166.2% | Skew 16.2pp | Term 0.55 | ExpMove ±11.2%（近端） | Rank 94%
量化视角： IV 历史高位（Rank 94%，期权偏贵）｜期限结构倒挂（Term 0.55，近月 IV 高于远月）｜保护溢价显著（Skew 16.2pp，Put 明显贵于 Call）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.71×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.90×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-11（7D）±11.2% ｜ 12-18（14D）±15.7% ｜ 12-24（20D）±17.5% ｜ 12-31（27D）±19.0%
   ⇒ IV–VIX Spread: +144.5pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) 3,070,879 | GEX Change vs 上次快照 -1,451,321 | Flip: Primary Flip: 203.18（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 87%（带内） ｜ IV 有效性: VALID 529 / LOW 131 / INVALID 362
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 203.18（全链重定价，覆盖 87%）
最近结构参考: Flip 203（现价高于该位 6.1%）
量化视角： 正 Gamma（307万，无历史分位）｜正 Gamma 减弱（145万）｜现价位于 Flip 上方 6.07%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 200（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 203（全链重定价，覆盖 87%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-11  C +3.0k / P +1.5k ｜ Activity HIGH ｜ 7D
12-18  C +1.2k / P +0.6k ｜ Activity MEDIUM △ ｜ 14D
12-24  C +0.1k / P +0.3k ｜ Activity MEDIUM △ ｜ 20D
12-31  C +0.5k / P +0.4k ｜ Activity HIGH ｜ 27D

📆 12-11 Forward Structure
存量OI: C 19.1k / P 15.2k，今日变化ΔOI: C +3.0k / P +1.5k，平值价格ATM: C $12.36 / P $11.75 ｜ ATM IV 100.5%，净 delta 敞口 11k shares
Top ΔOI: C 250 +951 ｜ C 230 +844 ｜ C 235 +315
仓位参考: Max Pain 200 ｜ Call Wall 230（+6.7%，弱）（OI 1.8k） ｜ Put Wall 225（+4.4%，弱）（OI 0.8k）
量化解读： 存量 Call 重｜ATM IV 100.5%｜历史 Rank 94%（近端代理）｜IV/RV 0.73×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 11,215 股

12-18（MEDIUM △）Top ΔOI: 210P +622 ｜ 150P -588
12-18（MEDIUM △）仓位参考: Max Pain 200 ｜ Call Wall 200（-7.2%，弱）（OI 5.5k） ｜ Put Wall 200（-7.2%，弱）（OI 7.1k）

12-24（MEDIUM △）Top ΔOI: 200P +135 ｜ 225P +48
12-24（MEDIUM △）仓位参考: Max Pain 180 ｜ Call Wall 200（-7.2%，弱）（OI 0.4k） ｜ Put Wall 200（-7.2%，弱）（OI 0.3k）

📆 12-31 Forward Structure
存量OI: C 9.5k / P 4.2k，今日变化ΔOI: C +0.5k / P +0.4k，平值价格ATM: C $20.84 / P $20.20 ｜ ATM IV 90.7%，净 delta 敞口 -7k shares
Top ΔOI: C 255 +301 ｜ P 250 +123
仓位参考: Max Pain 190 ｜ Call Wall 220（+2.1%，弱）（OI 0.7k） ｜ Put Wall 200（-7.2%，弱）（OI 0.3k）
量化解读： 存量 Call 重｜ATM IV 90.7%｜历史 Rank 94%（近端代理）｜IV/RV 0.66×（近似）｜净 delta 敞口 负 6,575 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime RANGE | Location above_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-04/BE_evening.json