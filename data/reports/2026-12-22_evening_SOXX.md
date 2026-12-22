# 期权晚报 2026-12-22（快照 16:40 ET）

📊 市场环境

SPY $728.70 ｜ QQQ $669.19
VIX 17.35 ↑2.1%（5D -31.7%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 44.1（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-22 21:40） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-23 08:30　【高】Personal Spending MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】PCE 物价 Price Index MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】Personal Income MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.7
- 周三 12-23 08:30　【高】GDP 增速 Rate QoQ Final　预测 4.3 ｜ 实际 待公布 ｜ 前值 2.2
- 周三 12-23 08:30　【高】耐用品订单 Orders MoM　预测 -0.6 ｜ 实际 待公布 ｜ 前值 0.2

🔍 重点速览
🟡 **近现价集中开仓**: 12-24 140P ΔOI +606（距现价 -0.4%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SOXX---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SOXX: 今开 140.49 → 收盘 140.61（+0.1%） ｜ 今日高 142.39 ｜ 低 138.11 ｜ 昨收 147.52 → 收盘 140.61（-4.7%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-29，窗口结束前不做对错判定）

Options: P/C成交量 0.45 | OI比 0.98 | ATM IV 52.9% | Skew 7.6pp | Term 0.92 | ExpMove ±3.1%（近端） | Rank 82%
量化视角： IV 历史高位（Rank 82%，期权偏贵）｜期限结构正常（Term 0.92）｜保护溢价显著（Skew 7.6pp，Put 明显贵于 Call）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.45×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.98×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-24（2D）±3.1% ｜ 12-31（9D）±4.4% ｜ 01-08（17D）±6.3% ｜ 01-15（24D）±7.9%
   ⇒ IV–VIX Spread: +35.5pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 50,083,601 | GEX Change vs 上次快照 -876,651 | Flip: Primary Flip: 132.09（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 96%（带内） ｜ IV 有效性: VALID 499 / LOW 284 / INVALID 339
结构观察区: Primary Flip 132.09（全链重定价，覆盖 96%）
最近结构参考: Flip 132（现价高于该位 6.4%）
量化视角： 正 Gamma（5008万，无历史分位）｜正 Gamma 减弱（88万）｜现价位于 Flip 上方 6.45%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 131（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 132（全链重定价，覆盖 96%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 150.0C — Vol 3,278 | 最新价 $5.70 | OI 26564→68507 (ΔOI +41943张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增41943张（+157.9% vs前日OI），连续性待观察（方向未知）
01-15 140.0P — Vol 13,125 | 最新价 $3.74 | OI 11423→19995 (ΔOI +8572张) | ΔOI/Volume 65.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8572张（+75.0% vs前日OI），连续性待观察（方向未知）
01-15 166.67C — Vol 67 | 最新价 $0.80 | OI 25170→32041 (ΔOI +6871张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6871张（+27.3% vs前日OI），连续性待观察（方向未知）
01-15 100.0P — Vol 446 | 最新价 $0.15 | OI 5816→7720 (ΔOI +1904张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1904张（+32.7% vs前日OI），连续性待观察（方向未知）
12-24 140.0P — Vol 1,385 | 最新价 $0.60 | OI 1105→2425 (ΔOI +1320张) | ΔOI/Volume 95.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1320张（+119.5% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 60,610 张（Put 11,796 / Call 48,814），跨 2 个期限｜近端保护（2 档，距现价 ≤5%，权利金合计约 $3M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +1.2k / P +2.9k ｜ Activity HIGH ｜ 2D
12-31  C +0.8k / P +2.4k ｜ Activity HIGH ｜ 9D
01-08  C +71 / P +0.2k ｜ Activity MEDIUM △ ｜ 17D
01-15  C -0.6k / P +12.2k ｜ Activity HIGH ｜ 24D

📆 12-24 Forward Structure
存量OI: C 39.7k / P 39.1k，今日变化ΔOI: C +1.2k / P +2.9k，平值价格ATM: C $1.91 / P $2.41 ｜ ATM IV 52.8%，净 delta 敞口 -92k shares
Top ΔOI: P 130 +1,051 ｜ C 150 +746 ｜ P 140 +606
仓位参考: Max Pain 131 ｜ Call Wall 139（-1.1%）（OI 15.0k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 52.8%｜历史 Rank 82%（近端代理）｜IV/RV 0.72×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 91,886 股

📆 12-31 Forward Structure
存量OI: C 21.1k / P 20.1k，今日变化ΔOI: C +0.8k / P +2.4k，平值价格ATM: C $3.86 / P $2.32 ｜ ATM IV 48.1%，净 delta 敞口 -40k shares
Top ΔOI: P 125 +1,027 ｜ P 140 +853
仓位参考: Max Pain 140 ｜ Call Wall 140（-0.4%，弱）（OI 3.2k） ｜ Put Wall 135（-4.0%，弱）（OI 4.2k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 48.1%｜历史 Rank 82%（近端代理）｜IV/RV 0.66×（近似）｜净 delta 敞口 负 39,563 股

01-08（MEDIUM △）Top ΔOI: 150C +129 ｜ 139P +98
01-08（MEDIUM △）仓位参考: Max Pain 140 ｜ Call Wall 145（+3.1%，弱）（OI 0.3k）

📆 01-15 Forward Structure
存量OI: C 527.4k / P 324.2k，今日变化ΔOI: C -0.6k / P +12.2k，平值价格ATM: C $6.64 / P $4.50 ｜ ATM IV 48.8%，净 delta 敞口 -611k shares
Top ΔOI: P 140 +12,155 ｜ P 135 +1,899 ｜ C 150 -1,307
仓位参考: Max Pain 142 ｜ Call Wall 141.67（+0.8%，弱）（OI 72.2k） ｜ Put Wall 140（-0.4%，弱）（OI 32.1k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 48.8%｜历史 Rank 82%（近端代理）｜IV/RV 0.67×（近似）｜净 delta 敞口 负 610,634 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-22/SOXX_evening.json