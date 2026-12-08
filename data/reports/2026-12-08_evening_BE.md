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
🔴 **事件差分**: 12-11（3D）ATM IV 123.9% vs 12-18 105.6%（差 +18.3pp），覆盖 成屋销售、美联储利率决议、Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）


## BE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
BE: 今开 196.96 → 收盘 188.74（-4.2%） ｜ 今日高 197.50 ｜ 低 182.02 ｜ 昨收 195.27 → 收盘 188.74（-3.3%）
Target 等待验证: 3D 收盘涨跌 <= -0.02（3D） — PENDING（评估日 ≈ 2026-12-11，窗口结束前不做对错判定）

Options: P/C成交量 0.62 | OI比 0.84 | ATM IV 123.9% | Skew 10.4pp | Term 0.73 | ExpMove ±9.1%（近端） | Rank 79%
量化视角： IV 历史高位（Rank 79%，期权偏贵）｜期限结构倒挂（Term 0.73，近月 IV 高于远月）｜保护溢价显著（Skew 10.4pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.84）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.62×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.84×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-11（3D）±9.1% ｜ 12-18（10D）±14.1% ｜ 12-24（16D）±16.4% ｜ 12-31（23D）±18.7%
   ⇒ IV–VIX Spread: +102.0pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -3,954,725 | GEX Change vs 上次快照 241,710 | Flip: Primary Flip: 198.45（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 655 / LOW 144 / INVALID 179
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 198.45（全链重定价，覆盖 100%）
Call Wall 200（弱结构｜现价低于该位 5.6%）
最近结构参考: Flip 198（现价低于该位 4.9%）
量化视角： 负 Gamma（395万，无历史分位）｜负 Gamma 缓解（+24万）｜现价位于 Flip 下方 4.89%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 200（MaxPain，仅结算参考） / 200（Call Wall，弱结构）。
• Gamma 区域：切换参考 198（全链重定价，覆盖 100%）。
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
存量OI: C 30.1k / P 25.1k，今日变化ΔOI: 不计算（基准重建，见上方口径说明），平值价格ATM: C $9.30 / P $7.78 ｜ ATM IV 123.9%
仓位参考: Max Pain 200 ｜ Call Wall 200（+6.0%，弱）（OI 1.5k） ｜ Put Wall 175（-7.3%，弱）（OI 2.1k）
量化解读： 存量 Call 重｜ATM IV 123.9%｜历史 Rank 79%（近端代理）｜IV/RV 0.91×（近似）｜期限倒挂（近端 IV > 远月）

12-18（Activity LOW）仓位参考: Max Pain 200 ｜ Call Wall 200（+6.0%，弱）（OI 5.8k） ｜ Put Wall 200（+6.0%，弱）（OI 7.0k）

12-24（Activity LOW）仓位参考: Max Pain 180 ｜ Call Wall 180（-4.6%，弱）（OI 0.5k） ｜ Put Wall 170（-9.9%，弱）（OI 0.6k）

12-31（Activity LOW）仓位参考: Max Pain 190 ｜ Call Wall 200（+6.0%，弱）（OI 0.5k） ｜ Put Wall 175（-7.3%，弱）（OI 0.5k）

📅 事件差分（观察，非因果）: 12-11（3D）ATM IV 123.9% vs 12-18 105.6%（差 +18.3pp）——覆盖 成屋销售、美联储利率决议、Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 1（? put_buy_confirmation）
验证状态: N=114 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=114）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-08/BE_evening.json