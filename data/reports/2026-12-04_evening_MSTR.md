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
🟡 **事件差分**: 12-11 ATM IV 152.5% vs 12-18 140.8%（差 +11.7pp）
   ⇒ 覆盖事件的期限隐含波动相对相邻期限偏高（观察，非因果）
🔵 **期限 OI 集中**: 12-11 80C ΔOI +33,288 占该期限总 OI 13.6%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）

📌 周末待办：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull
• 数据归档：明天（周六）10:30 自动运行，请保持电脑开机；若未自动运行，手动执行：D:\git\python\python.exe C:\Users\Kody\Documents\Codex\2026-08-17\xian\work\OPTION-ALERT\scripts\archive_eod.py


## MSTR

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
MSTR: 今开 70.38 → 收盘 64.40（-8.5%） ｜ 今日高 70.86 ｜ 低 63.53 ｜ 昨收 70.96 → 收盘 64.40（-9.2%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-11，窗口结束前不做对错判定）

Options: P/C成交量 1.49 | OI比 0.76 | ATM IV 232.5% | Skew 53.9pp | Term 0.55 | ExpMove ±17.0%（近端） | Rank 100%
量化视角： IV 历史高位（Rank 100%，期权偏贵）｜期限结构倒挂（Term 0.55，近月 IV 高于远月）｜保护溢价显著（Skew 53.9pp，Put 明显贵于 Call）｜⚠️ 重点观察：存量 Call 重（OI比 0.76）+ 当日成交偏 Put（P/C量 1.49）——结构背离，买/卖方向不可观测——观察点，非方向信号
   ⇒ Put/Call Volume: 1.49×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 0.76×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-11（7D）±17.0% ｜ 12-18（14D）±21.8% ｜ 12-24（20D）±24.7% ｜ 12-31（27D）±27.9%
   ⇒ IV–VIX Spread: +210.8pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -25,572,314 | GEX Change vs 上次快照 -14,800,836 | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 86%（带内） ｜ IV 有效性: VALID 423 / LOW 152 / INVALID 465
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: NO_CROSS
量化视角： 负 Gamma（2557万，无历史分位）｜负 Gamma 加深（1480万）｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 79（MaxPain，仅结算参考）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-11  C +86.0k / P +38.6k ｜ Activity HIGH ｜ 7D
12-18  C +6.7k / P +1.0k ｜ Activity MEDIUM △ ｜ 14D
12-24  C +2.4k / P +5.6k ｜ Activity HIGH ｜ 20D
12-31  C +5.9k / P +4.7k ｜ Activity HIGH ｜ 27D

📆 12-11 Forward Structure
存量OI: C 123.0k / P 122.1k，今日变化ΔOI: C +86.0k / P +38.6k，平值价格ATM: C $5.71 / P $5.25 ｜ ATM IV 152.5%，净 delta 敞口 204k shares
Top ΔOI: C 80 +33,288 ｜ C 75 +29,959 ｜ P 68 +8,058
仓位参考: Max Pain 75 ｜ Put Wall 60（-6.8%，弱）（OI 12.3k）
量化解读： 存量两侧均衡｜ATM IV 152.5%｜历史 Rank 100%（近端代理）｜IV/RV 1.60×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 204,047 股

12-18（MEDIUM △）Top ΔOI: 45P -4,570 ｜ 30P -4,238
12-18（MEDIUM △）仓位参考: Max Pain 90 ｜ Put Wall 70（+8.7%，弱）（OI 17.9k）

📆 12-24 Forward Structure
存量OI: C 12.1k / P 31.0k，今日变化ΔOI: C +2.4k / P +5.6k，平值价格ATM: C $7.54 / P $8.35 ｜ ATM IV 132.4%，净 delta 敞口 -11k shares
Top ΔOI: P 60 +1,995 ｜ P 45 +1,011 ｜ P 30 +574
仓位参考: Max Pain 95 ｜ Put Wall 60（-6.8%，弱）（OI 5.0k）
量化解读： 存量 Put 重｜ATM IV 132.4%｜历史 Rank 100%（近端代理）｜IV/RV 1.39×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 10,796 股

📆 12-31 Forward Structure
存量OI: C 16.0k / P 38.0k，今日变化ΔOI: C +5.9k / P +4.7k，平值价格ATM: C $8.70 / P $9.30 ｜ ATM IV 127.5%，净 delta 敞口 6k shares
Top ΔOI: P 50 +2,327 ｜ C 120 +2,295 ｜ P 45 +897
仓位参考: Max Pain 90
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 127.5%｜历史 Rank 100%（近端代理）｜IV/RV 1.34×（近似）｜净 delta 敞口 正 6,451 股

📅 事件差分（观察，非因果）: 12-11（7D）ATM IV 152.5% vs 12-18 140.8%（差 +11.7pp）——覆盖 Non Farm Payrolls、失业率、密歇根消费者信心 Consumer Sentiment Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime DOWN | Location ? | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-04/MSTR_evening.json