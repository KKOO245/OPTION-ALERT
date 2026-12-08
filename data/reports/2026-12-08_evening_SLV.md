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


## SLV

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SLV: 今开 40.87 → 收盘 40.72（-0.4%） ｜ 今日高 41.24 ｜ 低 40.53 ｜ 昨收 40.89 → 收盘 40.72（-0.4%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-15，窗口结束前不做对错判定）

Options: P/C成交量 0.46 | OI比 0.50 | ATM IV 70.6% | Skew 1.2pp | Term 0.70 | ExpMove ±3.0%（近端） | Rank 94%
量化视角： IV 历史高位（Rank 94%，期权偏贵）｜期限结构倒挂（Term 0.70，近月 IV 高于远月）｜保护溢价薄（Skew 1.2pp）｜存量 Call 偏重（OI比 0.50）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.46×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.50×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-09（1D）±3.0% ｜ 12-11（3D）±5.1% ｜ 12-14（6D）±5.8% ｜ 12-16（8D）±6.6%
   ⇒ IV–VIX Spread: +48.8pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 55,237,107 | GEX Change vs 上次快照 -2,034,578 | Flip: Primary Flip: 38.54（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 875 / LOW 272 / INVALID 853
结构观察区: Primary Flip 38.54（全链重定价，覆盖 99%）
最近结构参考: Flip 39（现价高于该位 5.7%）
量化视角： 正 Gamma（5524万，无历史分位）｜正 Gamma 减弱（203万）｜现价位于 Flip 上方 5.65%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 40（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 39（全链重定价，覆盖 99%）。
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
存量OI: C 28.9k / P 14.5k，今日变化ΔOI: 不计算（基准重建，见上方口径说明），平值价格ATM: C $0.73 / P $0.50 ｜ ATM IV 70.6%
仓位参考: Max Pain 40 ｜ Call Wall 44（+8.1%，弱）（OI 4.2k） ｜ Put Wall 40（-1.8%，弱）（OI 2.1k）
量化解读： 存量 Call 重｜ATM IV 70.6%｜历史 Rank 94%（近端代理）｜IV/RV 1.34×（近似）｜期限倒挂（近端 IV > 远月）

12-11（Activity LOW）仓位参考: Max Pain 40 ｜ Call Wall 44（+8.1%，弱）（OI 7.4k） ｜ Put Wall 40（-1.8%）（OI 11.4k）

12-14（Activity LOW）仓位参考: Max Pain 40 ｜ Call Wall 42（+3.1%，弱）（OI 1.4k）

12-16（Activity LOW）仓位参考: Max Pain 40 ｜ Call Wall 40（-1.8%）（OI 0.7k） ｜ Put Wall 39.5（-3.0%）（OI 0.4k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime RANGE | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-08/SLV_evening.json