# 期权晚报 2026-12-18（快照 16:41 ET）

📊 市场环境

SPY $727.39 ｜ QQQ $677.90
VIX 17.39 ↓14.7%（5D -25.2%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 40.4（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-12-17 01:04） —— 已自动降级 ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览: 今日无重点项（机械检查 highlight_v1）

📌 周末待办：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull
• 数据归档：明天（周六）10:30 自动运行，请保持电脑开机；若未自动运行，手动执行：D:\git\python\python.exe C:\Users\Kody\Documents\Codex\2026-08-17\xian\work\OPTION-ALERT\scripts\archive_eod.py


## USAR---YAHOO

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
USAR: 今开 4.76 → 收盘 5.09（+6.9%） ｜ 今日高 5.10 ｜ 低 4.75 ｜ 昨收 4.95 → 收盘 5.09（+2.8%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.64 | OI比 0.64 | ATM IV 72.7% | Skew -4.8pp | Term 1.42 | ExpMove ±10.2%（近端） | Rank 8%
量化视角： IV 历史低位（Rank 8%，期权偏便宜）｜期限结构正常偏陡（Term 1.42）｜Put 保护异常便宜（Skew -4.8pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.64）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.64×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.64×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-24（6D）±10.2% ｜ 12-31（13D）±13.6% ｜ 01-08（21D）±23.4% ｜ 01-15（28D）±23.0%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) nan | GEX Change vs 上次快照 nan | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 待盘点 ｜ IV 有效性: VALID 183 / LOW 128 / INVALID 38
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: NO_CROSS
量化视角： 正 Gamma（nan万，无历史分位）｜GEX 变化（nan万）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 10（MaxPain，仅结算参考）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-24  C +1.2k / P +0.7k ｜ Activity HIGH ｜ 6D
12-31  C +0.6k / P -1 ｜ Activity HIGH ｜ 13D
01-08  C +0 / P +0.2k ｜ Activity MEDIUM △ ｜ 21D
01-15  C -0.4k / P +1.0k ｜ Activity HIGH ｜ 28D

📆 12-24 Forward Structure
存量OI: C 6.5k / P 2.8k，今日变化ΔOI: C +1.2k / P +0.7k，平值价格ATM: C $0.29 / P $0.23 ｜ ATM IV 85.2%，净 delta 敞口 -8k shares
Top ΔOI: C 5 +351
仓位参考: Max Pain 6 ｜ Call Wall 5.5（+8.1%，弱）（OI 0.9k） ｜ Put Wall 5（-1.8%）（OI 0.9k）
量化解读： 存量 Call 重｜ATM IV 85.2%｜历史 Rank 8%（近端代理）｜IV/RV 0.72×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 7,889 股

📆 12-31 Forward Structure
存量OI: C 10.1k / P 1.1k，今日变化ΔOI: C +0.6k / P -1，平值价格ATM: C $0.38 / P $0.31 ｜ ATM IV 85.4%，净 delta 敞口 24k shares
Top ΔOI: C 5 +751
仓位参考: Max Pain 6 ｜ Put Wall 5.5（+8.1%，弱）（OI 0.1k）
量化解读： 存量 Call 重｜ATM IV 85.4%｜历史 Rank 8%（近端代理）｜IV/RV 0.72×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 24,362 股

01-08（MEDIUM △）仓位参考: Max Pain 6 ｜ Put Wall 5.5（+8.1%，弱）（OI 0.3k）

📆 01-15 Forward Structure
存量OI: C 179.0k / P 111.7k，今日变化ΔOI: C -0.4k / P +1.0k，平值价格ATM: C $0.61 / P $0.56 ｜ ATM IV 103.3%，净 delta 敞口 -59k shares
Top ΔOI: P 7 +1,140 ｜ P 12 -820 ｜ P 6 +653
仓位参考: Max Pain 10
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 103.3%｜历史 Rank 8%（近端代理）｜IV/RV 0.87×（近似）｜净 delta 敞口 负 58,651 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-18/USAR_evening.json