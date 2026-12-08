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


## SPY

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SPY: 今开 722.79 → 收盘 724.36（+0.2%） ｜ 今日高 725.82 ｜ 低 719.36 ｜ 昨收 721.14 → 收盘 724.36（+0.4%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 1.24 | OI比 1.14 | ATM IV 18.1% | Skew 0.3pp | Term 0.98 | ExpMove ±1.0%（近端） | Rank 76%
量化视角： IV 历史高位（Rank 76%，期权偏贵）｜期限结构正常（Term 0.98）｜保护溢价薄（Skew 0.3pp）｜当日成交偏 Put（P/C量 1.24）——观察点，非方向信号
   ⇒ Put/Call Volume: 1.24×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 1.14×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量接近均衡
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 37% ｜ P/C OI(近端) 5%
量化视角的组合解读： Gamma 处于历史中位（GEX 分位 37%）｜近端持仓极端 Call 重（P/C OI 分位 5%，历史极低区）——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-09（1D）±1.0% ｜ 12-10（2D）±1.4% ｜ 12-11（3D）±1.7% ｜ 12-14（6D）±2.0%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -848,547,310 | GEX Change vs 上次快照 203,343,846 | Flip: Primary Flip: 733.56（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 94%（带内） ｜ IV 有效性: VALID 2991 / LOW 624 / INVALID 2703
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 733.56（全链重定价，覆盖 94%）
最近结构参考: Flip 734（现价低于该位 1.3%）
量化视角： 负 Gamma（8.49亿，历史分位 37%，中性区）｜负 Gamma 缓解（+2.03亿）｜现价位于 Flip 下方 1.25%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 722（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 734（全链重定价，覆盖 94%）。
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
存量OI: C 183.5k / P 348.4k，今日变化ΔOI: 不计算（基准重建，见上方口径说明），平值价格ATM: C $3.47 / P $3.81 ｜ ATM IV 24.0%
仓位参考: Max Pain 728 ｜ Call Wall 743（+2.6%，弱）（OI 5.9k） ｜ Put Wall 705（-2.7%，弱）（OI 72.3k）
量化解读： 存量 Put 重｜ATM IV 24.0%｜历史 Rank 76%（近端代理）｜IV/RV 0.93×（近似）｜期限倒挂（近端 IV > 远月）

12-10（Activity LOW）仓位参考: Max Pain 731 ｜ Call Wall 745（+2.8%，弱）（OI 7.8k） ｜ Put Wall 730（+0.8%，弱）（OI 25.4k）

12-11（Activity LOW）仓位参考: Max Pain 730 ｜ Call Wall 745（+2.8%，弱）（OI 12.4k） ｜ Put Wall 715（-1.3%，弱）（OI 22.8k）

12-14（Activity LOW）仓位参考: Max Pain 730 ｜ Call Wall 735（+1.5%，弱）（OI 3.3k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-08/SPY_evening.json