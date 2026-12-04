# 期权晨报 2026-12-04（快照 10:20 ET）

📊 市场环境

SPY $731.36 ｜ QQQ $654.35
VIX 21.16 ↑14.6%（5D -11.1%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 39.5（fear）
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


## ISRG

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
ISRG  昨收 419.00 → 今开 420.98（+0.5%） | 较昨收变动（含盘初走势） ｜ 今日高 429.00 ｜ 低 418.00

Options: P/C成交量 2.00 | OI比 0.52 | ATM IV 33.3% | Skew 1.7pp | Term 1.02 | ExpMove ±0.0%（近端） | Rank 16%
量化视角： IV 历史低位（Rank 16%，期权偏便宜）｜期限结构正常（Term 1.02）｜保护溢价薄（Skew 1.7pp）｜⚠️ 重点观察：存量 Call 重（OI比 0.52）+ 当日成交偏 Put（P/C量 2.00）——结构背离，买/卖方向不可观测——观察点，非方向信号
   ⇒ Put/Call Volume: 2.00×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 0.52×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-11（7D）±0.0% ｜ 12-18（14D）±0.0% ｜ 12-24（20D）±14.6% ｜ 12-31（27D）±7.6%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 887,244 | GEX Change vs 上次快照 431,017 | Flip: Primary Flip: 406.88（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 96%（带内） ｜ IV 有效性: VALID 200 / LOW 138 / INVALID 464
结构观察区: Primary Flip 406.88（全链重定价，覆盖 96%）
最近结构参考: Flip 407（现价高于该位 5.1%）
量化视角： 正 Gamma（89万，无历史分位）｜正 Gamma 增强（+43万）｜现价位于 Flip 上方 5.07%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 420（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 407（全链重定价，覆盖 96%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
🎯 今日到期（0DTE）
存量OI: C 0.7k / P 0.3k，今日成交量: C 2 / P 4，平值价格ATM: C $4.40 / P $19.05 ｜ ATM IV 33.3%，预期波动 ±5.5%，Max Pain 420

📆 Forward Expiration Structure

12-11  C +0 / P +0 ｜ Activity LOW ｜ 7D
12-18  C +0 / P +0 ｜ Activity LOW ｜ 14D
12-24  C +0 / P +0 ｜ Activity LOW ｜ 20D
12-31  C +0 / P +0 ｜ Activity LOW ｜ 27D

📆 12-11 Forward Structure
存量OI: C 0.5k / P 0.2k，今日变化ΔOI: C +0 / P +0，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 33.5%，净 delta 敞口 0 shares
仓位参考: Max Pain 435 ｜ Call Wall 450（+5.3%）（OI 0.1k） ｜ Put Wall 435（+1.8%）（OI 36）
量化解读： 存量 Call 重｜ATM IV 33.5%｜历史 Rank 16%（近端代理）｜IV/RV 1.05×（近似）｜净 delta 敞口 正 0 股

12-18（Activity LOW）仓位参考: Max Pain 410 ｜ Call Wall 400（-6.4%，弱）（OI 1.5k） ｜ Put Wall 420（-1.8%，弱）（OI 0.6k）

12-24（Activity LOW）仓位参考: Max Pain 440 ｜ Call Wall 450（+5.3%）（OI 59） ｜ Put Wall 400（-6.4%，弱）（OI 36）

12-31（Activity LOW）仓位参考: Max Pain 430 ｜ Call Wall 450（+5.3%）（OI 52） ｜ Put Wall 400（-6.4%，弱）（OI 7）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-04/ISRG_morning.json