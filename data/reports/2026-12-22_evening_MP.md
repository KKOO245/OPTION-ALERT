# 期权晚报 2026-12-22（快照 21:01 ET）

📊 市场环境

SPY $728.70 ｜ QQQ $nan
VIX 17.35 ↑2.1%（5D -31.7%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 44.1（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-11-23 17:05） —— 已自动降级 ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-23 08:30　【高】Personal Spending MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】PCE 物价 Price Index MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】Personal Income MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.7
- 周三 12-23 08:30　【高】GDP 增速 Rate QoQ Final　预测 4.3 ｜ 实际 待公布 ｜ 前值 2.2
- 周三 12-23 08:30　【高】耐用品订单 Orders MoM　预测 -0.6 ｜ 实际 待公布 ｜ 前值 0.2

🔍 重点速览
🔴 **事件差分**: 12-24（2D）ATM IV 96.5% vs 12-31 75.1%（差 +21.4pp），覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 01-08 40C ΔOI +131（距现价 -2.0%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## MP---YAHOO

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
MP: 今开 38.34 → 收盘 40.83（+6.5%） ｜ 今日高 42.44 ｜ 低 37.56 ｜ 昨收 35.83 → 收盘 40.83（+14.0%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-29，窗口结束前不做对错判定）

Options: P/C成交量 0.29 | OI比 0.86 | ATM IV 96.5% | Skew 1.0pp | Term 0.74 | ExpMove ±6.1%（近端） | Rank 91%
量化视角： IV 历史高位（Rank 91%，期权偏贵）｜期限结构倒挂（Term 0.74，近月 IV 高于远月）｜保护溢价薄（Skew 1.0pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.29×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.86×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-24（2D）±6.1% ｜ 12-31（9D）±9.1% ｜ 01-08（17D）±13.5% ｜ 01-15（24D）±15.0%
   ⇒ IV–VIX Spread: +79.1pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 3,211,265 | GEX Change vs 上次快照 551,853 | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 277 / LOW 61 / INVALID 38
结构观察区: NO_CROSS
Put Wall 40（弱结构｜现价高于该位 2.1%）
最近结构参考: Put Wall 40（现价高于该位 2.1%）
量化视角： 正 Gamma（321万，无历史分位）｜正 Gamma 增强（+55万）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 40（Put Wall，弱结构） / 34（MaxPain，仅结算参考）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 31.0P — Vol 2 | 最新价 $0.05 | OI 52→476 (ΔOI +424张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增424张（+815.4% vs前日OI），值得跟踪（方向未知）
12-24 33.0P — Vol 2 | 最新价 $0.02 | OI 73→297 (ΔOI +224张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增224张（+306.9% vs前日OI），值得跟踪（方向未知）
01-15 40.0C — Vol 2,976 | 最新价 $3.46 | OI 9365→9544 (ΔOI +179张) | ΔOI/Volume 6.0% | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增179张（+1.9% vs前日OI），值得跟踪（方向未知）
01-08 40.0C — Vol 476 | 最新价 $3.08 | OI 151→282 (ΔOI +131张) | ΔOI/Volume 27.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增131张（+86.8% vs前日OI），连续性待观察（方向未知）
12-24 32.0P — Vol 29 | 最新价 $0.01 | OI 113→229 (ΔOI +116张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增116张（+102.7% vs前日OI），值得跟踪（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 1,074 张（Put 764 / Call 310），跨 4 个期限｜远端彩票/名义（3 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C -0.1k / P +0.4k ｜ Activity MEDIUM △ ｜ 2D
12-31  C +44 / P +0.4k ｜ Activity HIGH ｜ 9D
01-08  C +0.1k / P +2 ｜ Activity MEDIUM △ ｜ 17D
01-15  C -0.2k / P -0.2k ｜ Activity MEDIUM △ ｜ 24D

📆 12-24 Forward Structure
存量OI: C 4.6k / P 3.9k，今日变化ΔOI: C -0.1k / P +0.4k，平值价格ATM: C $1.19 / P $1.30 ｜ ATM IV 96.5%，净 delta 敞口 -18k shares
Top ΔOI: C 35 -335
仓位参考: Max Pain 34 ｜ Call Wall 43（+5.3%，弱）（OI 0.4k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 96.5%｜历史 Rank 91%（近端代理）｜IV/RV 1.61×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 18,026 股

📆 12-31 Forward Structure
存量OI: C 3.3k / P 1.8k，今日变化ΔOI: C +44 / P +0.4k，平值价格ATM: C $1.63 / P $2.07 ｜ ATM IV 75.1%，净 delta 敞口 -934 shares
Top ΔOI: C 34 -99
仓位参考: Max Pain 35 ｜ Call Wall 40（-2.0%，弱）（OI 0.4k） ｜ Put Wall 42（+2.9%，弱）（OI 0.1k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 75.1%｜历史 Rank 91%（近端代理）｜IV/RV 1.25×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 934 股

01-08（MEDIUM △）Top ΔOI: 40C +131 ｜ 41C +17
01-08（MEDIUM △）仓位参考: Max Pain 39 ｜ Call Wall 40（-2.0%，弱）（OI 0.3k） ｜ Put Wall 42（+2.9%，弱）（OI 0.2k）

01-15（MEDIUM △）Top ΔOI: 40P -205 ｜ 40C +179
01-15（MEDIUM △）仓位参考: Max Pain 40 ｜ Call Wall 40（-2.0%，弱）（OI 9.5k） ｜ Put Wall 40（-2.0%，弱）（OI 9.5k）

📅 事件差分（观察，非因果）: 12-24（2D）ATM IV 96.5% vs 12-31 75.1%（差 +21.4pp）——覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location ? | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-22/MP_evening.json