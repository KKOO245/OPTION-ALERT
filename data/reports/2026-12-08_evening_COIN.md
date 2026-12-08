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

🔍 重点速览
🟡 **事件差分**: 12-11 ATM IV 102.4% vs 12-18 88.6%（差 +13.8pp）
   ⇒ 覆盖事件的期限隐含波动相对相邻期限偏高（观察，非因果）


## COIN

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
COIN: 今开 98.53 → 收盘 98.67（+0.1%） ｜ 今日高 99.71 ｜ 低 94.82 ｜ 昨收 98.55 → 收盘 98.67（+0.1%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-15，窗口结束前不做对错判定）

Options: P/C成交量 0.90 | OI比 0.80 | ATM IV 102.4% | Skew 3.8pp | Term 0.80 | ExpMove ±7.4%（近端） | Rank 87%
量化视角： IV 历史高位（Rank 87%，期权偏贵）｜期限结构倒挂（Term 0.80，近月 IV 高于远月）｜保护溢价中性（Skew 3.8pp）｜存量 Call 偏重（OI比 0.80）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.90×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.80×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-11（3D）±7.4% ｜ 12-18（10D）±11.4% ｜ 12-24（16D）±13.6% ｜ 12-31（23D）±16.0%
   ⇒ IV–VIX Spread: +80.6pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 7,032,728 | GEX Change vs 上次快照 666,894 | Flip: Primary Flip: 94.09（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 438 / LOW 247 / INVALID 305
结构观察区: Primary Flip 94.09（全链重定价，覆盖 100%）
最近结构参考: Flip 94（现价高于该位 4.9%）
量化视角： 正 Gamma（703万，无历史分位）｜正 Gamma 增强（+67万）｜现价位于 Flip 上方 4.86%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 96（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 94（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-11  C N/A / P N/A ｜ Activity N/A ｜ 3D
12-18  C N/A / P N/A ｜ Activity N/A ｜ 10D
12-24  C N/A / P N/A ｜ Activity N/A ｜ 16D
12-31  C N/A / P N/A ｜ Activity N/A ｜ 23D
※ ΔOI 口径：基准重建（CBOE 恢复首日，ΔOI 不计算） —— CBOE 冻结后恢复首日，基线重建中，ΔOI 不计算

📆 12-11 Forward Structure
存量OI: C 68.4k / P 55.0k，今日变化ΔOI: 不计算（基准重建，见上方口径说明），平值价格ATM: C $3.47 / P $3.85 ｜ ATM IV 102.4%
仓位参考: Max Pain 96 ｜ Call Wall 100（+1.3%，弱）（OI 7.6k） ｜ Put Wall 89（-9.8%，弱）（OI 5.3k）
量化解读： 存量 Call 重｜ATM IV 102.4%｜历史 Rank 87%（近端代理）｜IV/RV 1.37×（近似）｜期限倒挂（近端 IV > 远月）

12-18（Activity LOW）仓位参考: Max Pain 120 ｜ Call Wall 100（+1.3%，弱）（OI 3.4k） ｜ Put Wall 100（+1.3%，弱）（OI 2.9k）

12-24（Activity LOW）仓位参考: Max Pain 102 ｜ Call Wall 105（+6.4%，弱）（OI 0.7k） ｜ Put Wall 90（-8.8%，弱）（OI 1.0k）

12-31（Activity LOW）仓位参考: Max Pain 105 ｜ Call Wall 95（-3.7%，弱）（OI 0.4k）

📅 事件差分（观察，非因果）: 12-11（3D）ATM IV 102.4% vs 12-18 88.6%（差 +13.8pp）——覆盖 成屋销售、美联储利率决议、Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime RANGE | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 3 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-08/COIN_evening.json