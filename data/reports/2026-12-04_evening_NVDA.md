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


## NVDA

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
NVDA: 今开 140.05 → 收盘 138.81（-0.9%） ｜ 今日高 141.18 ｜ 低 136.51 ｜ 昨收 150.57 → 收盘 138.81（-7.8%）
Target 等待验证: 3D 收盘涨跌 <= -0.02（3D） — PENDING（评估日 ≈ 2026-12-09，窗口结束前不做对错判定）

Options: P/C成交量 0.46 | OI比 0.79 | ATM IV 66.7% | Skew 5.0pp | Term N/A | ExpMove ±4.7%（近端） | Rank 86%
量化视角： IV 历史高位（Rank 86%，期权偏贵）｜保护溢价中性（Skew 5.0pp）｜存量 Call 偏重（OI比 0.79）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.46×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.79×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-07（3D）±4.7% ｜ 12-09（5D）±7.3% ｜ 12-11（7D）±0.0% ｜ 12-14（10D）±9.4%
   ⇒ IV–VIX Spread: +45.0pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -60,267,415 | GEX Change vs 上次快照 -647,993 | Flip: Primary Flip: 144.17（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 1205 / LOW 197 / INVALID 1368
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 144.17（全链重定价，覆盖 100%）
最近结构参考: Flip 144（现价低于该位 3.7%）
量化视角： 负 Gamma（6027万，无历史分位）｜负 Gamma 加深（65万）｜现价位于 Flip 下方 3.72%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 150（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 144（全链重定价，覆盖 100%）。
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
存量OI: C 129.1k / P 101.9k，今日变化ΔOI: C +0 / P +0，平值价格ATM: C $3.20 / P $3.35 ｜ ATM IV 66.7%，净 delta 敞口 0 shares
仓位参考: Max Pain 150 ｜ Call Wall 150（+8.1%，弱）（OI 6.9k） ｜ Put Wall 125（-9.9%）（OI 27.3k）
量化解读： 存量 Call 重｜ATM IV 66.7%｜历史 Rank 86%（近端代理）｜IV/RV 0.55×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 0 股

12-09（Activity LOW）仓位参考: Max Pain 150 ｜ Call Wall 150（+8.1%，弱）（OI 2.2k） ｜ Put Wall 145（+4.5%，弱）（OI 2.7k）

12-11（Activity LOW）仓位参考: Max Pain 152 ｜ Call Wall 150（+8.1%，弱）（OI 6.5k） ｜ Put Wall 150（+8.1%，弱）（OI 7.8k）

12-14（Activity LOW）仓位参考: Max Pain 150 ｜ Call Wall 150（+8.1%，弱）（OI 1.3k） ｜ Put Wall 150（+8.1%，弱）（OI 1.8k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 1（? put_buy_confirmation）
验证状态: N=111 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=111）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-04/NVDA_evening.json