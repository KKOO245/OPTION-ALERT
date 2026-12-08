# 期权晚报 2026-12-08（快照 16:40 ET）

📊 市场环境

SPY $724.36 ｜ QQQ $649.73
VIX 21.83 ↓6.2%（5D +13.3%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 30.7（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-08 21:40） ｜ ΔOI 口径：基准重建（CBOE 恢复首日，ΔOI 不计算）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-09 10:00　【高】成屋销售　预测 3.65 ｜ 实际 待公布 ｜ 前值 3.75
- 周三 12-09 14:00　【高】美联储利率决议　预测 4.25 ｜ 实际 待公布
- 周四 12-10 08:30　【高】Core Inflation Rate MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周四 12-10 08:30　【高】Core Inflation Rate YoY　预测 2.9 ｜ 实际 待公布 ｜ 前值 2.6
- 周四 12-10 08:30　【高】Inflation Rate MoM　预测 -0.1 ｜ 实际 待公布 ｜ 前值 0.4
- 周四 12-10 08:30　【高】Inflation Rate YoY　预测 3.7 ｜ 实际 待公布 ｜ 前值 3.7

🔍 重点速览: 今日无重点项（机械检查 highlight_v1）


## IWM

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
IWM: 今开 271.97 → 收盘 270.49（-0.5%） ｜ 今日高 272.08 ｜ 低 268.94 ｜ 昨收 271.44 → 收盘 270.49（-0.3%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 1.04 | OI比 1.30 | ATM IV 23.3% | Skew -51.7pp | Term 0.89 | ExpMove ±1.3%（近端） | Rank 37%
量化视角： IV 中性（Rank 37%）｜期限结构倒挂（Term 0.89，近月 IV 高于远月）｜Put 保护异常便宜（Skew -51.7pp，Put IV < Call IV）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 1.04×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 1.30×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 12-09（1D）±1.3% ｜ 12-10（2D）±1.8% ｜ 12-11（3D）±0.0% ｜ 12-14（6D）±2.4%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -987,661,430 | GEX Change vs 上次快照 78,303,202 | Flip: Primary Flip: 281.23（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 95%（带内） ｜ IV 有效性: VALID 1283 / LOW 231 / INVALID 1388
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 281.23（全链重定价，覆盖 95%）
Put Wall 260（弱结构｜现价高于该位 4.0%）
最近结构参考: Flip 281（现价低于该位 3.8%）
量化视角： 负 Gamma（9.88亿，无历史分位）｜负 Gamma 缓解（+7830万）｜现价位于 Flip 下方 3.82%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 260（Put Wall，弱结构）；上方 273（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 281（全链重定价，覆盖 95%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-09  C N/A / P N/A ｜ Activity N/A ｜ 1D
12-10  C N/A / P N/A ｜ Activity N/A ｜ 2D
12-11  C N/A / P N/A ｜ Activity N/A ｜ 3D
12-14  C N/A / P N/A ｜ Activity N/A ｜ 6D
※ ΔOI 口径：基准重建（CBOE 恢复首日，ΔOI 不计算） —— CBOE 冻结后恢复首日，基线重建中，ΔOI 不计算

📆 12-09 Forward Structure
存量OI: C 20.0k / P 25.4k，今日变化ΔOI: 不计算（基准重建，见上方口径说明），平值价格ATM: C $2.04 / P $1.53 ｜ ATM IV 30.8%
仓位参考: Max Pain 274 ｜ Call Wall 286（+5.7%，弱）（OI 2.5k） ｜ Put Wall 270（-0.2%）（OI 4.7k）
量化解读： 存量 Put 重｜ATM IV 30.8%｜历史 Rank 37%（近端代理）｜IV/RV 1.38×（近似）｜期限倒挂（近端 IV > 远月）

12-10（Activity LOW）仓位参考: Max Pain 275 ｜ Call Wall 287（+6.1%）（OI 10.4k） ｜ Put Wall 266（-1.7%，弱）（OI 20.7k）

12-11（Activity LOW）仓位参考: Max Pain 275 ｜ Call Wall 278（+2.8%，弱）（OI 9.5k） ｜ Put Wall 259（-4.2%，弱）（OI 15.9k）

12-14（Activity LOW）仓位参考: Max Pain 275 ｜ Call Wall 275（+1.7%，弱）（OI 1.8k） ｜ Put Wall 270（-0.2%，弱）（OI 1.0k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-08/IWM_evening.json