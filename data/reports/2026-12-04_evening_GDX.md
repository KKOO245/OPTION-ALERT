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
🟡 **近现价集中开仓**: 12-07 85C ΔOI +255（距现价 +2.6%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-07 88C ΔOI +902 占该期限总 OI 13.8%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）

📌 周末待办：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull
• 数据归档：明天（周六）10:30 自动运行，请保持电脑开机；若未自动运行，手动执行：D:\git\python\python.exe C:\Users\Kody\Documents\Codex\2026-08-17\xian\work\OPTION-ALERT\scripts\archive_eod.py


## GDX

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
GDX: 今开 81.54 → 收盘 82.86（+1.6%） ｜ 今日高 83.74 ｜ 低 81.25 ｜ 昨收 81.07 → 收盘 82.86（+2.2%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-11，窗口结束前不做对错判定）

Options: P/C成交量 0.11 | OI比 0.44 | ATM IV 146.0% | Skew 72.4pp | Term 0.31 | ExpMove ±2.3%（近端） | Rank 100%
量化视角： IV 历史高位（Rank 100%，期权偏贵）｜期限结构倒挂（Term 0.31，近月 IV 高于远月）｜保护溢价显著（Skew 72.4pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.44）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.11×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.44×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-07（3D）±2.3% ｜ 12-09（5D）±4.2% ｜ 12-11（7D）±5.5% ｜ 12-14（10D）±6.3%
   ⇒ IV–VIX Spread: +124.3pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 23,169,374 | GEX Change vs 上次快照 -16,151,985 | Flip: Primary Flip: 80.37（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 90%（带内） ｜ IV 有效性: VALID 581 / LOW 183 / INVALID 468
结构观察区: Primary Flip 80.37（全链重定价，覆盖 90%）
最近结构参考: Flip 80（现价高于该位 3.1%）
量化视角： 正 Gamma（2317万，无历史分位）｜正 Gamma 减弱（1615万）｜现价位于 Flip 上方 3.10%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 76（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 80（全链重定价，覆盖 90%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-07  C +1.5k / P +94 ｜ Activity HIGH ｜ 3D
12-09  C +64 / P +53 ｜ Activity MEDIUM △ ｜ 5D
12-11  C +11.1k / P +2.3k ｜ Activity HIGH ｜ 7D
12-14  C +53 / P +95 ｜ Activity HIGH ｜ 10D

📆 12-07 Forward Structure
存量OI: C 4.6k / P 2.0k，今日变化ΔOI: C +1.5k / P +94，平值价格ATM: C $0.92 / P $0.95 ｜ ATM IV 33.7%，净 delta 敞口 10k shares
Top ΔOI: C 88 +902 ｜ C 85 +255 ｜ C 87 +255
仓位参考: Max Pain 77 ｜ Call Wall 88（+6.2%，弱）（OI 0.9k） ｜ Put Wall 78（-5.9%，弱）（OI 0.5k）
量化解读： 存量 Call 重｜ATM IV 33.7%｜历史 Rank 100%（近端代理）｜IV/RV 0.63×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 9,974 股

12-09（MEDIUM △）Top ΔOI: 84C +51 ｜ 79C -50
12-09（MEDIUM △）仓位参考: Max Pain 79 ｜ Call Wall 82（-1.0%，弱）（OI 0.2k） ｜ Put Wall 78（-5.9%）（OI 0.6k）

📆 12-11 Forward Structure
存量OI: C 29.8k / P 30.4k，今日变化ΔOI: C +11.1k / P +2.3k，平值价格ATM: C $2.26 / P $2.30 ｜ ATM IV 50.4%，净 delta 敞口 342k shares
Top ΔOI: C 84 +5,011 ｜ C 87 +4,894
仓位参考: Max Pain 80 ｜ Call Wall 87（+5.0%，弱）（OI 5.7k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 50.4%｜历史 Rank 100%（近端代理）｜IV/RV 0.93×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 341,575 股

📆 12-14 Forward Structure
存量OI: C 0.3k / P 0.5k，今日变化ΔOI: C +53 / P +95，平值价格ATM: C $2.78 / P $2.43 ｜ ATM IV 47.3%，净 delta 敞口 -1k shares
Top ΔOI: P 80 +52 ｜ P 88 +30 ｜ C 78 +19
仓位参考: Max Pain 79 ｜ Call Wall 78（-5.9%）（OI 93） ｜ Put Wall 78（-5.9%，弱）（OI 55）
量化解读： 存量 Put 重｜ATM IV 47.3%｜历史 Rank 100%（近端代理）｜IV/RV 0.88×（近似）｜净 delta 敞口 负 1,482 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-04/GDX_evening.json