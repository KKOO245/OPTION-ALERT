# 期权晨报 2026-12-08（快照 10:20 ET）

📊 市场环境

SPY $722.98 ｜ QQQ $646.62
VIX 22.74 ↓2.2%（5D +18.1%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 31.0（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据来源：全部更新自 2026-12-08

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-09 10:00　【高】成屋销售　预测 3.65 ｜ 实际 待公布 ｜ 前值 3.75
- 周三 12-09 14:00　【高】美联储利率决议　预测 4.25 ｜ 实际 待公布
- 周四 12-10 08:30　【高】Core Inflation Rate MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周四 12-10 08:30　【高】Core Inflation Rate YoY　预测 2.9 ｜ 实际 待公布 ｜ 前值 2.6
- 周四 12-10 08:30　【高】Inflation Rate MoM　预测 -0.1 ｜ 实际 待公布 ｜ 前值 0.4
- 周四 12-10 08:30　【高】Inflation Rate YoY　预测 3.7 ｜ 实际 待公布 ｜ 前值 3.7

🔍 重点速览: 今日无重点项（机械检查 highlight_v1）


## USAR

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
USAR  昨收 6.70 → 今开 6.70（+0.1%） | 较昨收变动（含盘初走势） ｜ 今日高 6.72 ｜ 低 6.31

Options: P/C成交量 0.35 | OI比 0.17 | ATM IV 122.4% | Skew -1.3pp | Term 0.84 | ExpMove ±24.6%（近端） | Rank 60%
量化视角： IV 中性（Rank 60%）｜期限结构倒挂（Term 0.84，近月 IV 高于远月）｜Put 保护异常便宜（Skew -1.3pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.17）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.35×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.17×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-11（3D）±24.6% ｜ 12-18（10D）±28.5% ｜ 12-24（16D）±29.7% ｜ 12-31（23D）±36.0%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 526,532 | GEX Change vs 上次快照 -557,105 | Flip: Primary Flip: 5.86（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 98%（带内） ｜ IV 有效性: VALID 208 / LOW 89 / INVALID 111
结构观察区: Primary Flip 5.86（全链重定价，覆盖 98%）
最近结构参考: Flip 6（现价高于该位 9.0%）
量化视角： 正 Gamma（53万，无历史分位）｜正 Gamma 减弱（56万）｜现价位于 Flip 上方 9.00%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 7（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 6（全链重定价，覆盖 98%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-11  C +0 / P +0 ｜ Activity LOW ｜ 3D
12-18  C +0 / P +0 ｜ Activity LOW ｜ 10D
12-24  C +0 / P +0 ｜ Activity LOW ｜ 16D
12-31  C +0 / P +0 ｜ Activity LOW ｜ 23D

📆 12-11 Forward Structure
存量OI: C 14.0k / P 2.4k，今日变化ΔOI: C +0 / P +0，平值价格ATM: C $1.51 / P $0.06 ｜ ATM IV 122.4%，净 delta 敞口 0 shares
仓位参考: Max Pain 7 ｜ Call Wall 7（+9.5%，弱）（OI 1.2k） ｜ Put Wall 6.5（+1.7%，弱）（OI 0.6k）
量化解读： 存量 Call 重｜ATM IV 122.4%｜历史 Rank 60%（近端代理）｜IV/RV 1.16×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 0 股

12-18（Activity LOW）仓位参考: Max Pain 10 ｜ Put Wall 7（+9.5%，弱）（OI 4.5k）

12-24（Activity LOW）仓位参考: Max Pain 8 ｜ Put Wall 7（+9.5%）（OI 0.2k）

12-31（Activity LOW）仓位参考: Max Pain 7 ｜ Put Wall 6（-6.1%，弱）（OI 0.1k）

📅 事件差分（观察，非因果）: 12-11（3D）ATM IV 122.4% vs 12-18 113.3%（差 +9.1pp）——覆盖 成屋销售、美联储利率决议、Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-08/USAR_morning.json