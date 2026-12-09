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
🔴 **事件差分**: 12-11（2D）ATM IV 142.4% vs 12-14 59.4%（差 +83.0pp），覆盖 成屋销售、美联储利率决议、Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-11 137C ΔOI +16,065（距现价 -0.7%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SPCX---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SPCX: 今开 132.77 → 收盘 137.98（+3.9%） ｜ 今日高 139.34 ｜ 低 130.78 ｜ 昨收 135.12 → 收盘 137.98（+2.1%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-16，窗口结束前不做对错判定）

Options: P/C成交量 0.69 | OI比 0.60 | ATM IV 94.2% | Skew 2.3pp | Term 0.76 | ExpMove ±0.0%（近端） | Rank 95%
量化视角： IV 历史高位（Rank 95%，期权偏贵）｜期限结构倒挂（Term 0.76，近月 IV 高于远月）｜保护溢价中性（Skew 2.3pp）｜存量 Call 偏重（OI比 0.60）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.69×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.60×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-11（2D）±0.0% ｜ 12-14（5D）±5.5% ｜ 12-16（7D）±6.5% ｜ 12-18（9D）±0.0%
   ⇒ IV–VIX Spread: +73.5pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 103,405,680 | GEX Change vs 上次快照 44,887,005 | Flip: Primary Flip: 131.92（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 97%（带内） ｜ IV 有效性: VALID 751 / LOW 238 / INVALID 1595
结构观察区: Primary Flip 131.92（全链重定价，覆盖 97%）
最近结构参考: Flip 132（现价高于该位 4.6%）
量化视角： 正 Gamma（1.03亿，无历史分位）｜正 Gamma 增强（+4489万）｜现价位于 Flip 上方 4.59%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 132（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 132（全链重定价，覆盖 97%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 145.0C — Vol 6,689 | 最新价 $0.59 | OI 14543→41276 (ΔOI +26733张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增26733张（+183.8% vs前日OI），连续性待观察（方向未知）
12-11 147.0C — Vol 1,602 | 最新价 $0.37 | OI 2192→24429 (ΔOI +22237张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增22237张（+1014.5% vs前日OI），连续性待观察（方向未知）
12-11 137.0C — Vol 3,397 | 最新价 $2.73 | OI 1365→16502 (ΔOI +15137张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增15137张（+1108.9% vs前日OI），连续性待观察（方向未知）
12-11 131.0C — Vol 3,023 | 最新价 $6.05 | OI 782→4156 (ΔOI +3374张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3374张（+431.5% vs前日OI），连续性待观察（方向未知）
12-11 136.0C — Vol 2,772 | 最新价 $3.15 | OI 1579→4042 (ΔOI +2463张) | ΔOI/Volume 88.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2463张（+156.0% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 69,944 张（Put 0 / Call 69,944），跨 1 个期限——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-11  C +108.0k / P +31.0k ｜ Activity HIGH ｜ 2D
12-14  C +4.9k / P +5.6k ｜ Activity HIGH ｜ 5D
12-16  C +2.8k / P +1.1k ｜ Activity HIGH ｜ 7D
12-18  C +43.0k / P +75.0k ｜ Activity HIGH ｜ 9D

📆 12-11 Forward Structure
存量OI: C 211.0k / P 138.3k，今日变化ΔOI: C +108.0k / P +31.0k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 142.4%，净 delta 敞口 3.4M shares
Top ΔOI: C 145 +30,589 ｜ C 147 +22,330 ｜ C 137 +16,065
仓位参考: Max Pain 132 ｜ Call Wall 145（+5.1%）（OI 45.1k） ｜ Put Wall 130（-5.8%，弱）（OI 9.9k）
量化解读： 存量 Call 重｜ATM IV 142.4%｜历史 Rank 95%（近端代理）｜IV/RV 3.00×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 3,438,345 股

📆 12-14 Forward Structure
存量OI: C 11.2k / P 9.7k，今日变化ΔOI: C +4.9k / P +5.6k，平值价格ATM: C $3.77 / P $3.85 ｜ ATM IV 59.4%，净 delta 敞口 105k shares
Top ΔOI: P 130 +1,847 ｜ C 135 +767 ｜ C 140 +678
仓位参考: Max Pain 132 ｜ Call Wall 150（+8.7%）（OI 1.7k） ｜ Put Wall 130（-5.8%）（OI 2.1k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 59.4%｜历史 Rank 95%（近端代理）｜IV/RV 1.25×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 104,623 股

📆 12-16 Forward Structure
存量OI: C 6.3k / P 3.7k，今日变化ΔOI: C +2.8k / P +1.1k，平值价格ATM: C $4.50 / P $4.52 ｜ ATM IV 58.6%，净 delta 敞口 72k shares
Top ΔOI: C 141 +337 ｜ C 140 +214 ｜ C 150 +213
仓位参考: Max Pain 132 ｜ Call Wall 150（+8.7%，弱）（OI 0.7k） ｜ Put Wall 130（-5.8%，弱）（OI 0.3k）
量化解读： 存量 Call 重｜ATM IV 58.6%｜历史 Rank 95%（近端代理）｜IV/RV 1.23×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 72,328 股

📆 12-18 Forward Structure
存量OI: C 538.1k / P 518.3k，今日变化ΔOI: C +43.0k / P +75.0k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 108.6%，净 delta 敞口 437k shares
Top ΔOI: C 146 +37,545 ｜ P 134 +37,047 ｜ P 118 +35,387
仓位参考: Max Pain 140 ｜ Call Wall 146（+5.8%，弱）（OI 37.5k） ｜ Put Wall 134（-2.9%，弱）（OI 37.3k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 108.6%｜历史 Rank 95%（近端代理）｜IV/RV 2.29×（近似）｜净 delta 敞口 正 437,421 股

📅 事件差分（观察，非因果）: 12-11（2D）ATM IV 142.4% vs 12-14 59.4%（差 +83.0pp）——覆盖 成屋销售、美联储利率决议、Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-09/SPCX_evening.json