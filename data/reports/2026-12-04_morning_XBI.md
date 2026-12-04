# 期权晨报 2026-12-04（快照 10:20 ET）

📊 市场环境

SPY $727.91 ｜ QQQ $654.41
VIX 21.16 ↑14.6%（5D -11.1%） ｜ Vol Regime: ELEVATED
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
🔴 **Vol Regime 升档**: NORMAL → ELEVATED（vol_regime_v1）
   ⇒ 波动环境升档仅作环境标签，不判方向、不参与 Gate

📌 周末待办（详情见今晚晚报）：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull
• 数据归档：明天（周六）10:30 自动运行，请保持电脑开机；若未自动运行，手动执行：D:\git\python\python.exe C:\Users\Kody\Documents\Codex\2026-08-17\xian\work\OPTION-ALERT\scripts\archive_eod.py


## XBI

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
XBI  昨收 164.62 → 今开 164.85（+0.1%） | 较昨收变动（含盘初走势） ｜ 今日高 166.62 ｜ 低 164.01

Options: P/C成交量 4.01 | OI比 10.20 | ATM IV 37.7% | Skew 3.5pp | Term 0.96 | ExpMove ±1.2%（近端） | Rank 71%
量化视角： IV 中性（Rank 71%）｜期限结构正常（Term 0.96）｜保护溢价中性（Skew 3.5pp）｜当日成交偏 Put（P/C量 4.01）——观察点，非方向信号
   ⇒ Put/Call Volume: 4.01×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 10.20×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 12-11（7D）±1.2% ｜ 12-18（14D）±10.3% ｜ 12-24（20D）±1.9% ｜ 12-31（27D）±2.2%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 39,429,631 | GEX Change vs 上次快照 632,513 | Flip: Primary Flip: 152.78（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 98%（带内） ｜ IV 有效性: VALID 354 / LOW 99 / INVALID 395
结构观察区: Primary Flip 152.78（全链重定价，覆盖 98%）
Call Wall 175（弱结构｜现价低于该位 5.8%）
最近结构参考: Call Wall 175（现价低于该位 5.8%）
量化视角： 正 Gamma（3943万，无历史分位）｜正 Gamma 增强（+63万）｜现价位于 Flip 上方 7.91%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 154（MaxPain，仅结算参考）；上方 175（Call Wall，弱结构）。
• Gamma 区域：切换参考 153（全链重定价，覆盖 98%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
🎯 今日到期（0DTE）
存量OI: C 1.7k / P 17.7k，今日成交量: C 0.3k / P 1.3k，平值价格ATM: C $0.90 / P $9.43 ｜ ATM IV 37.7%，预期波动 ±6.3%，Max Pain 154

📆 Forward Expiration Structure

12-11  C +0 / P +0 ｜ Activity LOW ｜ 7D
12-18  C +0 / P +0 ｜ Activity LOW ｜ 14D
12-24  C +0 / P +0 ｜ Activity LOW ｜ 20D
12-31  C +0 / P +0 ｜ Activity LOW ｜ 27D

📆 12-11 Forward Structure
存量OI: C 2.9k / P 16.8k，今日变化ΔOI: C +0 / P +0，平值价格ATM: C $1.94 / P $0.00 ｜ ATM IV 36.7%，净 delta 敞口 0 shares
仓位参考: Max Pain 150 ｜ Call Wall 162（-1.7%，弱）（OI 0.9k）
量化解读： 存量 Put 重｜ATM IV 36.7%｜历史 Rank 71%（近端代理）｜IV/RV 1.00×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 0 股

12-18（Activity LOW）仓位参考: Max Pain 140 ｜ Call Wall 175（+6.2%，弱）（OI 40.8k）

12-24（Activity LOW）仓位参考: Max Pain 154 ｜ Call Wall 155（-6.0%）（OI 0.3k） ｜ Put Wall 160（-2.9%，弱）（OI 0.1k）

12-31（Activity LOW）仓位参考: Max Pain 154 ｜ Call Wall 162（-1.7%）（OI 0.1k） ｜ Put Wall 162（-1.7%，弱）（OI 40）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-04/XBI_morning.json