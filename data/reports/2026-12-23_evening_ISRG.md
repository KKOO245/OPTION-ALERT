# 期权晚报 2026-12-23（快照 21:00 ET）

📊 市场环境

SPY $734.44 ｜ QQQ $677.26
VIX 15.68 ↓9.6%（5D -34.0%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 48.7（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-11-23 15:15） —— 已自动降级 ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-23 08:30　【高】Personal Spending MoM　预测 0.3 ｜ 实际 0.4 ｜ 前值 0.2　✅ 今日已公布
- 周三 12-23 08:30　【高】PCE 物价 Price Index MoM　预测 0.2 ｜ 实际 0.2 ｜ 前值 0.3　✅ 今日已公布
- 周三 12-23 08:30　【高】Personal Income MoM　预测 0.3 ｜ 实际 0.3 ｜ 前值 0.8　✅ 今日已公布
- 周三 12-23 08:30　【高】GDP 增速 Rate QoQ Final　预测 4.3 ｜ 实际 4.3 ｜ 前值 2.2　✅ 今日已公布
- 周三 12-23 08:30　【高】耐用品订单 Orders MoM　预测 -0.6 ｜ 实际 -1.6 ｜ 前值 0.2　✅ 今日已公布

🔍 重点速览
🔴 **事件差分**: 12-24（1D）ATM IV 59.2% vs 12-31 40.2%（差 +19.0pp），覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 01-08 430P ΔOI +5（距现价 -1.4%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## ISRG---YAHOO

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
ISRG: 今开 434.12 → 收盘 436.00（+0.4%） ｜ 今日高 436.84 ｜ 低 431.00 ｜ 昨收 431.72 → 收盘 436.00（+1.0%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-30，窗口结束前不做对错判定）

Options: P/C成交量 0.40 | OI比 0.63 | ATM IV 59.2% | Skew 30.9pp | Term 0.74 | ExpMove ±1.1%（近端） | Rank 91%
量化视角： IV 历史高位（Rank 91%，期权偏贵）｜期限结构倒挂（Term 0.74，近月 IV 高于远月）｜保护溢价显著（Skew 30.9pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.63）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.40×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.63×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-24（1D）±1.1% ｜ 12-31（8D）±3.1% ｜ 01-08（16D）±5.5% ｜ 01-15（23D）±8.2%
   ⇒ IV–VIX Spread: +43.5pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 1,476,371 | GEX Change vs 上次快照 372,872 | Flip: Primary Flip: 420.34（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 95%（带内） ｜ IV 有效性: VALID 223 / LOW 209 / INVALID 48
结构观察区: Primary Flip 420.34（全链重定价，覆盖 95%）
最近结构参考: Flip 420（现价高于该位 3.7%）
量化视角： 正 Gamma（148万，无历史分位）｜正 Gamma 增强（+37万）｜现价位于 Flip 上方 3.72%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 415（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 420（全链重定价，覆盖 95%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 510.0C — Vol 5 | 最新价 $0.70 | OI 112→312 (ΔOI +200张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增200张（+178.6% vs前日OI），值得跟踪（方向未知）
01-22 415.0P — Vol 26 | 最新价 $8.94 | OI 1→148 (ΔOI +147张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增147张（+14700.0% vs前日OI），值得跟踪（方向未知）
12-31 450.0C — Vol 10 | 最新价 $2.25 | OI 89→194 (ΔOI +105张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增105张（+118.0% vs前日OI），值得跟踪（方向未知）
01-15 460.0C — Vol 29 | 最新价 $6.67 | OI 292→370 (ΔOI +78张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增78张（+26.7% vs前日OI），值得跟踪（方向未知）
01-22 460.0C — Vol 17 | 最新价 $8.60 | OI 45→97 (ΔOI +52张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增52张（+115.6% vs前日OI），值得跟踪（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 582 张（Put 147 / Call 435），跨 3 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $0M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +0 / P +5 ｜ Activity LOW ｜ 1D
12-31  C +0.1k / P +1 ｜ Activity HIGH ｜ 8D
01-08  C +3 / P +12 ｜ Activity MEDIUM △ ｜ 16D
01-15  C +0.3k / P -13 ｜ Activity MEDIUM △ ｜ 23D

📆 12-24 Forward Structure
存量OI: C 1.3k / P 0.8k，今日变化ΔOI: C +0 / P +5，平值价格ATM: C $3.31 / P $1.63 ｜ ATM IV 59.2%，净 delta 敞口 -79 shares
Top ΔOI: P 425 +5 ｜ C 392 +1 ｜ C 400 -1
仓位参考: Max Pain 415 ｜ Call Wall 450（+3.2%，弱）（OI 0.1k） ｜ Put Wall 400（-8.3%，弱）（OI 53）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 59.2%｜历史 Rank 91%（近端代理）｜IV/RV 2.12×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 79 股

📆 12-31 Forward Structure
存量OI: C 0.9k / P 1.0k，今日变化ΔOI: C +0.1k / P +1，平值价格ATM: C $7.65 / P $5.98 ｜ ATM IV 40.2%，净 delta 敞口 3k shares
Top ΔOI: C 450 +105 ｜ C 465 +4 ｜ C 420 +3
仓位参考: Max Pain 420 ｜ Call Wall 450（+3.2%）（OI 0.2k） ｜ Put Wall 400（-8.3%）（OI 0.3k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 40.2%｜历史 Rank 91%（近端代理）｜IV/RV 1.44×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 2,584 股

01-08（MEDIUM △）Top ΔOI: 430P +5 ｜ 435C +3
01-08（MEDIUM △）仓位参考: Max Pain 410 ｜ Call Wall 445（+2.1%，弱）（OI 87） ｜ Put Wall 400（-8.3%，弱）（OI 16）

01-15（MEDIUM △）Top ΔOI: 460C +78 ｜ 465C +20
01-15（MEDIUM △）仓位参考: Max Pain 430 ｜ Call Wall 450（+3.2%，弱）（OI 0.6k） ｜ Put Wall 400（-8.3%，弱）（OI 0.8k）

📅 事件差分（观察，非因果）: 12-24（1D）ATM IV 59.2% vs 12-31 40.2%（差 +19.0pp）——覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime RANGE | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-23/ISRG_evening.json