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
🔴 **事件差分**: 12-11（1D）ATM IV 79.0% vs 12-14 57.3%（差 +21.8pp），覆盖 Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🔴 **Vol Regime 升档**: ELEVATED → STRESS（vol_regime_v1）
   ⇒ 波动环境升档仅作环境标签，不判方向、不参与 Gate
🟡 **近现价集中开仓**: 12-11 142C ΔOI +41,646（距现价 +2.0%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SPCX---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SPCX: 今开 138.60 → 收盘 139.22（+0.4%） ｜ 今日高 143.29 ｜ 低 137.38 ｜ 昨收 137.98 → 收盘 139.22（+0.9%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-17，窗口结束前不做对错判定）

Options: P/C成交量 0.56 | OI比 0.67 | ATM IV 79.1% | Skew 7.2pp | Term 0.83 | ExpMove ±0.0%（近端） | Rank 86%
量化视角： IV 历史高位（Rank 86%，期权偏贵）｜期限结构倒挂（Term 0.83，近月 IV 高于远月）｜保护溢价显著（Skew 7.2pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.67）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.56×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.67×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-11（1D）±0.0% ｜ 12-14（4D）±4.8% ｜ 12-16（6D）±6.3% ｜ 12-18（8D）±0.0%
   ⇒ IV–VIX Spread: +52.9pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 142,677,947 | GEX Change vs 上次快照 -56,510,704 | Flip: Primary Flip: 133.32（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 781 / LOW 204 / INVALID 1485
结构观察区: Primary Flip 133.32（全链重定价，覆盖 100%）
最近结构参考: Flip 133（现价高于该位 4.4%）
量化视角： 正 Gamma（1.43亿，无历史分位）｜正 Gamma 减弱（5651万）｜现价位于 Flip 上方 4.42%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 134（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 133（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 146.0C — Vol 786 | 最新价 $2.50 | OI 143→37545 (ΔOI +37402张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增37402张（+26155.2% vs前日OI），连续性待观察（方向未知）
12-18 134.0P — Vol 601 | 最新价 $3.85 | OI 302→37344 (ΔOI +37042张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增37042张（+12265.6% vs前日OI），连续性待观察（方向未知）
12-18 118.0P — Vol 760 | 最新价 $0.68 | OI 2844→38167 (ΔOI +35323张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增35323张（+1242.0% vs前日OI），连续性待观察（方向未知）
12-11 140.0C — Vol 22,338 | 最新价 $2.20 | OI 10360→16843 (ΔOI +6483张) | ΔOI/Volume 29.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6483张（+62.6% vs前日OI），连续性待观察（方向未知）
12-11 145.0C — Vol 12,970 | 最新价 $0.76 | OI 41276→45132 (ΔOI +3856张) | ΔOI/Volume 29.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3856张（+9.3% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 120,106 张（Put 72,365 / Call 47,741），跨 2 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $14M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-11  C +61.2k / P +43.6k ｜ Activity HIGH ｜ 1D
12-14  C +2.0k / P +6.6k ｜ Activity HIGH ｜ 4D
12-16  C +1.3k / P +1.2k ｜ Activity HIGH ｜ 6D
12-18  C +19.5k / P +7.6k ｜ Activity MEDIUM △ ｜ 8D

📆 12-11 Forward Structure
存量OI: C 272.2k / P 181.9k，今日变化ΔOI: C +61.2k / P +43.6k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 79.0%，净 delta 敞口 1.5M shares
Top ΔOI: C 142 +41,646
仓位参考: Max Pain 134 ｜ Call Wall 145（+4.2%，弱）（OI 48.1k） ｜ Put Wall 130（-6.6%，弱）（OI 11.6k）
量化解读： 存量 Call 重｜ATM IV 79.0%｜历史 Rank 86%（近端代理）｜IV/RV 1.65×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 1,540,618 股

📆 12-14 Forward Structure
存量OI: C 13.2k / P 16.3k，今日变化ΔOI: C +2.0k / P +6.6k，平值价格ATM: C $3.45 / P $3.18 ｜ ATM IV 57.3%，净 delta 敞口 55k shares
Top ΔOI: P 130 -627
仓位参考: Max Pain 133 ｜ Call Wall 150（+7.7%，弱）（OI 1.8k） ｜ Put Wall 130（-6.6%，弱）（OI 1.5k）
量化解读： 存量 Put 重｜ATM IV 57.3%｜历史 Rank 86%（近端代理）｜IV/RV 1.19×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 55,339 股

📆 12-16 Forward Structure
存量OI: C 7.5k / P 4.9k，今日变化ΔOI: C +1.3k / P +1.2k，平值价格ATM: C $4.47 / P $4.24 ｜ ATM IV 61.7%，净 delta 敞口 13k shares
Top ΔOI: P 135 +274 ｜ C 145 +273
仓位参考: Max Pain 135 ｜ Call Wall 150（+7.7%，弱）（OI 0.8k） ｜ Put Wall 135（-3.0%，弱）（OI 0.5k）
量化解读： 存量 Call 重｜ATM IV 61.7%｜历史 Rank 86%（近端代理）｜IV/RV 1.29×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 12,530 股

12-18（MEDIUM △）Top ΔOI: 138P +9,176 ｜ 150C +9,012
12-18（MEDIUM △）仓位参考: Max Pain 140 ｜ Call Wall 150（+7.7%，弱）（OI 46.2k） ｜ Put Wall 134（-3.7%，弱）（OI 37.3k）

📅 事件差分（观察，非因果）: 12-11（1D）ATM IV 79.0% vs 12-14 57.3%（差 +21.8pp）——覆盖 Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 3 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol STRESS（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-10/SPCX_evening.json