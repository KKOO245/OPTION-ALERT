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
🔴 **事件差分**: 12-11（2D）ATM IV 108.1% vs 12-18 73.0%（差 +35.1pp），覆盖 成屋销售、美联储利率决议、Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-11 130P ΔOI +801（距现价 -4.1%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SOXX---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SOXX: 今开 130.21 → 收盘 135.55（+4.1%） ｜ 今日高 135.88 ｜ 低 130.10 ｜ 昨收 130.95 → 收盘 135.55（+3.5%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-16，窗口结束前不做对错判定）

Options: P/C成交量 1.31 | OI比 1.59 | ATM IV 108.1% | Skew 17.9pp | Term 0.53 | ExpMove ±6.2%（近端） | Rank 100%
量化视角： IV 历史高位（Rank 100%，期权偏贵）｜期限结构倒挂（Term 0.53，近月 IV 高于远月）｜保护溢价显著（Skew 17.9pp，Put 明显贵于 Call）｜当日成交偏 Put（P/C量 1.31）——观察点，非方向信号
   ⇒ Put/Call Volume: 1.31×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 1.59×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 12-11（2D）±6.2% ｜ 12-18（9D）±8.5% ｜ 12-24（15D）±9.9% ｜ 12-31（22D）±11.7%
   ⇒ IV–VIX Spread: +87.4pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -12,034,747 | GEX Change vs 上次快照 14,581,531 | Flip: Primary Flip: 138.61（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 617 / LOW 386 / INVALID 501
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 138.61（全链重定价，覆盖 100%）
最近结构参考: Flip 139（现价低于该位 2.2%）
量化视角： 负 Gamma（1203万，无历史分位）｜负 Gamma 缓解（+1458万）｜现价位于 Flip 下方 2.20%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 137（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 139（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 124.0C — Vol 21 | 最新价 $8.10 | OI 8→850 (ΔOI +842张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增842张（+10525.0% vs前日OI），连续性待观察（方向未知）
12-18 145.0C — Vol 166 | 最新价 $1.40 | OI 59065→59815 (ΔOI +750张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增750张（+1.3% vs前日OI），值得跟踪（方向未知）
12-11 132.0P — Vol 21 | 最新价 $4.62 | OI 32→600 (ΔOI +568张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增568张（+1775.0% vs前日OI），连续性待观察（方向未知）
12-18 126.0P — Vol 500 | 最新价 $4.40 | OI 704→1217 (ΔOI +513张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增513张（+72.9% vs前日OI），连续性待观察（方向未知）
12-18 136.0C — Vol 12 | 最新价 $4.10 | OI 20→322 (ΔOI +302张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增302张（+1510.0% vs前日OI），值得跟踪（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 2,975 张（Put 1,081 / Call 1,894），跨 2 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $0M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-11  C +2.9k / P +1.7k ｜ Activity HIGH ｜ 2D
12-18  C -4.5k / P -5.6k ｜ Activity HIGH ｜ 9D
12-24  C +0.1k / P +0.1k ｜ Activity LOW ｜ 15D
12-31  C +0.5k / P +73 ｜ Activity MEDIUM △ ｜ 22D

📆 12-11 Forward Structure
存量OI: C 19.0k / P 30.1k，今日变化ΔOI: C +2.9k / P +1.7k，平值价格ATM: C $3.60 / P $4.85 ｜ ATM IV 108.1%，净 delta 敞口 146k shares
Top ΔOI: C 124 +841 ｜ P 130 +801 ｜ P 132 +566
仓位参考: Max Pain 137 ｜ Call Wall 135（-0.4%，弱）（OI 2.5k） ｜ Put Wall 134（-1.1%，弱）（OI 2.3k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 108.1%｜历史 Rank 100%（近端代理）｜IV/RV 1.31×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 145,983 股

📆 12-18 Forward Structure
存量OI: C 302.0k / P 197.4k，今日变化ΔOI: C -4.5k / P -5.6k，平值价格ATM: C $4.10 / P $7.40 ｜ ATM IV 73.0%，净 delta 敞口 273k shares
Top ΔOI: P 125 -4,598 ｜ C 155 -3,473 ｜ P 130 -1,716
仓位参考: Max Pain 145 ｜ Put Wall 130（-4.1%，弱）（OI 14.6k）
量化解读： 存量 Call 重｜ATM IV 73.0%｜历史 Rank 100%（近端代理）｜IV/RV 0.89×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 273,208 股

12-24（Activity LOW）仓位参考: Max Pain 131 ｜ Call Wall 131（-3.4%）（OI 10.0k）

12-31（MEDIUM △）Top ΔOI: 126P +181 ｜ 135P -143
12-31（MEDIUM △）仓位参考: Max Pain 140 ｜ Call Wall 140（+3.3%，弱）（OI 3.3k） ｜ Put Wall 135（-0.4%）（OI 15.4k）

📅 事件差分（观察，非因果）: 12-11（2D）ATM IV 108.1% vs 12-18 73.0%（差 +35.1pp）——覆盖 成屋销售、美联储利率决议、Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-09/SOXX_evening.json