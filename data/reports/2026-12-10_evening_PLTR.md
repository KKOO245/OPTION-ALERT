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
🟡 **事件差分**: 12-11 ATM IV 74.6% vs 12-18 61.1%（差 +13.5pp）
   ⇒ 覆盖事件的期限隐含波动相对相邻期限偏高（观察，非因果）
🟡 **近现价集中开仓**: 12-11 187P ΔOI +1,005（距现价 +3.7%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## PLTR---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
PLTR: 今开 187.19 → 收盘 180.87（-3.4%） ｜ 今日高 192.22 ｜ 低 180.38 ｜ 昨收 188.41 → 收盘 180.87（-4.0%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-17，窗口结束前不做对错判定）

Options: P/C成交量 0.67 | OI比 0.61 | ATM IV 74.6% | Skew 8.8pp | Term 0.72 | ExpMove ±3.2%（近端） | Rank 83%
量化视角： IV 历史高位（Rank 83%，期权偏贵）｜期限结构倒挂（Term 0.72，近月 IV 高于远月）｜保护溢价显著（Skew 8.8pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.61）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.67×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.61×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-11（1D）±3.2% ｜ 12-18（8D）±7.1% ｜ 12-24（14D）±9.1% ｜ 12-31（21D）±10.6%
   ⇒ IV–VIX Spread: +48.4pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 55,730,545 | GEX Change vs 上次快照 -42,433,965 | Flip: Primary Flip: 170.16（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 477 / LOW 186 / INVALID 221
结构观察区: Primary Flip 170.16（全链重定价，覆盖 100%）
最近结构参考: Flip 170（现价高于该位 6.3%）
量化视角： 正 Gamma（5573万，无历史分位）｜正 Gamma 减弱（4243万）｜现价位于 Flip 上方 6.30%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 178（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 170（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 175.0P — Vol 3,956 | 最新价 $0.39 | OI 1620→2652 (ΔOI +1032张) | ΔOI/Volume 26.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1032张（+63.7% vs前日OI），连续性待观察（方向未知）
12-18 200.0C — Vol 4,243 | 最新价 $2.39 | OI 12797→13766 (ΔOI +969张) | ΔOI/Volume 22.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增969张（+7.6% vs前日OI），连续性待观察（方向未知）
12-11 177.5P — Vol 4,208 | 最新价 $0.64 | OI 1149→2005 (ΔOI +856张) | ΔOI/Volume 20.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增856张（+74.5% vs前日OI），连续性待观察（方向未知）
12-11 202.5C — Vol 1,409 | 最新价 $0.25 | OI 491→1339 (ΔOI +848张) | ΔOI/Volume 60.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增848张（+172.7% vs前日OI），连续性待观察（方向未知）
12-18 105.0P — Vol 113 | 最新价 $0.04 | OI 11609→12397 (ΔOI +788张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增788张（+6.8% vs前日OI），值得跟踪（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 4,493 张（Put 2,676 / Call 1,817），跨 2 个期限｜远端彩票/名义（1 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-11  C +1.6k / P +3.6k ｜ Activity HIGH ｜ 1D
12-18  C +0.6k / P +0.1k ｜ Activity MEDIUM △ ｜ 8D
12-24  C +1.2k / P +1.0k ｜ Activity HIGH ｜ 14D
12-31  C +1.1k / P +0.6k ｜ Activity HIGH ｜ 21D

📆 12-11 Forward Structure
存量OI: C 93.0k / P 57.0k，今日变化ΔOI: C +1.6k / P +3.6k，平值价格ATM: C $3.35 / P $2.49 ｜ ATM IV 74.6%，净 delta 敞口 -312k shares
Top ΔOI: P 187 +1,005 ｜ C 195 +915
仓位参考: Max Pain 178 ｜ Call Wall 195（+7.8%，弱）（OI 14.9k） ｜ Put Wall 170（-6.0%，弱）（OI 6.1k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 74.6%｜历史 Rank 83%（近端代理）｜IV/RV 1.26×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 311,866 股

12-18（MEDIUM △）Top ΔOI: 175P -726 ｜ 192C +644
12-18（MEDIUM △）仓位参考: Max Pain 140 ｜ Call Wall 190（+5.0%，弱）（OI 11.8k） ｜ Put Wall 170（-6.0%，弱）（OI 6.7k）

📆 12-24 Forward Structure
存量OI: C 13.9k / P 8.8k，今日变化ΔOI: C +1.2k / P +1.0k，平值价格ATM: C $8.98 / P $7.50 ｜ ATM IV 58.2%，净 delta 敞口 -440 shares
Top ΔOI: C 190 +337
仓位参考: Max Pain 170 ｜ Call Wall 190（+5.0%，弱）（OI 1.7k） ｜ Put Wall 165（-8.8%，弱）（OI 0.5k）
量化解读： 存量 Call 重｜ATM IV 58.2%｜历史 Rank 83%（近端代理）｜IV/RV 0.98×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 440 股

📆 12-31 Forward Structure
存量OI: C 16.2k / P 10.3k，今日变化ΔOI: C +1.1k / P +0.6k，平值价格ATM: C $10.25 / P $8.94 ｜ ATM IV 55.1%，净 delta 敞口 2k shares
Top ΔOI: C 195 +213
仓位参考: Max Pain 170 ｜ Call Wall 195（+7.8%，弱）（OI 1.3k） ｜ Put Wall 170（-6.0%，弱）（OI 1.4k）
量化解读： 存量 Call 重｜ATM IV 55.1%｜历史 Rank 83%（近端代理）｜IV/RV 0.93×（近似）｜净 delta 敞口 正 1,536 股

📅 事件差分（观察，非因果）: 12-11（1D）ATM IV 74.6% vs 12-18 61.1%（差 +13.5pp）——覆盖 Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime DOWN | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol STRESS（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-10/PLTR_evening.json