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
🔴 **事件差分**: 12-11（2D）ATM IV 165.9% vs 12-18 134.9%（差 +31.0pp），覆盖 成屋销售、美联储利率决议、Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🔴 **Gamma Regime 切换**: NEGATIVE → POSITIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）
🟡 **近现价集中开仓**: 12-11 96C ΔOI +3,083（距现价 -4.1%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## NBIS---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
NBIS: 今开 92.42 → 收盘 100.11（+8.3%） ｜ 今日高 100.17 ｜ 低 92.34 ｜ 昨收 92.54 → 收盘 100.11（+8.2%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-16，窗口结束前不做对错判定）

Options: P/C成交量 0.50 | OI比 0.73 | ATM IV 165.9% | Skew 8.4pp | Term 0.70 | ExpMove ±9.8%（近端） | Rank 94%
量化视角： IV 历史高位（Rank 94%，期权偏贵）｜期限结构倒挂（Term 0.70，近月 IV 高于远月）｜保护溢价显著（Skew 8.4pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.73）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.50×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.73×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-11（2D）±9.8% ｜ 12-18（9D）±16.9% ｜ 12-24（15D）±21.7% ｜ 12-31（22D）±23.0%
   ⇒ IV–VIX Spread: +145.2pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 1,618,812 | GEX Change vs 上次快照 6,486,522 | Flip: Primary Flip: 98.30（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 545 / LOW 121 / INVALID 168
结构观察区: Primary Flip 98.30（全链重定价，覆盖 100%）
最近结构参考: Flip 98（现价高于该位 1.8%）
量化视角： 正 Gamma（162万，无历史分位）｜由负转正（+649万）｜现价位于 Flip 上方 1.85%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 96（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 98（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 96.0C — Vol 5,146 | 最新价 $3.80 | OI 38→4527 (ΔOI +4489张) | ΔOI/Volume 87.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4489张（+11813.2% vs前日OI），连续性待观察（方向未知）
12-11 99.0C — Vol 1,462 | 最新价 $2.75 | OI 154→1074 (ΔOI +920张) | ΔOI/Volume 62.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增920张（+597.4% vs前日OI），连续性待观察（方向未知）
12-11 72.0P — Vol 236 | 最新价 $0.22 | OI 444→1318 (ΔOI +874张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增874张（+196.8% vs前日OI），连续性待观察（方向未知）
12-18 115.0C — Vol 686 | 最新价 $1.80 | OI 2966→3660 (ΔOI +694张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增694张（+23.4% vs前日OI），连续性待观察（方向未知）
12-18 65.0P — Vol 124 | 最新价 $0.66 | OI 1693→2373 (ΔOI +680张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增680张（+40.2% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 7,657 张（Put 1,554 / Call 6,103），跨 2 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-11  C +15.3k / P +6.1k ｜ Activity HIGH ｜ 2D
12-18  C +4.4k / P +1.1k ｜ Activity HIGH ｜ 9D
12-24  C +0.5k / P +0.3k ｜ Activity MEDIUM △ ｜ 15D
12-31  C +0.5k / P +0.6k ｜ Activity HIGH ｜ 22D

📆 12-11 Forward Structure
存量OI: C 49.7k / P 36.4k，今日变化ΔOI: C +15.3k / P +6.1k，平值价格ATM: C $5.00 / P $4.80 ｜ ATM IV 165.9%，净 delta 敞口 761k shares
Top ΔOI: C 96 +3,083 ｜ C 115 +1,408 ｜ C 100 +1,108
仓位参考: Max Pain 96 ｜ Call Wall 96（-4.1%，弱）（OI 3.1k） ｜ Put Wall 100（-0.1%，弱）（OI 1.8k）
量化解读： 存量 Call 重｜ATM IV 165.9%｜历史 Rank 94%（近端代理）｜IV/RV 1.23×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 760,681 股

📆 12-18 Forward Structure
存量OI: C 172.3k / P 122.1k，今日变化ΔOI: C +4.4k / P +1.1k，平值价格ATM: C $8.62 / P $8.27 ｜ ATM IV 134.9%，净 delta 敞口 678k shares
Top ΔOI: P 88 +4,754 ｜ P 175 -2,834 ｜ P 170 -1,644
仓位参考: Max Pain 120 ｜ Call Wall 100（-0.1%，弱）（OI 5.4k） ｜ Put Wall 100（-0.1%，弱）（OI 3.8k）
量化解读： 存量 Call 重｜ATM IV 134.9%｜历史 Rank 94%（近端代理）｜IV/RV 1.00×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 677,557 股

12-24（MEDIUM △）Top ΔOI: 110C +57
12-24（MEDIUM △）仓位参考: Max Pain 110 ｜ Call Wall 110（+9.9%，弱）（OI 0.7k） ｜ Put Wall 100（-0.1%，弱）（OI 0.5k）

📆 12-31 Forward Structure
存量OI: C 12.8k / P 7.1k，今日变化ΔOI: C +0.5k / P +0.6k，平值价格ATM: C $11.00 / P $12.00 ｜ ATM IV 117.3%，净 delta 敞口 13k shares
Top ΔOI: C 110 +155
仓位参考: Max Pain 105 ｜ Call Wall 110（+9.9%，弱）（OI 1.2k） ｜ Put Wall 100（-0.1%，弱）（OI 0.3k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 117.3%｜历史 Rank 94%（近端代理）｜IV/RV 0.87×（近似）｜净 delta 敞口 正 13,351 股

📅 事件差分（观察，非因果）: 12-11（2D）ATM IV 165.9% vs 12-18 134.9%（差 +31.0pp）——覆盖 成屋销售、美联储利率决议、Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-09/NBIS_evening.json