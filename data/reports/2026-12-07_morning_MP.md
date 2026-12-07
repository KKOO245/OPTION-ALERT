# 期权晨报 2026-12-07（快照 10:20 ET）

📊 市场环境

SPY $723.28 ｜ QQQ $646.62
VIX 22.86 ↑5.5%（5D +4.1%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 33.3（fear）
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


## MP

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
MP  昨收 39.66 → 今开 38.90（-1.9%） | 较昨收变动（含盘初走势） ｜ 今日高 39.40 ｜ 低 38.16

Options: P/C成交量 0.37 | OI比 0.53 | ATM IV 69.8% | Skew 6.8pp | Term 1.01 | ExpMove ±14.4%（近端） | Rank 52%
量化视角： IV 中性（Rank 52%）｜期限结构正常（Term 1.01）｜保护溢价显著（Skew 6.8pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.53）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.37×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.53×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-11（4D）±14.4% ｜ 12-18（11D）±3.7% ｜ 12-24（17D）±16.1% ｜ 12-31（24D）±18.2%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 3,364,655 | GEX Change vs 上次快照 -1,274,607 | Flip: Primary Flip: 35.87（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 177 / LOW 39 / INVALID 146
结构观察区: Primary Flip 35.87（全链重定价，覆盖 100%）
Put Wall 40（弱结构｜现价低于该位 2.6%）
最近结构参考: Put Wall 40（现价低于该位 2.6%）
量化视角： 正 Gamma（336万，无历史分位）｜正 Gamma 减弱（127万）｜现价位于 Flip 上方 8.64%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 38（MaxPain，仅结算参考）；上方 40（Put Wall，弱结构）。
• Gamma 区域：切换参考 36（全链重定价，覆盖 100%）。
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
存量OI: C 2.4k / P 1.3k，今日变化ΔOI: C +0 / P +0，平值价格ATM: C $0.96 / P $4.65 ｜ ATM IV 69.8%，净 delta 敞口 0 shares
仓位参考: Max Pain 38 ｜ Call Wall 38（-2.5%，弱）（OI 0.8k） ｜ Put Wall 42（+7.8%）（OI 0.5k）
量化解读： 存量 Call 重｜ATM IV 69.8%｜历史 Rank 52%（近端代理）｜IV/RV 1.17×（近似）｜净 delta 敞口 正 0 股

12-18（Activity LOW）仓位参考: Max Pain 45 ｜ Call Wall 40（+2.6%，弱）（OI 11.8k） ｜ Put Wall 40（+2.6%，弱）（OI 4.6k）

12-24（Activity LOW）仓位参考: Max Pain 40 ｜ Call Wall 40（+2.6%，弱）（OI 70） ｜ Put Wall 38（-2.5%，弱）（OI 97）

12-31（Activity LOW）仓位参考: Max Pain 38 ｜ Call Wall 40（+2.6%）（OI 0.1k） ｜ Put Wall 36（-7.6%，弱）（OI 24）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-07/MP_morning.json