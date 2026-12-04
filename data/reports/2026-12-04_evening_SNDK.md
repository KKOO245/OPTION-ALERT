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
🟡 **近现价集中开仓**: 12-11 105C ΔOI +2,362（距现价 +2.5%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）

📌 周末待办：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull
• 数据归档：明天（周六）10:30 自动运行，请保持电脑开机；若未自动运行，手动执行：D:\git\python\python.exe C:\Users\Kody\Documents\Codex\2026-08-17\xian\work\OPTION-ALERT\scripts\archive_eod.py


## SNDK

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SNDK: 今开 96.68 → 收盘 102.46（+6.0%） ｜ 今日高 106.48 ｜ 低 96.45 ｜ 昨收 101.12 → 收盘 102.46（+1.3%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-11，窗口结束前不做对错判定）

Options: P/C成交量 0.54 | OI比 0.59 | ATM IV 145.6% | Skew -11.4pp | Term 0.73 | ExpMove ±14.0%（近端） | Rank 89%
量化视角： IV 历史高位（Rank 89%，期权偏贵）｜期限结构倒挂（Term 0.73，近月 IV 高于远月）｜Put 保护异常便宜（Skew -11.4pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.59）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.54×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.59×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-11（7D）±14.0% ｜ 12-18（14D）±18.6% ｜ 12-24（20D）±20.9% ｜ 12-31（27D）±23.4%
   ⇒ IV–VIX Spread: +123.9pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 21,119,869 | GEX Change vs 上次快照 -12,743,249 | Flip: Primary Flip: 91.88（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 81%（带内） ｜ IV 有效性: VALID 1008 / LOW 515 / INVALID 951
结构观察区: Primary Flip 91.88（全链重定价，覆盖 81%）
Call Wall 110（弱结构｜现价低于该位 6.9%）
最近结构参考: Call Wall 110（现价低于该位 6.9%）
量化视角： 正 Gamma（2112万，无历史分位）｜正 Gamma 减弱（1274万）｜现价位于 Flip 上方 11.52%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 92（MaxPain，仅结算参考）；上方 110（Call Wall，弱结构）。
• Gamma 区域：切换参考 92（全链重定价，覆盖 81%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-11  C +11.0k / P +8.2k ｜ Activity HIGH ｜ 7D
12-18  C +5.2k / P +0.4k ｜ Activity MEDIUM △ ｜ 14D
12-24  C +2.2k / P +0.3k ｜ Activity HIGH ｜ 20D
12-31  C +1.2k / P +1.0k ｜ Activity HIGH ｜ 27D

📆 12-11 Forward Structure
存量OI: C 118.0k / P 69.0k，今日变化ΔOI: C +11.0k / P +8.2k，平值价格ATM: C $7.20 / P $7.16 ｜ ATM IV 126.6%，净 delta 敞口 74k shares
Top ΔOI: C 110 +7,087 ｜ C 105 +2,362 ｜ C 90 -1,830
仓位参考: Max Pain 95 ｜ Call Wall 110（+7.4%）（OI 14.7k） ｜ Put Wall 100（-2.4%，弱）（OI 2.4k）
量化解读： 存量 Call 重｜ATM IV 126.6%｜历史 Rank 89%（近端代理）｜IV/RV 0.16×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 74,162 股

12-18（MEDIUM △）Top ΔOI: 110C -2,935 ｜ 175C +2,660
12-18（MEDIUM △）仓位参考: Max Pain 102 ｜ Call Wall 100（-2.4%，弱）（OI 12.7k） ｜ Put Wall 100（-2.4%，弱）（OI 8.8k）

📆 12-24 Forward Structure
存量OI: C 39.7k / P 31.4k，今日变化ΔOI: C +2.2k / P +0.3k，平值价格ATM: C $10.60 / P $10.85 ｜ ATM IV 112.4%，净 delta 敞口 23k shares
Top ΔOI: C 140 +880 ｜ C 160 +745
仓位参考: Max Pain 103 ｜ Put Wall 100（-2.4%，弱）（OI 0.6k）
量化解读： 存量 Call 重｜ATM IV 112.4%｜历史 Rank 89%（近端代理）｜IV/RV 0.14×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 22,822 股

📆 12-31 Forward Structure
存量OI: C 49.0k / P 28.1k，今日变化ΔOI: C +1.2k / P +1.0k，平值价格ATM: C $11.80 / P $12.16 ｜ ATM IV 106.7%，净 delta 敞口 -75k shares
Top ΔOI: P 90 +761 ｜ C 160 +567 ｜ C 135 +516
仓位参考: Max Pain 95
量化解读： 存量 Call 重｜ATM IV 106.7%｜历史 Rank 89%（近端代理）｜IV/RV 0.13×（近似）｜净 delta 敞口 负 74,917 股

📅 事件差分（观察，非因果）: 12-11（7D）ATM IV 126.6% vs 12-18 119.7%（差 +6.9pp）——覆盖 Non Farm Payrolls、失业率、密歇根消费者信心 Consumer Sentiment Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-04/SNDK_evening.json