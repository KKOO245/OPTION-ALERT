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


## BE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
BE: 今开 214.97 → 收盘 215.51（+0.3%） ｜ 今日高 221.03 ｜ 低 208.82 ｜ 昨收 227.18 → 收盘 215.51（-5.1%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.79 | OI比 0.80 | ATM IV 100.5% | Skew 7.3pp | Term 0.90 | ExpMove ±11.2%（近端） | Rank 59%
量化视角： IV 中性（Rank 59%）｜期限结构正常（Term 0.90）｜保护溢价显著（Skew 7.3pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.80）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.79×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.80×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-11（7D）±11.2% ｜ 12-18（14D）±15.7% ｜ 12-24（20D）±17.5% ｜ 12-31（27D）±19.0%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 1,957,016 | GEX Change vs 上次快照 -2,565,183 | Flip: Primary Flip: 206.49（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 507 / LOW 110 / INVALID 167
结构观察区: Primary Flip 206.49（全链重定价，覆盖 100%）
Call Wall 200（弱结构｜现价高于该位 7.8%）
最近结构参考: Flip 206（现价高于该位 4.4%）
量化视角： 正 Gamma（196万，无历史分位）｜正 Gamma 减弱（257万）｜现价位于 Flip 上方 4.37%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 200（MaxPain，仅结算参考） / 200（Call Wall，弱结构）。
• Gamma 区域：切换参考 206（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-11  C +0 / P +0 ｜ Activity LOW ｜ 7D
12-18  C +0 / P +0 ｜ Activity LOW ｜ 14D
12-24  C +0 / P +0 ｜ Activity LOW ｜ 20D
12-31  C +0 / P +0 ｜ Activity LOW ｜ 27D

📆 12-11 Forward Structure
存量OI: C 19.1k / P 15.2k，今日变化ΔOI: C +0 / P +0，平值价格ATM: C $12.36 / P $11.75 ｜ ATM IV 100.5%，净 delta 敞口 0 shares
仓位参考: Max Pain 200 ｜ Call Wall 230（+6.7%，弱）（OI 1.8k） ｜ Put Wall 225（+4.4%，弱）（OI 0.8k）
量化解读： 存量 Call 重｜ATM IV 100.5%｜历史 Rank 59%（近端代理）｜IV/RV 0.73×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 0 股

12-18（Activity LOW）仓位参考: Max Pain 200 ｜ Call Wall 200（-7.2%，弱）（OI 5.5k） ｜ Put Wall 200（-7.2%，弱）（OI 7.1k）

12-24（Activity LOW）仓位参考: Max Pain 180 ｜ Call Wall 200（-7.2%，弱）（OI 0.4k） ｜ Put Wall 200（-7.2%，弱）（OI 0.3k）

12-31（Activity LOW）仓位参考: Max Pain 190 ｜ Call Wall 220（+2.1%，弱）（OI 0.7k） ｜ Put Wall 200（-7.2%，弱）（OI 0.3k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-04/BE_evening.json