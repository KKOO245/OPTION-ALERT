# 期权晚报 2026-12-04（快照 21:00 ET）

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

🔍 重点速览: 今日无重点项（机械检查 highlight_v1）

📌 周末待办：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull
• 数据归档：明天（周六）10:30 自动运行，请保持电脑开机；若未自动运行，手动执行：D:\git\python\python.exe C:\Users\Kody\Documents\Codex\2026-08-17\xian\work\OPTION-ALERT\scripts\archive_eod.py


## SPCX

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SPCX: 今开 136.03 → 收盘 132.01（-3.0%） ｜ 今日高 137.68 ｜ 低 130.69 ｜ 昨收 138.74 → 收盘 132.01（-4.9%）
Target 等待验证: 3D 收盘涨跌 <= -0.02（3D） — PENDING（评估日 ≈ 2026-12-09，窗口结束前不做对错判定）

Options: P/C成交量 0.65 | OI比 0.55 | ATM IV 44.1% | Skew 7.2pp | Term N/A | ExpMove ±3.2%（近端） | Rank 8%
量化视角： IV 历史低位（Rank 8%，期权偏便宜）｜保护溢价显著（Skew 7.2pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.55）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.65×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.55×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-07（3D）±3.2% ｜ 12-09（5D）±5.3% ｜ 12-11（7D）±0.0% ｜ 12-14（10D）±7.4%
   ⇒ IV–VIX Spread: +22.4pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -17,246,252 | GEX Change vs 上次快照 -36,567,695 | Flip: Primary Flip: 134.17（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 726 / LOW 141 / INVALID 1283
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 134.17（全链重定价，覆盖 100%）
最近结构参考: Flip 134（现价低于该位 1.6%）
量化视角： 负 Gamma（1725万，无历史分位）｜由正转负（3657万）｜现价位于 Flip 下方 1.61%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 135（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 134（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-07  C +0 / P +0 ｜ Activity LOW ｜ 3D
12-09  C +0 / P +0 ｜ Activity LOW ｜ 5D
12-11  C +0 / P +0 ｜ Activity LOW ｜ 7D
12-14  C +0 / P +0 ｜ Activity LOW ｜ 10D

📆 12-07 Forward Structure
存量OI: C 26.2k / P 14.4k，今日变化ΔOI: C +0 / P +0，平值价格ATM: C $2.18 / P $2.05 ｜ ATM IV 44.0%，净 delta 敞口 0 shares
仓位参考: Max Pain 135 ｜ Call Wall 145（+9.8%）（OI 5.3k） ｜ Put Wall 130（-1.5%）（OI 2.8k）
量化解读： 存量 Call 重｜ATM IV 44.0%｜历史 Rank 8%（近端代理）｜IV/RV 1.12×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 0 股

12-09（Activity LOW）仓位参考: Max Pain 135 ｜ Call Wall 140（+6.1%，弱）（OI 1.8k） ｜ Put Wall 125（-5.3%，弱）（OI 2.0k）

12-11（Activity LOW）仓位参考: Max Pain 135 ｜ Call Wall 145（+9.8%，弱）（OI 14.0k） ｜ Put Wall 130（-1.5%，弱）（OI 7.1k）

12-14（Activity LOW）仓位参考: Max Pain 140 ｜ Call Wall 140（+6.1%，弱）（OI 0.3k） ｜ Put Wall 140（+6.1%）（OI 0.7k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 1（? put_buy_confirmation）
验证状态: N=111 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=111）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-04/SPCX_evening.json