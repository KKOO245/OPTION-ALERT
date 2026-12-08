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


## QQQ

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
QQQ: 今开 646.23 → 收盘 649.73（+0.5%） ｜ 今日高 652.18 ｜ 低 643.97 ｜ 昨收 644.16 → 收盘 649.73（+0.9%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 1.02 | OI比 1.54 | ATM IV 26.5% | Skew 0.5pp | Term 1.01 | ExpMove ±1.5%（近端） | Rank 79%
量化视角： IV 历史高位（Rank 79%，期权偏贵）｜期限结构正常（Term 1.01）｜保护溢价薄（Skew 0.5pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 1.02×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 1.54×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Put-dominant
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 28% ｜ P/C OI(近端) 41%
量化视角的组合解读： Gamma 处于历史中位（GEX 分位 28%）｜近端持仓结构中性（P/C OI 分位 41%）——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-09（1D）±1.5% ｜ 12-10（2D）±2.3% ｜ 12-11（3D）±0.0% ｜ 12-14（6D）±3.1%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -337,978,452 | GEX Change vs 上次快照 144,444,657 | Flip: Primary Flip: 659.66（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 96%（带内） ｜ IV 有效性: VALID 3301 / LOW 643 / INVALID 2964
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 659.66（全链重定价，覆盖 96%）
最近结构参考: Flip 660（现价低于该位 1.5%）
量化视角： 负 Gamma（3.38亿，历史分位 28%，中性区）｜负 Gamma 缓解（+1.44亿）｜现价位于 Flip 下方 1.51%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 647（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 660（全链重定价，覆盖 96%）。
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
存量OI: C 76.6k / P 100.6k，今日变化ΔOI: 不计算（基准重建，见上方口径说明），平值价格ATM: C $4.55 / P $5.39 ｜ ATM IV 36.4%
仓位参考: Max Pain 658 ｜ Call Wall 660（+1.6%，弱）（OI 6.0k） ｜ Put Wall 645（-0.7%，弱）（OI 11.3k）
量化解读： 存量 Put 重｜ATM IV 36.4%｜历史 Rank 79%（近端代理）｜IV/RV 0.92×（近似）｜期限倒挂（近端 IV > 远月）

12-10（Activity LOW）仓位参考: Max Pain 650 ｜ Call Wall 650（+0.0%，弱）（OI 8.0k） ｜ Put Wall 640（-1.5%，弱）（OI 2.8k）

12-11（Activity LOW）仓位参考: Max Pain 657 ｜ Call Wall 660（+1.6%，弱）（OI 6.8k） ｜ Put Wall 650（+0.0%，弱）（OI 14.0k）

12-14（Activity LOW）仓位参考: Max Pain 656 ｜ Put Wall 660（+1.6%，弱）（OI 1.3k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-08/QQQ_evening.json