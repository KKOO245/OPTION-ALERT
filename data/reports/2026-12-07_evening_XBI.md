# 期权晚报 2026-12-07（快照 16:40 ET）

📊 市场环境

SPY $721.14 ｜ QQQ $644.16
VIX 23.26 ↑7.3%（5D +5.9%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 32.0（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据来源：无更新，来源自 2026-12-05

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-09 10:00　【高】成屋销售　预测 3.65 ｜ 实际 待公布 ｜ 前值 3.75
- 周三 12-09 14:00　【高】美联储利率决议　预测 4.25 ｜ 实际 待公布
- 周四 12-10 08:30　【高】Core Inflation Rate MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周四 12-10 08:30　【高】Core Inflation Rate YoY　预测 2.9 ｜ 实际 待公布 ｜ 前值 2.6
- 周四 12-10 08:30　【高】Inflation Rate MoM　预测 -0.1 ｜ 实际 待公布 ｜ 前值 0.4
- 周四 12-10 08:30　【高】Inflation Rate YoY　预测 3.7 ｜ 实际 待公布 ｜ 前值 3.7

🔍 重点速览: 今日无重点项（机械检查 highlight_v1）


## XBI

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
XBI: 今开 162.74 → 收盘 161.60（-0.7%） ｜ 今日高 163.03 ｜ 低 159.90 ｜ 昨收 164.49 → 收盘 161.60（-1.8%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.28 | OI比 5.87 | ATM IV 35.7% | Skew 5.6pp | Term 1.00 | ExpMove ±1.6%（近端） | Rank 60%
量化视角： IV 中性（Rank 60%）｜期限结构正常（Term 1.00）｜保护溢价中性（Skew 5.6pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.28×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 5.87×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 12-11（4D）±1.6% ｜ 12-18（11D）±8.9% ｜ 12-24（17D）±2.3% ｜ 12-31（24D）±9.1%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 34,012,730 | GEX Change vs 上次快照 -1,302,014 | Flip: Primary Flip: 152.94（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 98%（带内） ｜ IV 有效性: VALID 416 / LOW 137 / INVALID 373
结构观察区: Primary Flip 152.94（全链重定价，覆盖 98%）
最近结构参考: Flip 153（现价高于该位 5.7%）
量化视角： 正 Gamma（3401万，无历史分位）｜正 Gamma 减弱（130万）｜现价位于 Flip 上方 5.66%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 150（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 153（全链重定价，覆盖 98%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-11  C +0 / P +0 ｜ Activity LOW ｜ 4D
12-18  C +0 / P +0 ｜ Activity LOW ｜ 11D
12-24  C +0 / P +0 ｜ Activity LOW ｜ 17D
12-31  C +0 / P +0 ｜ Activity LOW ｜ 24D

📆 12-11 Forward Structure
存量OI: C 2.9k / P 16.8k，今日变化ΔOI: C +0 / P +0，平值价格ATM: C $2.65 / P $0.00 ｜ ATM IV 35.7%，净 delta 敞口 0 shares
仓位参考: Max Pain 150 ｜ Call Wall 162（+0.2%，弱）（OI 0.9k）
量化解读： 存量 Put 重｜ATM IV 35.7%｜历史 Rank 60%（近端代理）｜IV/RV 1.04×（近似）｜净 delta 敞口 正 0 股

12-18（Activity LOW）仓位参考: Max Pain 140

12-24（Activity LOW）仓位参考: Max Pain 154 ｜ Call Wall 155（-4.1%）（OI 0.3k） ｜ Put Wall 160（-1.0%，弱）（OI 0.1k）

12-31（Activity LOW）仓位参考: Max Pain 154 ｜ Call Wall 162（+0.2%）（OI 0.1k） ｜ Put Wall 154（-4.7%，弱）（OI 40）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-07/XBI_evening.json