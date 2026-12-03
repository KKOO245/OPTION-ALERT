# 期权晨报 2026-12-03（快照 10:20 ET）

📊 市场环境

SPY $734.91 ｜ QQQ $669.29
VIX 19.52 ↑6.2%（5D -27.2%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 46.6（neutral）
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

🔍 重点速览: 今日无重点项（机械检查 highlight_v1）


## XBI

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
XBI  昨收 164.29 → 今开 163.40（-0.5%） | 较昨收变动（含盘初走势） ｜ 今日高 165.20 ｜ 低 162.47

Options: P/C成交量 4.01 | OI比 10.20 | ATM IV 39.7% | Skew 3.5pp | Term 0.89 | ExpMove ±7.8%（近端） | Rank 79%
量化视角： IV 历史高位（Rank 79%，期权偏贵）｜期限结构倒挂（Term 0.89，近月 IV 高于远月）｜保护溢价中性（Skew 3.5pp）｜当日成交偏 Put（P/C量 4.01）——观察点，非方向信号
   ⇒ Put/Call Volume: 4.01×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 10.20×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 12-04（1D）±7.8% ｜ 12-11（8D）±10.6% ｜ 12-18（15D）±7.7% ｜ 12-24（21D）±2.1%
   ⇒ IV–VIX Spread: +20.2pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 33,997,684 | GEX Change vs 上次快照 -3,232,166 | Flip: Primary Flip: 152.58（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 98%（带内） ｜ IV 有效性: VALID 354 / LOW 99 / INVALID 395
结构观察区: Primary Flip 152.58（全链重定价，覆盖 98%）
最近结构参考: Flip 153（现价高于该位 6.9%）
量化视角： 正 Gamma（3400万，无历史分位）｜正 Gamma 减弱（323万）｜现价位于 Flip 上方 6.90%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 154（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 153（全链重定价，覆盖 98%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-04  C +0 / P +0 ｜ Activity LOW ｜ 1D
12-11  C +0 / P +0 ｜ Activity LOW ｜ 8D
12-18  C +0 / P +0 ｜ Activity LOW ｜ 15D
12-24  C +0 / P +0 ｜ Activity LOW ｜ 21D

📆 12-04 Forward Structure
存量OI: C 1.7k / P 17.7k，今日变化ΔOI: C +0 / P +0，平值价格ATM: C $1.48 / P $11.32 ｜ ATM IV 39.7%，净 delta 敞口 0 shares
仓位参考: Max Pain 154 ｜ Call Wall 157.5（-3.4%，弱）（OI 0.2k）
量化解读： 存量 Put 重｜ATM IV 39.7%｜历史 Rank 79%（近端代理）｜IV/RV 1.07×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 0 股

12-11（Activity LOW）仓位参考: Max Pain 150 ｜ Call Wall 162（-0.7%，弱）（OI 0.9k）

12-18（Activity LOW）仓位参考: Max Pain 140

12-24（Activity LOW）仓位参考: Max Pain 154 ｜ Call Wall 155（-5.0%）（OI 0.3k） ｜ Put Wall 160（-1.9%，弱）（OI 0.1k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-03/XBI_morning.json