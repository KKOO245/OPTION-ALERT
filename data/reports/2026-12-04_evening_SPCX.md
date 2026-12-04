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
🟡 **近现价集中开仓**: 12-07 138C ΔOI +1,120（距现价 +4.5%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）

📌 周末待办：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull
• 数据归档：明天（周六）10:30 自动运行，请保持电脑开机；若未自动运行，手动执行：D:\git\python\python.exe C:\Users\Kody\Documents\Codex\2026-08-17\xian\work\OPTION-ALERT\scripts\archive_eod.py


## SPCX

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SPCX: 今开 136.03 → 收盘 132.01（-3.0%） ｜ 今日高 137.68 ｜ 低 130.69 ｜ 昨收 138.74 → 收盘 132.01（-4.9%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.57 | OI比 0.74 | ATM IV 72.7% | Skew 9.4pp | Term N/A | ExpMove ±3.2%（近端） | Rank 76%
量化视角： IV 历史高位（Rank 76%，期权偏贵）｜保护溢价显著（Skew 9.4pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.74）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.57×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.74×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-07（3D）±3.2% ｜ 12-09（5D）±5.3% ｜ 12-11（7D）±0.0% ｜ 12-14（10D）±7.4%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) 2,022,099 | GEX Change vs 上次快照 -17,299,344 | Flip: Primary Flip: 131.76（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 85%（带内） ｜ IV 有效性: VALID 746 / LOW 181 / INVALID 1519
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 131.76（全链重定价，覆盖 85%）
最近结构参考: Flip 132（现价高于该位 0.2%）
量化视角： 正 Gamma（202万，无历史分位）｜正 Gamma 减弱（1730万）｜现价位于 Flip 上方 0.19%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 137（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 132（全链重定价，覆盖 85%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-07  C +4.3k / P +3.1k ｜ Activity HIGH ｜ 3D
12-09  C +1.6k / P +4.7k ｜ Activity HIGH ｜ 5D
12-11  C +7.2k / P +14.2k ｜ Activity HIGH ｜ 7D
12-14  C +0.6k / P +0.4k ｜ Activity HIGH ｜ 10D

📆 12-07 Forward Structure
存量OI: C 26.2k / P 14.4k，今日变化ΔOI: C +4.3k / P +3.1k，平值价格ATM: C $2.18 / P $2.05 ｜ ATM IV 44.0%，净 delta 敞口 -192k shares
Top ΔOI: C 138 +1,120 ｜ P 130 +947 ｜ C 130 -720
仓位参考: Max Pain 135 ｜ Call Wall 145（+9.8%）（OI 5.3k） ｜ Put Wall 130（-1.5%）（OI 2.8k）
量化解读： 存量 Call 重｜ATM IV 44.0%｜历史 Rank 76%（近端代理）｜IV/RV 1.12×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 191,675 股

📆 12-09 Forward Structure
存量OI: C 13.4k / P 11.8k，今日变化ΔOI: C +1.6k / P +4.7k，平值价格ATM: C $3.65 / P $3.39 ｜ ATM IV 56.2%，净 delta 敞口 -151k shares
Top ΔOI: P 125 +1,802 ｜ P 130 +1,615
仓位参考: Max Pain 135 ｜ Call Wall 140（+6.1%，弱）（OI 1.8k） ｜ Put Wall 125（-5.3%，弱）（OI 2.0k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 56.2%｜历史 Rank 76%（近端代理）｜IV/RV 1.43×（近似）｜净 delta 敞口 负 151,344 股

📆 12-11 Forward Structure
存量OI: C 93.8k / P 90.1k，今日变化ΔOI: C +7.2k / P +14.2k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 0.0%，净 delta 敞口 -426k shares
Top ΔOI: P 130 +2,990 ｜ P 135 +1,965
仓位参考: Max Pain 135 ｜ Call Wall 145（+9.8%，弱）（OI 14.0k） ｜ Put Wall 130（-1.5%，弱）（OI 7.1k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜净 delta 敞口 负 425,838 股

📆 12-14 Forward Structure
存量OI: C 2.3k / P 2.0k，今日变化ΔOI: C +0.6k / P +0.4k，平值价格ATM: C $5.00 / P $4.76 ｜ ATM IV 56.7%，净 delta 敞口 -4k shares
Top ΔOI: P 130 +117 ｜ P 129 +100
仓位参考: Max Pain 140 ｜ Call Wall 140（+6.1%，弱）（OI 0.3k） ｜ Put Wall 140（+6.1%）（OI 0.7k）
量化解读： 存量两侧均衡｜ATM IV 56.7%｜历史 Rank 76%（近端代理）｜IV/RV 1.45×（近似）｜净 delta 敞口 负 4,400 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-04/SPCX_evening.json