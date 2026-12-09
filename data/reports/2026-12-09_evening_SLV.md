# 期权晚报 2026-12-09（快照 16:40 ET）

📊 市场环境

SPY $724.75 ｜ QQQ $653.69
VIX 20.73 ↓5.0%（5D +12.8%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 28.8（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-09 21:40） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-09 10:00　【高】成屋销售　预测 3.65 ｜ 实际 3.49 ｜ 前值 3.72　✅ 今日已公布
- 周三 12-09 14:00　【高】美联储利率决议　预测 4.25 ｜ 实际 4.25 ｜ 前值 4　✅ 今日已公布
- 周四 12-10 08:30　【高】Core Inflation Rate MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周四 12-10 08:30　【高】Core Inflation Rate YoY　预测 2.9 ｜ 实际 待公布 ｜ 前值 2.6
- 周四 12-10 08:30　【高】Inflation Rate MoM　预测 -0.1 ｜ 实际 待公布 ｜ 前值 0.4
- 周四 12-10 08:30　【高】Inflation Rate YoY　预测 3.7 ｜ 实际 待公布 ｜ 前值 3.7

🔍 重点速览
🔴 **事件差分**: 12-11（2D）ATM IV 80.3% vs 12-14 60.2%（差 +20.1pp），覆盖 成屋销售、美联储利率决议、Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-11 44C ΔOI +2,346（距现价 +4.7%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SLV---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SLV: 今开 41.36 → 收盘 42.51（+2.8%） ｜ 今日高 42.55 ｜ 低 40.29 ｜ 昨收 40.72 → 收盘 42.51（+4.4%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-16，窗口结束前不做对错判定）

Options: P/C成交量 0.52 | OI比 0.50 | ATM IV 89.5% | Skew 4.7pp | Term 0.57 | ExpMove ±4.8%（近端） | Rank 98%
量化视角： IV 历史高位（Rank 98%，期权偏贵）｜期限结构倒挂（Term 0.57，近月 IV 高于远月）｜保护溢价中性（Skew 4.7pp）｜存量 Call 偏重（OI比 0.50）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.52×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.50×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-11（2D）±4.8% ｜ 12-14（5D）±5.8% ｜ 12-16（7D）±7.2% ｜ 12-18（9D）±7.6%
   ⇒ IV–VIX Spread: +68.8pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 93,193,165 | GEX Change vs 上次快照 32,531,561 | Flip: Primary Flip: 38.32（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 97%（带内） ｜ IV 有效性: VALID 1012 / LOW 242 / INVALID 798
结构观察区: Primary Flip 38.32（全链重定价，覆盖 97%）
最近结构参考: Flip 38（现价高于该位 10.9%）
量化视角： 正 Gamma（9319万，无历史分位）｜正 Gamma 增强（+3253万）｜现价位于 Flip 上方 10.93%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 40（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 38（全链重定价，覆盖 97%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 44.5C — Vol 460 | 最新价 $0.11 | OI 626→2779 (ΔOI +2153张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2153张（+343.9% vs前日OI），连续性待观察（方向未知）
12-11 45.0C — Vol 241 | 最新价 $0.08 | OI 7055→8610 (ΔOI +1555张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1555张（+22.0% vs前日OI），连续性待观察（方向未知）
量化视角： 2 个事件合计 ΔOI ≈ 3,708 张（Put 0 / Call 3,708），跨 1 个期限——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-11  C +10.1k / P +4.8k ｜ Activity HIGH ｜ 2D
12-14  C +2.7k / P +3.3k ｜ Activity HIGH ｜ 5D
12-16  C +1.4k / P +2.9k ｜ Activity HIGH ｜ 7D
12-18  C -3.3k / P +2.6k ｜ Activity HIGH ｜ 9D

📆 12-11 Forward Structure
存量OI: C 105.5k / P 51.2k，今日变化ΔOI: C +10.1k / P +4.8k，平值价格ATM: C $1.06 / P $1.00 ｜ ATM IV 80.3%，净 delta 敞口 288k shares
Top ΔOI: C 44 +2,346 ｜ C 45 +1,495 ｜ C 44 +1,392
仓位参考: Max Pain 40 ｜ Call Wall 45（+5.9%，弱）（OI 8.6k） ｜ Put Wall 40（-5.9%）（OI 11.6k）
量化解读： 存量 Call 重｜ATM IV 80.3%｜历史 Rank 98%（近端代理）｜IV/RV 1.58×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 287,997 股

📆 12-14 Forward Structure
存量OI: C 8.0k / P 7.7k，今日变化ΔOI: C +2.7k / P +3.3k，平值价格ATM: C $1.21 / P $1.24 ｜ ATM IV 60.2%，净 delta 敞口 75k shares
Top ΔOI: C 45 +857 ｜ C 42 +688
仓位参考: Max Pain 41 ｜ Call Wall 42（-1.2%，弱）（OI 1.5k） ｜ Put Wall 39（-8.3%，弱）（OI 0.7k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 60.2%｜历史 Rank 98%（近端代理）｜IV/RV 1.18×（近似）｜净 delta 敞口 正 74,751 股

📆 12-16 Forward Structure
存量OI: C 3.9k / P 3.8k，今日变化ΔOI: C +1.4k / P +2.9k，平值价格ATM: C $1.42 / P $1.62 ｜ ATM IV 61.4%，净 delta 敞口 33k shares
Top ΔOI: P 39 +632 ｜ C 42 +466
仓位参考: Max Pain 40 ｜ Call Wall 40（-5.9%，弱）（OI 0.7k） ｜ Put Wall 39.5（-7.1%，弱）（OI 0.7k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 61.4%｜历史 Rank 98%（近端代理）｜IV/RV 1.20×（近似）｜净 delta 敞口 正 32,970 股

📆 12-18 Forward Structure
存量OI: C 569.5k / P 239.6k，今日变化ΔOI: C -3.3k / P +2.6k，平值价格ATM: C $1.61 / P $1.61 ｜ ATM IV 61.5%，净 delta 敞口 219k shares
Top ΔOI: C 52 -12,053 ｜ C 45 +1,852 ｜ C 47 +1,688
仓位参考: Max Pain 45 ｜ Call Wall 45（+5.9%，弱）（OI 24.0k） ｜ Put Wall 45（+5.9%，弱）（OI 18.1k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 61.5%｜历史 Rank 98%（近端代理）｜IV/RV 1.21×（近似）｜净 delta 敞口 正 219,132 股

📅 事件差分（观察，非因果）: 12-11（2D）ATM IV 80.3% vs 12-14 60.2%（差 +20.1pp）——覆盖 成屋销售、美联储利率决议、Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-09/SLV_evening.json