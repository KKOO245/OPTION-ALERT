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
🟡 **近现价集中开仓**: 12-24 185C ΔOI -58（距现价 +4.0%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）

📌 周末待办：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull
• 数据归档：明天（周六）10:30 自动运行，请保持电脑开机；若未自动运行，手动执行：D:\git\python\python.exe C:\Users\Kody\Documents\Codex\2026-08-17\xian\work\OPTION-ALERT\scripts\archive_eod.py


## PLTR

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
PLTR: 今开 179.83 → 收盘 177.92（-1.1%） ｜ 今日高 184.40 ｜ 低 176.82 ｜ 昨收 181.77 → 收盘 177.92（-2.1%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-11，窗口结束前不做对错判定）

Options: P/C成交量 0.53 | OI比 0.72 | ATM IV 94.8% | Skew 12.9pp | Term 0.53 | ExpMove ±6.2%（近端） | Rank 93%
量化视角： IV 历史高位（Rank 93%，期权偏贵）｜期限结构倒挂（Term 0.53，近月 IV 高于远月）｜保护溢价显著（Skew 12.9pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.72）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.53×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.72×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-11（7D）±6.2% ｜ 12-18（14D）±8.4% ｜ 12-24（20D）±10.0% ｜ 12-31（27D）±11.3%
   ⇒ IV–VIX Spread: +73.1pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 50,422,044 | GEX Change vs 上次快照 -18,155,000 | Flip: Primary Flip: 158.67（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 87%（带内） ｜ IV 有效性: VALID 425 / LOW 129 / INVALID 360
结构观察区: Primary Flip 158.67（全链重定价，覆盖 87%）
Call Wall 190（弱结构｜现价低于该位 6.4%）
最近结构参考: Call Wall 190（现价低于该位 6.4%）
量化视角： 正 Gamma（5042万，无历史分位）｜正 Gamma 减弱（1816万）｜现价位于 Flip 上方 12.14%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 170（MaxPain，仅结算参考）；上方 190（Call Wall，弱结构）。
• Gamma 区域：切换参考 159（全链重定价，覆盖 87%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-11  C +13.3k / P +7.2k ｜ Activity HIGH ｜ 7D
12-18  C +0.8k / P +2.6k ｜ Activity MEDIUM △ ｜ 14D
12-24  C +0.2k / P +0.2k ｜ Activity MEDIUM △ ｜ 20D
12-31  C +0.4k / P +0.5k ｜ Activity HIGH ｜ 27D

📆 12-11 Forward Structure
存量OI: C 48.3k / P 37.1k，今日变化ΔOI: C +13.3k / P +7.2k，平值价格ATM: C $5.70 / P $5.25 ｜ ATM IV 55.8%，净 delta 敞口 82k shares
Top ΔOI: C 190 +5,152 ｜ C 195 +4,881
仓位参考: Max Pain 172 ｜ Call Wall 190（+6.8%，弱）（OI 10.9k） ｜ Put Wall 170（-4.5%，弱）（OI 4.1k）
量化解读： 存量 Call 重｜ATM IV 55.8%｜历史 Rank 93%（近端代理）｜IV/RV 0.91×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 81,751 股

12-18（MEDIUM △）Top ΔOI: 187C +428
12-18（MEDIUM △）仓位参考: Max Pain 140 ｜ Call Wall 185（+4.0%，弱）（OI 16.8k） ｜ Put Wall 170（-4.5%，弱）（OI 6.2k）

12-24（MEDIUM △）Top ΔOI: 190C +71 ｜ 185C -58
12-24（MEDIUM △）仓位参考: Max Pain 165 ｜ Call Wall 190（+6.8%，弱）（OI 1.4k） ｜ Put Wall 165（-7.3%，弱）（OI 0.4k）

📆 12-31 Forward Structure
存量OI: C 13.1k / P 8.4k，今日变化ΔOI: C +0.4k / P +0.5k，平值价格ATM: C $9.10 / P $11.05 ｜ ATM IV 50.5%，净 delta 敞口 -4k shares
Top ΔOI: P 170 +112
仓位参考: Max Pain 170 ｜ Call Wall 180（+1.2%，弱）（OI 1.2k） ｜ Put Wall 170（-4.5%，弱）（OI 1.2k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 50.5%｜历史 Rank 93%（近端代理）｜IV/RV 0.83×（近似）｜净 delta 敞口 负 3,963 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime RANGE | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-04/PLTR_evening.json