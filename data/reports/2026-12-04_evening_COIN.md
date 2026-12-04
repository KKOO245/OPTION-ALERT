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
🟡 **近现价集中开仓**: 12-11 87P ΔOI +5,586（距现价 -4.7%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **Flip 状态**: CONDITIONAL（Candidates: 103.1）｜ Primary: N/A
   ⇒ Top-3 近似 + 有效覆盖待盘点，Gamma 层不作方向/强度解读

📌 周末待办：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull
• 数据归档：明天（周六）10:30 自动运行，请保持电脑开机；若未自动运行，手动执行：D:\git\python\python.exe C:\Users\Kody\Documents\Codex\2026-08-17\xian\work\OPTION-ALERT\scripts\archive_eod.py


## COIN

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
COIN: 今开 95.33 → 收盘 91.32（-4.2%） ｜ 今日高 98.08 ｜ 低 90.68 ｜ 昨收 97.38 → 收盘 91.32（-6.2%）
Target 等待验证: 3D 收盘涨跌 <= -0.02（3D） — PENDING（评估日 ≈ 2026-12-09，窗口结束前不做对错判定）

Options: P/C成交量 1.00 | OI比 0.68 | ATM IV 178.2% | Skew 45.5pp | Term 0.54 | ExpMove ±11.7%（近端） | Rank 99%
量化视角： IV 历史高位（Rank 99%，期权偏贵）｜期限结构倒挂（Term 0.54，近月 IV 高于远月）｜保护溢价显著（Skew 45.5pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.68）——观察点，非方向信号
   ⇒ Put/Call Volume: 1.00×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.68×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-11（7D）±11.7% ｜ 12-18（14D）±15.7% ｜ 12-24（20D）±17.9% ｜ 12-31（27D）±20.0%
   ⇒ IV–VIX Spread: +156.6pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -7,441,958 | GEX Change vs 上次快照 -3,655,629 | Flip: Candidates 103.14 ｜ Primary: N/A（CONDITIONAL）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 76%（带内） ｜ IV 有效性: VALID 376 / LOW 178 / INVALID 372
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: ≈103（全链重定价，覆盖 76%，CONDITIONAL）
最近结构参考: Flip 103（现价低于该位 11.5%）
量化视角： 负 Gamma（744万，无历史分位）｜负 Gamma 加深（366万）｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 101（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 103（全链重定价，覆盖 76%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-11  C +9.8k / P +21.3k ｜ Activity HIGH ｜ 7D
12-18  C +3.4k / P +1.2k ｜ Activity HIGH ｜ 14D
12-24  C +1.8k / P +2.0k ｜ Activity HIGH ｜ 20D
12-31  C +1.6k / P +0.6k ｜ Activity HIGH ｜ 27D

📆 12-11 Forward Structure
存量OI: C 23.7k / P 34.1k，今日变化ΔOI: C +9.8k / P +21.3k，平值价格ATM: C $5.70 / P $4.95 ｜ ATM IV 110.5%，净 delta 敞口 -655k shares
Top ΔOI: P 101 +5,592 ｜ P 87 +5,586 ｜ P 90 +2,372
仓位参考: Max Pain 101 ｜ Call Wall 100（+9.5%，弱）（OI 2.4k） ｜ Put Wall 87（-4.7%，弱）（OI 5.6k）
量化解读： 存量 Put 重｜ATM IV 110.5%｜历史 Rank 99%（近端代理）｜IV/RV 1.64×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 655,313 股

📆 12-18 Forward Structure
存量OI: C 146.0k / P 67.3k，今日变化ΔOI: C +3.4k / P +1.2k，平值价格ATM: C $7.88 / P $6.45 ｜ ATM IV 102.4%，净 delta 敞口 180k shares
Top ΔOI: P 80 +1,884 ｜ P 85 +1,860
仓位参考: Max Pain 130 ｜ Put Wall 85（-6.9%，弱）（OI 3.1k）
量化解读： 存量 Call 重｜ATM IV 102.4%｜历史 Rank 99%（近端代理）｜IV/RV 1.52×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 179,509 股

📆 12-24 Forward Structure
存量OI: C 7.6k / P 6.8k，今日变化ΔOI: C +1.8k / P +2.0k，平值价格ATM: C $8.94 / P $7.42 ｜ ATM IV 97.6%，净 delta 敞口 -54k shares
Top ΔOI: C 120 +990 ｜ P 95 +832 ｜ P 90 +822
仓位参考: Max Pain 105 ｜ Call Wall 100（+9.5%，弱）（OI 0.4k） ｜ Put Wall 90（-1.4%，弱）（OI 1.0k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 97.6%｜历史 Rank 99%（近端代理）｜IV/RV 1.45×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 53,973 股

📆 12-31 Forward Structure
存量OI: C 5.4k / P 16.2k，今日变化ΔOI: C +1.6k / P +0.6k，平值价格ATM: C $9.80 / P $8.45 ｜ ATM IV 97.0%，净 delta 敞口 11k shares
Top ΔOI: C 120 +745 ｜ P 80 +182 ｜ C 100 +173
仓位参考: Max Pain 110
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 97.0%｜历史 Rank 99%（近端代理）｜IV/RV 1.44×（近似）｜净 delta 敞口 正 10,740 股

📅 事件差分（观察，非因果）: 12-11（7D）ATM IV 110.5% vs 12-18 102.4%（差 +8.1pp）——覆盖 Non Farm Payrolls、失业率、密歇根消费者信心 Consumer Sentiment Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 1（? put_buy_confirmation）
验证状态: N=111 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=111）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-04/COIN_evening.json