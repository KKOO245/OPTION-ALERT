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
🔴 **事件差分**: 12-11（2D）ATM IV 162.5% vs 12-18 129.2%（差 +33.3pp），覆盖 成屋销售、美联储利率决议、Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🔴 **Gamma Regime 切换**: NEGATIVE → POSITIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）
🟡 **近现价集中开仓**: 12-11 90C ΔOI +3,901（距现价 -3.7%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SNDK---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SNDK: 今开 87.90 → 收盘 93.42（+6.3%） ｜ 今日高 94.41 ｜ 低 87.85 ｜ 昨收 89.60 → 收盘 93.42（+4.3%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-16，窗口结束前不做对错判定）

Options: P/C成交量 0.31 | OI比 0.66 | ATM IV 162.5% | Skew 8.7pp | Term 0.66 | ExpMove ±9.8%（近端） | Rank 94%
量化视角： IV 历史高位（Rank 94%，期权偏贵）｜期限结构倒挂（Term 0.66，近月 IV 高于远月）｜保护溢价显著（Skew 8.7pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.66）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.31×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.66×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-11（2D）±9.8% ｜ 12-18（9D）±16.4% ｜ 12-24（15D）±18.7% ｜ 12-31（22D）±20.3%
   ⇒ IV–VIX Spread: +141.7pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 8,019,186 | GEX Change vs 上次快照 13,072,363 | Flip: Primary Flip: 91.05（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 1145 / LOW 786 / INVALID 679
结构观察区: Primary Flip 91.05（全链重定价，覆盖 100%）
最近结构参考: Flip 91（现价高于该位 2.6%）
量化视角： 正 Gamma（802万，无历史分位）｜由负转正（+1307万）｜现价位于 Flip 上方 2.60%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 93（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 91（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 100.0C — Vol 12,044 | 最新价 $1.30 | OI 6514→10300 (ΔOI +3786张) | ΔOI/Volume 31.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3786张（+58.1% vs前日OI），连续性待观察（方向未知）
12-11 80.0P — Vol 2,854 | 最新价 $1.25 | OI 11804→14424 (ΔOI +2620张) | ΔOI/Volume 91.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2620张（+22.2% vs前日OI），连续性待观察（方向未知）
12-11 85.0P — Vol 5,376 | 最新价 $2.67 | OI 4197→6327 (ΔOI +2130张) | ΔOI/Volume 39.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2130张（+50.8% vs前日OI），连续性待观察（方向未知）
12-11 95.0C — Vol 8,615 | 最新价 $2.55 | OI 7540→9133 (ΔOI +1593张) | ΔOI/Volume 18.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1593张（+21.1% vs前日OI），连续性待观察（方向未知）
12-11 83.75C — Vol 194 | 最新价 $8.90 | OI 91→1645 (ΔOI +1554张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1554张（+1707.7% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 11,683 张（Put 4,750 / Call 6,933），跨 1 个期限｜有实质成本保护 2 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-11  C +22.7k / P +17.6k ｜ Activity HIGH ｜ 2D
12-18  C -1.2k / P +5 ｜ Activity MEDIUM △ ｜ 9D
12-24  C +3.8k / P +0.3k ｜ Activity HIGH ｜ 15D
12-31  C +2.2k / P +1.6k ｜ Activity HIGH ｜ 22D

📆 12-11 Forward Structure
存量OI: C 164.1k / P 107.9k，今日变化ΔOI: C +22.7k / P +17.6k，平值价格ATM: C $4.66 / P $4.50 ｜ ATM IV 162.5%，净 delta 敞口 1.2M shares
Top ΔOI: C 90 +3,901 ｜ P 85 +3,329 ｜ C 95 +3,072
仓位参考: Max Pain 93 ｜ Call Wall 95（+1.7%，弱）（OI 10.6k） ｜ Put Wall 85（-9.0%，弱）（OI 7.5k）
量化解读： 存量 Call 重｜ATM IV 162.5%｜历史 Rank 94%（近端代理）｜IV/RV 0.20×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 1,207,497 股

12-18（MEDIUM △）Top ΔOI: 60P -3,698 ｜ 75P +2,018
12-18（MEDIUM △）仓位参考: Max Pain 101 ｜ Call Wall 100（+7.0%，弱）（OI 12.6k） ｜ Put Wall 87.5（-6.3%，弱）（OI 19.0k）

📆 12-24 Forward Structure
存量OI: C 45.6k / P 31.8k，今日变化ΔOI: C +3.8k / P +0.3k，平值价格ATM: C $8.76 / P $8.70 ｜ ATM IV 117.2%，净 delta 敞口 136k shares
Top ΔOI: C 100 +670 ｜ C 90 +439
仓位参考: Max Pain 100 ｜ Call Wall 100（+7.0%，弱）（OI 1.6k） ｜ Put Wall 87.5（-6.3%，弱）（OI 1.6k）
量化解读： 存量 Call 重｜ATM IV 117.2%｜历史 Rank 94%（近端代理）｜IV/RV 0.15×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 136,217 股

📆 12-31 Forward Structure
存量OI: C 51.6k / P 30.4k，今日变化ΔOI: C +2.2k / P +1.6k，平值价格ATM: C $8.39 / P $10.60 ｜ ATM IV 108.8%，净 delta 敞口 54k shares
Top ΔOI: C 100 +591 ｜ P 98 +427
仓位参考: Max Pain 95 ｜ Put Wall 90（-3.7%，弱）（OI 1.4k）
量化解读： 存量 Call 重｜ATM IV 108.8%｜历史 Rank 94%（近端代理）｜IV/RV 0.13×（近似）｜净 delta 敞口 正 53,739 股

📅 事件差分（观察，非因果）: 12-11（2D）ATM IV 162.5% vs 12-18 129.2%（差 +33.3pp）——覆盖 成屋销售、美联储利率决议、Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-09/SNDK_evening.json