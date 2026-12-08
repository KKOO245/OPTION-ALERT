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


## GDX

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
GDX: 今开 82.48 → 收盘 81.49（-1.2%） ｜ 今日高 83.05 ｜ 低 81.38 ｜ 昨收 82.20 → 收盘 81.49（-0.9%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-15，窗口结束前不做对错判定）

Options: P/C成交量 0.47 | OI比 0.87 | ATM IV 56.9% | Skew -1.5pp | Term 0.78 | ExpMove ±2.8%（近端） | Rank 89%
量化视角： IV 历史高位（Rank 89%，期权偏贵）｜期限结构倒挂（Term 0.78，近月 IV 高于远月）｜Put 保护异常便宜（Skew -1.5pp，Put IV < Call IV）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.47×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.87×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-09（1D）±2.8% ｜ 12-11（3D）±4.7% ｜ 12-14（6D）±5.3% ｜ 12-16（8D）±6.5%
   ⇒ IV–VIX Spread: +35.1pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 14,948,982 | GEX Change vs 上次快照 -17,226,967 | Flip: Primary Flip: 80.80（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 720 / LOW 219 / INVALID 473
结构观察区: Primary Flip 80.80（全链重定价，覆盖 100%）
最近结构参考: Flip 81（现价高于该位 0.9%）
量化视角： 正 Gamma（1495万，无历史分位）｜正 Gamma 减弱（1723万）｜现价位于 Flip 上方 0.86%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 82（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 81（全链重定价，覆盖 100%）。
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
存量OI: C 8.2k / P 7.1k，今日变化ΔOI: 不计算（基准重建，见上方口径说明），平值价格ATM: C $1.56 / P $0.72 ｜ ATM IV 56.9%
仓位参考: Max Pain 82 ｜ Call Wall 83（+1.9%，弱）（OI 2.4k） ｜ Put Wall 80（-1.8%）（OI 2.5k）
量化解读： 存量两侧均衡｜ATM IV 56.9%｜历史 Rank 89%（近端代理）｜IV/RV 1.08×（近似）｜期限倒挂（近端 IV > 远月）

12-11（Activity LOW）仓位参考: Max Pain 80 ｜ Call Wall 84（+3.1%，弱）（OI 25.4k） ｜ Put Wall 77（-5.5%，弱）（OI 2.7k）

12-14（Activity LOW）仓位参考: Max Pain 80 ｜ Call Wall 85（+4.3%，弱）（OI 0.1k） ｜ Put Wall 80（-1.8%）（OI 0.3k）

12-16（Activity LOW）仓位参考: Max Pain 79 ｜ Call Wall 84（+3.1%）（OI 2.1k） ｜ Put Wall 78（-4.3%）（OI 43）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime DOWN | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 3 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-08/GDX_evening.json