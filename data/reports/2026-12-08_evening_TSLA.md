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


## TSLA

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
TSLA: 今开 359.55 → 收盘 364.70（+1.4%） ｜ 今日高 366.51 ｜ 低 351.94 ｜ 昨收 368.12 → 收盘 364.70（-0.9%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.85 | OI比 0.78 | ATM IV 58.7% | Skew 4.1pp | Term 0.88 | ExpMove ±2.5%（近端） | Rank 68%
量化视角： IV 中性（Rank 68%）｜期限结构倒挂（Term 0.88，近月 IV 高于远月）｜保护溢价中性（Skew 4.1pp）｜存量 Call 偏重（OI比 0.78）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.85×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.78×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-09（1D）±2.5% ｜ 12-11（3D）±0.0% ｜ 12-14（6D）±5.3% ｜ 12-16（8D）±6.5%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) 6,206,430 | GEX Change vs 上次快照 28,563,521 | Flip: Primary Flip: 363.15（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 97%（带内） ｜ IV 有效性: VALID 1203 / LOW 320 / INVALID 1415
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 363.15（全链重定价，覆盖 97%）
最近结构参考: Flip 363（现价高于该位 0.4%）
量化视角： 正 Gamma（621万，无历史分位）｜由负转正（+2856万）｜现价位于 Flip 上方 0.43%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 375（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 363（全链重定价，覆盖 97%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-09  C N/A / P N/A ｜ Activity N/A ｜ 1D
12-11  C N/A / P N/A ｜ Activity N/A ｜ 3D
12-14  C N/A / P N/A ｜ Activity N/A ｜ 6D
12-16  C N/A / P N/A ｜ Activity N/A ｜ 8D
※ ΔOI 口径：基准重建（CBOE 恢复首日，ΔOI 不计算） —— CBOE 冻结后恢复首日，基线重建中，ΔOI 不计算

📆 12-09 Forward Structure
存量OI: C 53.5k / P 41.6k，今日变化ΔOI: 不计算（基准重建，见上方口径说明），平值价格ATM: C $4.34 / P $4.71 ｜ ATM IV 58.7%
仓位参考: Max Pain 375 ｜ Call Wall 400（+9.7%，弱）（OI 5.2k） ｜ Put Wall 367.5（+0.8%）（OI 7.8k）
量化解读： 存量 Call 重｜ATM IV 58.7%｜历史 Rank 68%（近端代理）｜IV/RV 0.84×（近似）｜期限倒挂（近端 IV > 远月）

12-11（Activity LOW）仓位参考: Max Pain 380 ｜ Call Wall 400（+9.7%，弱）（OI 6.0k）

12-14（Activity LOW）仓位参考: Max Pain 375 ｜ Call Wall 390（+6.9%）（OI 18.3k） ｜ Put Wall 345（-5.4%，弱）（OI 0.5k）

12-16（Activity LOW）仓位参考: Max Pain 400 ｜ Call Wall 400（+9.7%，弱）（OI 0.3k） ｜ Put Wall 400（+9.7%，弱）（OI 0.6k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-08/TSLA_evening.json