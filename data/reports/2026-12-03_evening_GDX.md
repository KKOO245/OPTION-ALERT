# 期权晚报 2026-12-03（快照 16:40 ET）

📊 市场环境

SPY $739.18 ｜ QQQ $672.16
VIX 18.46 ↑0.4%（5D -31.1%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 47.2（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据来源：全部更新自 2026-12-03

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周四 12-03 10:00　【高】ISM 非制造业 PMI　预测 54.5 ｜ 实际 55.8 ｜ 前值 54.5　✅ 今日已公布
- 周五 12-04 08:30　【高】Non Farm Payrolls　预测 90 ｜ 实际 待公布 ｜ 前值 165
- 周五 12-04 08:30　【高】失业率　预测 4.1 ｜ 实际 待公布 ｜ 前值 4.1
- 周五 12-04 10:00　【高】密歇根消费者信心 Consumer Sentiment Prel　预测 53 ｜ 实际 待公布 ｜ 前值 51

🔍 重点速览
🔴 **事件差分**: 12-04（1D）ATM IV 58.5% vs 12-07 41.4%（差 +17.1pp），覆盖 ISM 非制造业 PMI、Non Farm Payrolls、失业率、密歇根消费者信心 Consumer Sentiment Prel
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-04 78P ΔOI +2,001（距现价 -3.2%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-07 81C ΔOI +537 占该期限总 OI 10.9%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## GDX

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
GDX: 今开 82.11 → 收盘 81.07（-1.3%） ｜ 今日高 82.92 ｜ 低 81.07 ｜ 昨收 79.58 → 收盘 81.07（+1.9%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-10，窗口结束前不做对错判定）

Options: P/C成交量 0.63 | OI比 0.45 | ATM IV 58.5% | Skew -4.5pp | Term 0.77 | ExpMove ±2.4%（近端） | Rank 92%
量化视角： IV 历史高位（Rank 92%，期权偏贵）｜期限结构倒挂（Term 0.77，近月 IV 高于远月）｜Put 保护异常便宜（Skew -4.5pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.45）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.63×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.45×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-04（1D）±2.4% ｜ 12-07（4D）±3.4% ｜ 12-09（6D）±5.2% ｜ 12-11（8D）±5.8%
   ⇒ IV–VIX Spread: +40.0pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 40,272,798 | GEX Change vs 上次快照 -6,031,263 | Flip: Primary Flip: 77.62（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 95%（带内） ｜ IV 有效性: VALID 587 / LOW 179 / INVALID 466
结构观察区: Primary Flip 77.62（全链重定价，覆盖 95%）
最近结构参考: Flip 78（现价高于该位 4.4%）
量化视角： 正 Gamma（4027万，无历史分位）｜正 Gamma 减弱（603万）｜现价位于 Flip 上方 4.44%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 76（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 78（全链重定价，覆盖 95%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-04  C -1.7k / P +4.0k ｜ Activity HIGH ｜ 1D
12-07  C +1.0k / P +0.3k ｜ Activity HIGH ｜ 4D
12-09  C +0.3k / P -6 ｜ Activity HIGH ｜ 6D
12-11  C +5.2k / P +12.2k ｜ Activity HIGH ｜ 8D

📆 12-04 Forward Structure
存量OI: C 78.3k / P 35.1k，今日变化ΔOI: C -1.7k / P +4.0k，平值价格ATM: C $1.04 / P $0.92 ｜ ATM IV 58.5%，净 delta 敞口 -358k shares
Top ΔOI: C 76 -3,407 ｜ P 78 +2,001 ｜ P 78 +1,418
仓位参考: Max Pain 76 ｜ Call Wall 79（-2.6%，弱）（OI 17.0k） ｜ Put Wall 76（-6.3%，弱）（OI 3.0k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 58.5%｜历史 Rank 92%（近端代理）｜IV/RV 1.04×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 358,047 股

📆 12-07 Forward Structure
存量OI: C 3.0k / P 1.9k，今日变化ΔOI: C +1.0k / P +0.3k，平值价格ATM: C $1.64 / P $1.15 ｜ ATM IV 41.4%，净 delta 敞口 39k shares
Top ΔOI: C 81 +537 ｜ P 78 +241 ｜ C 83 +218
仓位参考: Max Pain 77 ｜ Call Wall 81（-0.1%，弱）（OI 0.8k） ｜ Put Wall 78（-3.8%，弱）（OI 0.5k）
量化解读： 存量 Call 重｜ATM IV 41.4%｜历史 Rank 92%（近端代理）｜IV/RV 0.74×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 38,745 股

📆 12-09 Forward Structure
存量OI: C 0.9k / P 1.1k，今日变化ΔOI: C +0.3k / P -6，平值价格ATM: C $2.46 / P $1.75 ｜ ATM IV 47.4%，净 delta 敞口 14k shares
Top ΔOI: C 79 +108 ｜ C 82 +88 ｜ C 84 +22
仓位参考: Max Pain 79 ｜ Call Wall 82（+1.1%，弱）（OI 0.2k） ｜ Put Wall 78（-3.8%）（OI 0.6k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 47.4%｜历史 Rank 92%（近端代理）｜IV/RV 0.84×（近似）｜净 delta 敞口 正 13,674 股

📆 12-11 Forward Structure
存量OI: C 18.8k / P 28.0k，今日变化ΔOI: C +5.2k / P +12.2k，平值价格ATM: C $2.59 / P $2.14 ｜ ATM IV 48.5%，净 delta 敞口 -16k shares
Top ΔOI: P 74 +5,662 ｜ P 77 +3,039 ｜ C 83 +2,935
仓位参考: Max Pain 79 ｜ Call Wall 83（+2.4%，弱）（OI 3.1k） ｜ Put Wall 77（-5.0%，弱）（OI 3.6k）
量化解读： 存量 Put 重｜ATM IV 48.5%｜历史 Rank 92%（近端代理）｜IV/RV 0.86×（近似）｜净 delta 敞口 负 16,015 股

📅 事件差分（观察，非因果）: 12-04（1D）ATM IV 58.5% vs 12-07 41.4%（差 +17.1pp）——覆盖 ISM 非制造业 PMI、Non Farm Payrolls、失业率、密歇根消费者信心 Consumer Sentiment Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime DOWN | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-03/GDX_evening.json