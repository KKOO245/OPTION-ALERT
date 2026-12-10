# 期权晚报 2026-12-10（快照 16:40 ET）

📊 市场环境

SPY $703.50 ｜ QQQ $632.60
VIX 26.23 ↑26.5%（5D +42.1%） ｜ Vol Regime: STRESS
CNN 恐惧贪婪 24.1（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-10 21:40） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周四 12-10 08:30　【高】Core Inflation Rate MoM　预测 0.2 ｜ 实际 0.2 ｜ 前值 0.3　✅ 今日已公布
- 周四 12-10 08:30　【高】Core Inflation Rate YoY　预测 2.9 ｜ 实际 2.9 ｜ 前值 2.6　✅ 今日已公布
- 周四 12-10 08:30　【高】Inflation Rate MoM　预测 -0.1 ｜ 实际 -0.1 ｜ 前值 0.4　✅ 今日已公布
- 周四 12-10 08:30　【高】Inflation Rate YoY　预测 3.7 ｜ 实际 3.7 ｜ 前值 3.7　✅ 今日已公布

🔍 重点速览
🔴 **Vol Regime 升档**: ELEVATED → STRESS（vol_regime_v1）
   ⇒ 波动环境升档仅作环境标签，不判方向、不参与 Gate
🟡 **事件差分**: 12-11 ATM IV 96.0% vs 12-18 83.6%（差 +12.3pp）
   ⇒ 覆盖事件的期限隐含波动相对相邻期限偏高（观察，非因果）
🟡 **近现价集中开仓**: 12-11 105P ΔOI +2,132（距现价 +4.4%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## COIN---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
COIN: 今开 104.42 → 收盘 100.59（-3.7%） ｜ 今日高 106.96 ｜ 低 98.90 ｜ 昨收 107.39 → 收盘 100.59（-6.3%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-17，窗口结束前不做对错判定）

Options: P/C成交量 0.82 | OI比 0.79 | ATM IV 96.0% | Skew 7.0pp | Term 0.82 | ExpMove ±4.0%（近端） | Rank 84%
量化视角： IV 历史高位（Rank 84%，期权偏贵）｜期限结构倒挂（Term 0.82，近月 IV 高于远月）｜保护溢价显著（Skew 7.0pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.79）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.82×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.79×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-11（1D）±4.0% ｜ 12-18（8D）±10.2% ｜ 12-24（14D）±12.7% ｜ 12-31（21D）±14.1%
   ⇒ IV–VIX Spread: +69.7pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 14,770,692 | GEX Change vs 上次快照 2,482,371 | Flip: Primary Flip: 93.92（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 97%（带内） ｜ IV 有效性: VALID 418 / LOW 268 / INVALID 400
结构观察区: Primary Flip 93.92（全链重定价，覆盖 97%）
最近结构参考: Flip 94（现价高于该位 7.1%）
量化视角： 正 Gamma（1477万，无历史分位）｜正 Gamma 增强（+248万）｜现价位于 Flip 上方 7.10%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 97（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 94（全链重定价，覆盖 97%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 91.0P — Vol 760 | 最新价 $0.27 | OI 1047→1726 (ΔOI +679张) | ΔOI/Volume 89.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增679张（+64.8% vs前日OI），连续性待观察（方向未知）
12-11 100.0C — Vol 2,067 | 最新价 $8.00 | OI 7608→8173 (ΔOI +565张) | ΔOI/Volume 27.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增565张（+7.4% vs前日OI），连续性待观察（方向未知）
12-11 85.0P — Vol 5,502 | 最新价 $0.05 | OI 7686→8172 (ΔOI +486张) | ΔOI/Volume 8.8% | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增486张（+6.3% vs前日OI），值得跟踪（方向未知）
12-11 104.0C — Vol 851 | 最新价 $5.30 | OI 3649→4098 (ΔOI +449张) | ΔOI/Volume 52.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增449张（+12.3% vs前日OI），连续性待观察（方向未知）
12-18 91.0P — Vol 31 | 最新价 $1.10 | OI 46→488 (ΔOI +442张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增442张（+960.9% vs前日OI），值得跟踪（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 2,621 张（Put 1,607 / Call 1,014），跨 2 个期限｜有实质成本保护 1 档（权利金 >$1，买/卖方向不可观测）｜远端彩票/名义（1 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-11  C +2.0k / P +2.4k ｜ Activity MEDIUM △ ｜ 1D
12-18  C +0.7k / P +2.3k ｜ Activity MEDIUM △ ｜ 8D
12-24  C +0.7k / P +2.4k ｜ Activity HIGH ｜ 14D
12-31  C -35 / P +0.5k ｜ Activity LOW ｜ 21D

📆 12-11 Forward Structure
存量OI: C 73.6k / P 58.3k，今日变化ΔOI: C +2.0k / P +2.4k，平值价格ATM: C $1.92 / P $2.09 ｜ ATM IV 96.0%，净 delta 敞口 -593k shares
Top ΔOI: P 105 +2,132 ｜ P 103 +1,872
仓位参考: Max Pain 97 ｜ Call Wall 100（-0.6%，弱）（OI 7.7k） ｜ Put Wall 105（+4.4%，弱）（OI 2.5k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 96.0%｜历史 Rank 84%（近端代理）｜IV/RV 1.20×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 592,644 股

12-18（MEDIUM △）仓位参考: Max Pain 117 ｜ Call Wall 100（-0.6%，弱）（OI 3.2k） ｜ Put Wall 110（+9.4%，弱）（OI 7.8k）

📆 12-24 Forward Structure
存量OI: C 9.7k / P 9.2k，今日变化ΔOI: C +0.7k / P +2.4k，平值价格ATM: C $5.97 / P $6.75 ｜ ATM IV 80.0%，净 delta 敞口 -22k shares
仓位参考: Max Pain 105 ｜ Call Wall 110（+9.4%，弱）（OI 1.1k） ｜ Put Wall 95（-5.6%，弱）（OI 0.9k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 80.0%｜历史 Rank 84%（近端代理）｜IV/RV 1.00×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 22,351 股

12-31（Activity LOW）仓位参考: Max Pain 110 ｜ Call Wall 110（+9.4%，弱）（OI 0.6k）

📅 事件差分（观察，非因果）: 12-11（1D）ATM IV 96.0% vs 12-18 83.6%（差 +12.3pp）——覆盖 Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime DOWN | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol STRESS（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-10/COIN_evening.json