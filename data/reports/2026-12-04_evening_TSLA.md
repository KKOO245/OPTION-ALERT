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
🟡 **近现价集中开仓**: 12-09 410P ΔOI +1,127（距现价 -0.2%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）

📌 周末待办：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull
• 数据归档：明天（周六）10:30 自动运行，请保持电脑开机；若未自动运行，手动执行：D:\git\python\python.exe C:\Users\Kody\Documents\Codex\2026-08-17\xian\work\OPTION-ALERT\scripts\archive_eod.py


## TSLA

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
TSLA: 今开 420.12 → 收盘 410.65（-2.3%） ｜ 今日高 424.57 ｜ 低 408.36 ｜ 昨收 424.76 → 收盘 410.65（-3.3%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.77 | OI比 1.52 | ATM IV 49.2% | Skew 9.9pp | Term 0.95 | ExpMove ±2.5%（近端） | Rank 40%
量化视角： IV 中性（Rank 40%）｜期限结构正常（Term 0.95）｜保护溢价显著（Skew 9.9pp，Put 明显贵于 Call）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.77×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 1.52×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 12-07（3D）±2.5% ｜ 12-09（5D）±4.0% ｜ 12-11（7D）±0.0% ｜ 12-14（10D）±5.8%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 75,119,638 | GEX Change vs 上次快照 -779,896 | Flip: Primary Flip: 380.62（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 86%（带内） ｜ IV 有效性: VALID 1168 / LOW 240 / INVALID 1338
结构观察区: Primary Flip 380.62（全链重定价，覆盖 86%）
Call Wall 440（弱结构｜现价低于该位 6.7%）
最近结构参考: Call Wall 440（现价低于该位 6.7%）
量化视角： 正 Gamma（7512万，无历史分位）｜正 Gamma 减弱（78万）｜现价位于 Flip 上方 7.89%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 400（MaxPain，仅结算参考）；上方 440（Call Wall，弱结构）。
• Gamma 区域：切换参考 381（全链重定价，覆盖 86%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-07  C +9.3k / P +5.9k ｜ Activity HIGH ｜ 3D
12-09  C +3.8k / P +2.8k ｜ Activity HIGH ｜ 5D
12-11  C +13.5k / P +29.2k ｜ Activity HIGH ｜ 7D
12-14  C +1.0k / P +0.6k ｜ Activity HIGH ｜ 10D

📆 12-07 Forward Structure
存量OI: C 29.9k / P 29.3k，今日变化ΔOI: C +9.3k / P +5.9k，平值价格ATM: C $5.37 / P $4.76 ｜ ATM IV 34.1%，净 delta 敞口 -144k shares
Top ΔOI: C 435 +1,283 ｜ C 450 +1,165
仓位参考: Max Pain 415 ｜ Call Wall 450（+9.6%）（OI 3.1k） ｜ Put Wall 400（-2.6%，弱）（OI 2.4k）
量化解读： 存量两侧均衡｜ATM IV 34.1%｜历史 Rank 40%（近端代理）｜IV/RV 0.59×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 143,850 股

📆 12-09 Forward Structure
存量OI: C 15.5k / P 11.7k，今日变化ΔOI: C +3.8k / P +2.8k，平值价格ATM: C $8.81 / P $7.60 ｜ ATM IV 43.8%，净 delta 敞口 -95k shares
Top ΔOI: P 410 +1,127 ｜ C 440 +646
仓位参考: Max Pain 415 ｜ Call Wall 450（+9.6%，弱）（OI 2.2k） ｜ Put Wall 410（-0.2%，弱）（OI 1.2k）
量化解读： 存量 Call 重｜ATM IV 43.8%｜历史 Rank 40%（近端代理）｜IV/RV 0.76×（近似）｜净 delta 敞口 负 95,154 股

📆 12-11 Forward Structure
存量OI: C 70.7k / P 93.0k，今日变化ΔOI: C +13.5k / P +29.2k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 0.0%，净 delta 敞口 11k shares
Top ΔOI: P 240 +7,239
仓位参考: Max Pain 400 ｜ Call Wall 420（+2.3%，弱）（OI 5.8k）
量化解读： 存量 Put 重｜净 delta 敞口 正 10,671 股

📆 12-14 Forward Structure
存量OI: C 2.7k / P 2.6k，今日变化ΔOI: C +1.0k / P +0.6k，平值价格ATM: C $12.70 / P $11.00 ｜ ATM IV 44.5%，净 delta 敞口 -4k shares
仓位参考: Max Pain 415 ｜ Call Wall 430（+4.7%）（OI 0.5k） ｜ Put Wall 410（-0.2%）（OI 0.4k）
量化解读： 存量两侧均衡｜ATM IV 44.5%｜历史 Rank 40%（近端代理）｜IV/RV 0.77×（近似）｜净 delta 敞口 负 4,319 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-04/TSLA_evening.json