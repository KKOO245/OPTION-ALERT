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
🟡 **近现价集中开仓**: 12-09 145P ΔOI +1,865（距现价 +4.5%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）

📌 周末待办：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull
• 数据归档：明天（周六）10:30 自动运行，请保持电脑开机；若未自动运行，手动执行：D:\git\python\python.exe C:\Users\Kody\Documents\Codex\2026-08-17\xian\work\OPTION-ALERT\scripts\archive_eod.py


## NVDA

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
NVDA: 今开 140.05 → 收盘 138.81（-0.9%） ｜ 今日高 141.18 ｜ 低 136.51 ｜ 昨收 150.57 → 收盘 138.81（-7.8%）
Target 等待验证: 3D 收盘涨跌 <= -0.02（3D） — PENDING（评估日 ≈ 2026-12-09，窗口结束前不做对错判定）

Options: P/C成交量 0.65 | OI比 0.60 | ATM IV 224.8% | Skew -37.5pp | Term N/A | ExpMove ±4.7%（近端） | Rank 100%
量化视角： IV 历史高位（Rank 100%，期权偏贵）｜Put 保护异常便宜（Skew -37.5pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.60）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.65×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.60×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-07（3D）±4.7% ｜ 12-09（5D）±7.3% ｜ 12-11（7D）±0.0% ｜ 12-14（10D）±9.4%
   ⇒ IV–VIX Spread: +203.2pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -49,460,272 | GEX Change vs 上次快照 10,159,150 | Flip: Primary Flip: 143.20（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 89%（带内） ｜ IV 有效性: VALID 1240 / LOW 221 / INVALID 1619
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 143.20（全链重定价，覆盖 89%）
最近结构参考: Flip 143（现价低于该位 3.1%）
量化视角： 负 Gamma（4946万，无历史分位）｜负 Gamma 缓解（+1016万）｜现价位于 Flip 下方 3.07%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 150（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 143（全链重定价，覆盖 89%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-07  C +50.0k / P +50.1k ｜ Activity HIGH ｜ 3D
12-09  C +18.5k / P +9.6k ｜ Activity HIGH ｜ 5D
12-11  C +22.1k / P +26.8k ｜ Activity HIGH ｜ 7D
12-14  C +8.8k / P +3.0k ｜ Activity HIGH ｜ 10D

📆 12-07 Forward Structure
存量OI: C 129.1k / P 101.9k，今日变化ΔOI: C +50.0k / P +50.1k，平值价格ATM: C $3.20 / P $3.35 ｜ ATM IV 66.7%，净 delta 敞口 -1.0M shares
Top ΔOI: P 125 +21,509 ｜ C 160 +10,286 ｜ C 157 +5,098
仓位参考: Max Pain 150 ｜ Call Wall 150（+8.1%，弱）（OI 6.9k） ｜ Put Wall 125（-9.9%）（OI 27.3k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 66.7%｜历史 Rank 100%（近端代理）｜IV/RV 0.55×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 1,004,432 股

📆 12-09 Forward Structure
存量OI: C 54.7k / P 29.7k，今日变化ΔOI: C +18.5k / P +9.6k，平值价格ATM: C $5.07 / P $5.10 ｜ ATM IV 78.7%，净 delta 敞口 -314k shares
Top ΔOI: C 170 +6,002 ｜ C 160 +3,601 ｜ P 145 +1,865
仓位参考: Max Pain 150 ｜ Call Wall 150（+8.1%，弱）（OI 2.2k） ｜ Put Wall 145（+4.5%，弱）（OI 2.7k）
量化解读： 存量 Call 重｜ATM IV 78.7%｜历史 Rank 100%（近端代理）｜IV/RV 0.65×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 314,126 股

📆 12-11 Forward Structure
存量OI: C 231.9k / P 175.6k，今日变化ΔOI: C +22.1k / P +26.8k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 0.0%，净 delta 敞口 -230k shares
Top ΔOI: C 160 +5,470
仓位参考: Max Pain 152 ｜ Call Wall 150（+8.1%，弱）（OI 6.5k） ｜ Put Wall 150（+8.1%，弱）（OI 7.8k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜净 delta 敞口 负 230,425 股

📆 12-14 Forward Structure
存量OI: C 21.6k / P 9.7k，今日变化ΔOI: C +8.8k / P +3.0k，平值价格ATM: C $6.40 / P $6.70 ｜ ATM IV 70.8%，净 delta 敞口 2k shares
Top ΔOI: C 160 +2,690 ｜ C 155 +1,467 ｜ C 157 +1,119
仓位参考: Max Pain 150 ｜ Call Wall 150（+8.1%，弱）（OI 1.3k） ｜ Put Wall 150（+8.1%，弱）（OI 1.8k）
量化解读： 存量 Call 重｜ATM IV 70.8%｜历史 Rank 100%（近端代理）｜IV/RV 0.58×（近似）｜净 delta 敞口 正 2,249 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 1（? put_buy_confirmation）
验证状态: N=111 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=111）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-04/NVDA_evening.json