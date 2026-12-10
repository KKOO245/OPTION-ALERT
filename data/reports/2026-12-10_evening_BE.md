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
🔴 **事件差分**: 12-11（1D）ATM IV 123.6% vs 12-18 107.4%（差 +16.2pp），覆盖 Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🔴 **Vol Regime 升档**: ELEVATED → STRESS（vol_regime_v1）
   ⇒ 波动环境升档仅作环境标签，不判方向、不参与 Gate
🟡 **近现价集中开仓**: 12-18 175P ΔOI -1,301（距现价 -2.9%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## BE---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
BE: 今开 189.32 → 收盘 180.31（-4.8%） ｜ 今日高 194.80 ｜ 低 179.82 ｜ 昨收 193.59 → 收盘 180.31（-6.9%）
Target 等待验证: 3D 收盘涨跌 <= -0.02（3D） — PENDING（评估日 ≈ 2026-12-15，窗口结束前不做对错判定）

Options: P/C成交量 0.63 | OI比 0.80 | ATM IV 123.6% | Skew 8.4pp | Term 0.76 | ExpMove ±5.3%（近端） | Rank 79%
量化视角： IV 历史高位（Rank 79%，期权偏贵）｜期限结构倒挂（Term 0.76，近月 IV 高于远月）｜保护溢价显著（Skew 8.4pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.80）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.63×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.80×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-11（1D）±5.3% ｜ 12-18（8D）±12.7% ｜ 12-24（14D）±15.6% ｜ 12-31（21D）±18.8%
   ⇒ IV–VIX Spread: +97.3pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -7,765,701 | GEX Change vs 上次快照 -4,729,532 | Flip: Primary Flip: 193.11（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 568 / LOW 201 / INVALID 279
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 193.11（全链重定价，覆盖 100%）
最近结构参考: Flip 193（现价低于该位 6.6%）
量化视角： 负 Gamma（777万，无历史分位）｜负 Gamma 加深（473万）｜现价位于 Flip 下方 6.63%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 198（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 193（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 220.0C — Vol 1,453 | 最新价 $3.89 | OI 4021→4595 (ΔOI +574张) | ΔOI/Volume 39.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增574张（+14.3% vs前日OI），连续性待观察（方向未知）
12-24 180.0P — Vol 186 | 最新价 $9.25 | OI 170→689 (ΔOI +519张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增519张（+305.3% vs前日OI），连续性待观察（方向未知）
12-11 175.0P — Vol 412 | 最新价 $1.72 | OI 2056→2561 (ΔOI +505张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增505张（+24.6% vs前日OI），连续性待观察（方向未知）
12-11 190.0C — Vol 1,903 | 最新价 $9.33 | OI 312→791 (ΔOI +479张) | ΔOI/Volume 25.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增479张（+153.5% vs前日OI），连续性待观察（方向未知）
12-18 200.0C — Vol 1,857 | 最新价 $9.86 | OI 5841→6307 (ΔOI +466张) | ΔOI/Volume 25.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增466张（+8.0% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 2,543 张（Put 1,024 / Call 1,519），跨 3 个期限｜近端保护（2 档，距现价 ≤5%，权利金合计约 $1M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-11  C +2.4k / P +2.0k ｜ Activity HIGH ｜ 1D
12-18  C +1.5k / P -0.5k ｜ Activity MEDIUM △ ｜ 8D
12-24  C +0.2k / P +0.5k ｜ Activity HIGH ｜ 14D
12-31  C +0.8k / P +1.7k ｜ Activity HIGH ｜ 21D

📆 12-11 Forward Structure
存量OI: C 37.8k / P 30.2k，今日变化ΔOI: C +2.4k / P +2.0k，平值价格ATM: C $4.92 / P $4.60 ｜ ATM IV 123.6%，净 delta 敞口 -89k shares
Top ΔOI: P 197 +467
仓位参考: Max Pain 198 ｜ Call Wall 195（+8.1%，弱）（OI 0.9k） ｜ Put Wall 175（-2.9%）（OI 2.6k）
量化解读： 存量 Call 重｜ATM IV 123.6%｜历史 Rank 79%（近端代理）｜IV/RV 0.92×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 88,955 股

12-18（MEDIUM △）Top ΔOI: 175P -1,301 ｜ 200C -672
12-18（MEDIUM △）仓位参考: Max Pain 200 ｜ Call Wall 180（-0.2%，弱）（OI 2.5k） ｜ Put Wall 175（-2.9%，弱）（OI 4.4k）

📆 12-24 Forward Structure
存量OI: C 7.9k / P 8.6k，今日变化ΔOI: C +0.2k / P +0.5k，平值价格ATM: C $14.57 / P $13.50 ｜ ATM IV 99.0%，净 delta 敞口 -16k shares
Top ΔOI: P 175 +216 ｜ P 180 +158 ｜ P 165 +79
仓位参考: Max Pain 185 ｜ Call Wall 180（-0.2%，弱）（OI 0.4k） ｜ Put Wall 180（-0.2%，弱）（OI 0.8k）
量化解读： 存量两侧均衡｜ATM IV 99.0%｜历史 Rank 79%（近端代理）｜IV/RV 0.74×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 16,345 股

📆 12-31 Forward Structure
存量OI: C 10.5k / P 8.0k，今日变化ΔOI: C +0.8k / P +1.7k，平值价格ATM: C $18.05 / P $15.88 ｜ ATM IV 96.9%，净 delta 敞口 -15k shares
Top ΔOI: P 155 +1,410 ｜ C 205 +271 ｜ C 200 +202
仓位参考: Max Pain 190 ｜ Call Wall 175（-2.9%，弱）（OI 0.4k） ｜ Put Wall 175（-2.9%，弱）（OI 0.8k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 96.9%｜历史 Rank 79%（近端代理）｜IV/RV 0.72×（近似）｜净 delta 敞口 负 14,654 股

📅 事件差分（观察，非因果）: 12-11（1D）ATM IV 123.6% vs 12-18 107.4%（差 +16.2pp）——覆盖 Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 1（? put_buy_confirmation）
验证状态: N=118 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=118）
环境: Vol STRESS（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-10/BE_evening.json