# 期权晚报 2026-12-08（快照 16:40 ET）

📊 市场环境

SPY $724.36 ｜ QQQ $649.73
VIX 21.83 ↓6.2%（5D +13.3%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 30.7（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-11-26 01:05） —— 已自动降级 ｜ ΔOI 口径：跨源衔接（LOW，仅作参考，不进 Activity）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-09 10:00　【高】成屋销售　预测 3.65 ｜ 实际 待公布 ｜ 前值 3.75
- 周三 12-09 14:00　【高】美联储利率决议　预测 4.25 ｜ 实际 待公布
- 周四 12-10 08:30　【高】Core Inflation Rate MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周四 12-10 08:30　【高】Core Inflation Rate YoY　预测 2.9 ｜ 实际 待公布 ｜ 前值 2.6
- 周四 12-10 08:30　【高】Inflation Rate MoM　预测 -0.1 ｜ 实际 待公布 ｜ 前值 0.4
- 周四 12-10 08:30　【高】Inflation Rate YoY　预测 3.7 ｜ 实际 待公布 ｜ 前值 3.7

🔍 重点速览
🟡 **近现价集中开仓**: 12-11 155P ΔOI +3,405（距现价 -1.6%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-18 35P ΔOI -35,536 占该期限总 OI 12.9%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## XBI

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
XBI: 今开 160.89 → 收盘 157.57（-2.1%） ｜ 今日高 161.00 ｜ 低 157.09 ｜ 昨收 161.60 → 收盘 157.57（-2.5%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-15，窗口结束前不做对错判定）

Options: P/C成交量 0.34 | OI比 3.90 | ATM IV 46.7% | Skew 1.6pp | Term 0.69 | ExpMove ±4.2%（近端） | Rank 94%
量化视角： IV 历史高位（Rank 94%，期权偏贵）｜期限结构倒挂（Term 0.69，近月 IV 高于远月）｜保护溢价薄（Skew 1.6pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.34×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 3.90×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 12-11（3D）±4.2% ｜ 12-18（10D）±4.5% ｜ 12-31（23D）±9.8%
   ⇒ IV–VIX Spread: +24.9pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 1,873,251 | GEX Change vs 上次快照 -18,509,046 | Flip: Primary Flip: 157.18（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 92%（带内） ｜ IV 有效性: VALID 501 / LOW 178 / INVALID 66
结构观察区: Primary Flip 157.18（全链重定价，覆盖 92%）
Put Wall 150（弱结构｜现价高于该位 5.0%）
最近结构参考: Flip 157（现价高于该位 0.2%）
量化视角： 正 Gamma（187万，无历史分位）｜正 Gamma 减弱（1851万）｜现价位于 Flip 上方 0.25%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 150（Put Wall，弱结构）；上方 161（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 157（全链重定价，覆盖 92%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-11  C +4.3k / P +11.3k ｜ Activity HIGH ｜ 3D（新行权价 C 93）
12-18  C +1.8k / P -37.4k ｜ Activity HIGH ｜ 10D
12-24  C +0.3k / P +0.4k ｜ Activity MEDIUM △ ｜ 16D
12-31  C +0.7k / P +1.0k ｜ Activity HIGH ｜ 23D
※ ΔOI 口径：跨源衔接（LOW，仅作参考，不进 Activity） —— 跨源衔接（CBOE → YFINANCE，隔 1 个交易日）：口径同源但含少量合约噪声，仅作参考

📆 12-11 Forward Structure
存量OI: C 7.2k / P 28.1k，今日变化ΔOI: C +4.3k / P +11.3k（新行权价 C 93），平值价格ATM: C $4.50 / P $2.20 ｜ ATM IV 46.7%，净 delta 敞口 -498k shares
Top ΔOI: P 155 +3,405 ｜ P 142 -2,618 ｜ P 140 +2,247
仓位参考: Max Pain 161 ｜ Call Wall 150（-4.8%，弱）（OI 1.0k） ｜ Put Wall 150（-4.8%，弱）（OI 4.0k）
量化解读： 存量 Put 重｜ATM IV 46.7%｜历史 Rank 94%（近端代理）｜IV/RV 1.34×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 497,841 股

📆 12-18 Forward Structure
存量OI: C 176.3k / P 98.1k，今日变化ΔOI: C +1.8k / P -37.4k，平值价格ATM: C $3.50 / P $3.62 ｜ ATM IV 41.6%，净 delta 敞口 -492k shares
Top ΔOI: P 35 -35,536 ｜ C 175 +4,804 ｜ P 70 -3,839
仓位参考: Max Pain 143 ｜ Put Wall 150（-4.8%，弱）（OI 5.4k）
量化解读： 存量 Call 重｜ATM IV 41.6%｜历史 Rank 94%（近端代理）｜IV/RV 1.19×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 492,186 股

12-24（MEDIUM △）Top ΔOI: 148P +203 ｜ 171C +72
12-24（MEDIUM △）仓位参考: Max Pain 154 ｜ Call Wall 155（-1.6%）（OI 0.3k） ｜ Put Wall 148（-6.1%，弱）（OI 0.2k）

📆 12-31 Forward Structure
存量OI: C 1.3k / P 1.4k，今日变化ΔOI: C +0.7k / P +1.0k，平值价格ATM: C $8.50 / P $6.95 ｜ ATM IV 36.6%，净 delta 敞口 -13k shares
Top ΔOI: C 171 +159 ｜ P 147 +156
仓位参考: Max Pain 158 ｜ Call Wall 162（+2.8%，弱）（OI 0.1k） ｜ Put Wall 154（-2.3%，弱）（OI 0.1k）
量化解读： 存量两侧均衡｜ATM IV 36.6%｜历史 Rank 94%（近端代理）｜IV/RV 1.05×（近似）｜净 delta 敞口 负 12,934 股

📅 事件差分（观察，非因果）: 12-11（3D）ATM IV 46.7% vs 12-18 41.6%（差 +5.1pp）——覆盖 成屋销售、美联储利率决议、Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime DOWN | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-08/XBI_evening.json