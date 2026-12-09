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
🔴 **事件差分**: 12-11（2D）ATM IV 130.7% vs 12-18 105.3%（差 +25.4pp），覆盖 成屋销售、美联储利率决议、Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-11 200C ΔOI +887（距现价 +3.3%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## BE---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
BE: 今开 188.04 → 收盘 193.59（+3.0%） ｜ 今日高 198.40 ｜ 低 187.68 ｜ 昨收 188.74 → 收盘 193.59（+2.6%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-16，窗口结束前不做对错判定）

Options: P/C成交量 0.62 | OI比 0.80 | ATM IV 130.7% | Skew 8.0pp | Term 0.69 | ExpMove ±7.8%（近端） | Rank 83%
量化视角： IV 历史高位（Rank 83%，期权偏贵）｜期限结构倒挂（Term 0.69，近月 IV 高于远月）｜保护溢价显著（Skew 8.0pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.80）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.62×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.80×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-11（2D）±7.8% ｜ 12-18（9D）±13.4% ｜ 12-24（15D）±15.5% ｜ 12-31（22D）±18.6%
   ⇒ IV–VIX Spread: +110.0pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -1,129,498 | GEX Change vs 上次快照 2,939,845 | Flip: Primary Flip: 195.88（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 585 / LOW 182 / INVALID 211
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 195.88（全链重定价，覆盖 100%）
Call Wall 200（弱结构｜现价低于该位 3.2%）
最近结构参考: Flip 196（现价低于该位 1.2%）
量化视角： 负 Gamma（113万，无历史分位）｜负 Gamma 缓解（+294万）｜现价位于 Flip 下方 1.17%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 195（MaxPain，仅结算参考） / 200（Call Wall，弱结构）。
• Gamma 区域：切换参考 196（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 200.0P — Vol 293 | 最新价 $15.13 | OI 1061→1622 (ΔOI +561张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增561张（+52.9% vs前日OI），连续性待观察（方向未知）
12-11 200.0C — Vol 3,049 | 最新价 $4.11 | OI 1002→1476 (ΔOI +474张) | ΔOI/Volume 15.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增474张（+47.3% vs前日OI），连续性待观察（方向未知）
12-11 212.5C — Vol 884 | 最新价 $1.51 | OI 139→610 (ΔOI +471张) | ΔOI/Volume 53.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增471张（+338.9% vs前日OI），连续性待观察（方向未知）
12-11 177.5P — Vol 570 | 最新价 $4.02 | OI 502→919 (ΔOI +417张) | ΔOI/Volume 73.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增417张（+83.1% vs前日OI），连续性待观察（方向未知）
12-11 220.0C — Vol 1,291 | 最新价 $0.76 | OI 743→1158 (ΔOI +415张) | ΔOI/Volume 32.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增415张（+55.9% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 2,338 张（Put 978 / Call 1,360），跨 1 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $1M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-11  C +9.7k / P +7.3k ｜ Activity HIGH ｜ 2D
12-18  C +4.1k / P -3.9k ｜ Activity HIGH ｜ 9D
12-24  C +0.4k / P +0.3k ｜ Activity HIGH ｜ 15D
12-31  C +48 / P +1.5k ｜ Activity HIGH ｜ 22D

📆 12-11 Forward Structure
存量OI: C 35.4k / P 28.2k，今日变化ΔOI: C +9.7k / P +7.3k，平值价格ATM: C $8.10 / P $7.00 ｜ ATM IV 130.7%，净 delta 敞口 243k shares
Top ΔOI: C 200 +887 ｜ C 220 +855 ｜ C 207 +730
仓位参考: Max Pain 195 ｜ Call Wall 200（+3.3%，弱）（OI 1.9k） ｜ Put Wall 175（-9.6%）（OI 2.6k）
量化解读： 存量 Call 重｜ATM IV 130.7%｜历史 Rank 83%（近端代理）｜IV/RV 0.98×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 243,031 股

📆 12-18 Forward Structure
存量OI: C 80.9k / P 87.4k，今日变化ΔOI: C +4.1k / P -3.9k，平值价格ATM: C $13.29 / P $12.70 ｜ ATM IV 105.3%，净 delta 敞口 297k shares
Top ΔOI: P 175 -2,867 ｜ P 170 -873 ｜ C 200 +734
仓位参考: Max Pain 200 ｜ Call Wall 200（+3.3%，弱）（OI 6.3k） ｜ Put Wall 200（+3.3%，弱）（OI 6.7k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 105.3%｜历史 Rank 83%（近端代理）｜IV/RV 0.79×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 297,224 股

📆 12-24 Forward Structure
存量OI: C 7.6k / P 8.1k，今日变化ΔOI: C +0.4k / P +0.3k，平值价格ATM: C $15.92 / P $14.00 ｜ ATM IV 98.4%，净 delta 敞口 -10k shares
Top ΔOI: P 180 +527 ｜ P 160 -327 ｜ P 200 +148
仓位参考: Max Pain 185 ｜ Call Wall 200（+3.3%，弱）（OI 0.5k） ｜ Put Wall 180（-7.0%，弱）（OI 0.7k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 98.4%｜历史 Rank 83%（近端代理）｜IV/RV 0.74×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 10,340 股

📆 12-31 Forward Structure
存量OI: C 9.7k / P 6.3k，今日变化ΔOI: C +48 / P +1.5k，平值价格ATM: C $17.00 / P $19.05 ｜ ATM IV 92.7%，净 delta 敞口 -36k shares
Top ΔOI: P 175 +498 ｜ P 185 +310 ｜ P 180 +155
仓位参考: Max Pain 190 ｜ Call Wall 200（+3.3%，弱）（OI 0.5k） ｜ Put Wall 175（-9.6%，弱）（OI 0.7k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 92.7%｜历史 Rank 83%（近端代理）｜IV/RV 0.69×（近似）｜净 delta 敞口 负 36,387 股

📅 事件差分（观察，非因果）: 12-11（2D）ATM IV 130.7% vs 12-18 105.3%（差 +25.4pp）——覆盖 成屋销售、美联储利率决议、Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-09/BE_evening.json