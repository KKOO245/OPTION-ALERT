# 期权晨报 2026-12-07（快照 10:20 ET）

📊 市场环境

SPY $720.82 ｜ QQQ $644.16
VIX 22.86 ↑5.5%（5D +4.1%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 32.0（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据来源：全部更新自 2026-12-07

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-09 10:00　【高】成屋销售　预测 3.65 ｜ 实际 待公布 ｜ 前值 3.75
- 周三 12-09 14:00　【高】美联储利率决议　预测 4.25 ｜ 实际 待公布
- 周四 12-10 08:30　【高】Core Inflation Rate MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周四 12-10 08:30　【高】Core Inflation Rate YoY　预测 2.9 ｜ 实际 待公布 ｜ 前值 2.6
- 周四 12-10 08:30　【高】Inflation Rate MoM　预测 -0.1 ｜ 实际 待公布 ｜ 前值 0.4
- 周四 12-10 08:30　【高】Inflation Rate YoY　预测 3.7 ｜ 实际 待公布 ｜ 前值 3.7

🔍 重点速览
🔴 **事件差分**: 12-11（4D）ATM IV 145.3% vs 12-18 128.1%（差 +17.2pp），覆盖 成屋销售、美联储利率决议、Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🔴 **Gamma Regime 切换**: POSITIVE → NEGATIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）
🟡 **近现价集中开仓**: 12-11 90P ΔOI +2,651（距现价 -1.7%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SNDK

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SNDK  昨收 102.46 → 今开 93.72（-8.5%） | 较昨收变动（含盘初走势） ｜ 今日高 93.86 ｜ 低 88.29

Options: P/C成交量 0.44 | OI比 0.64 | ATM IV 145.3% | Skew 4.6pp | Term 0.73 | ExpMove ±12.7%（近端） | Rank 89%
量化视角： IV 历史高位（Rank 89%，期权偏贵）｜期限结构倒挂（Term 0.73，近月 IV 高于远月）｜保护溢价中性（Skew 4.6pp）｜存量 Call 偏重（OI比 0.64）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.44×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.64×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-11（4D）±12.7% ｜ 12-18（11D）±17.9% ｜ 12-24（17D）±16.2% ｜ 12-31（24D）±17.8%
   ⇒ IV–VIX Spread: +122.4pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -1,659,614 | GEX Change vs 上次快照 -14,157,182 | Flip: Primary Flip: 92.19（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 1175 / LOW 696 / INVALID 739
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 92.19（全链重定价，覆盖 100%）
最近结构参考: Flip 92（现价低于该位 0.6%）
量化视角： 负 Gamma（166万，无历史分位）｜由正转负（1416万）｜现价位于 Flip 下方 0.65%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 97（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 92（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 90.0P — Vol 8,780 | 最新价 $2.32 | OI 2539→5190 (ΔOI +2651张) | ΔOI/Volume 30.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2651张（+104.4% vs前日OI），连续性待观察（方向未知）
12-11 120.0C — Vol 10,402 | 最新价 $1.89 | OI 6197→8765 (ΔOI +2568张) | ΔOI/Volume 24.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2568张（+41.4% vs前日OI），连续性待观察（方向未知）
12-11 115.0C — Vol 13,595 | 最新价 $2.88 | OI 1295→3860 (ΔOI +2565张) | ΔOI/Volume 18.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2565张（+198.1% vs前日OI），连续性待观察（方向未知）
12-11 110.0C — Vol 29,389 | 最新价 $4.20 | OI 14658→17182 (ΔOI +2524张) | ΔOI/Volume 8.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2524张（+17.2% vs前日OI），连续性待观察（方向未知）
12-11 95.0P — Vol 5,973 | 最新价 $3.83 | OI 1363→3332 (ΔOI +1969张) | ΔOI/Volume 33.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1969张（+144.5% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 12,277 张（Put 4,620 / Call 7,657），跨 1 个期限｜近端保护（2 档，距现价 ≤5%，权利金合计约 $1M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-11  C +23.4k / P +21.3k ｜ Activity HIGH ｜ 4D
12-18  C +0.9k / P -9.4k ｜ Activity MEDIUM △ ｜ 11D
12-24  C +2.1k / P +0.2k ｜ Activity MEDIUM △ ｜ 17D
12-31  C +0.5k / P +0.7k ｜ Activity HIGH ｜ 24D

📆 12-11 Forward Structure
存量OI: C 141.4k / P 90.3k，今日变化ΔOI: C +23.4k / P +21.3k，平值价格ATM: C $5.80 / P $5.79 ｜ ATM IV 145.3%，净 delta 敞口 -581k shares
Top ΔOI: P 90 +2,651 ｜ C 120 +2,568 ｜ C 115 +2,565
仓位参考: Max Pain 97 ｜ Call Wall 95（+3.7%，弱）（OI 7.5k） ｜ Put Wall 90（-1.7%，弱）（OI 5.2k）
量化解读： 存量 Call 重｜ATM IV 145.3%｜历史 Rank 89%（近端代理）｜IV/RV 0.18×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 580,676 股

12-18（MEDIUM △）Top ΔOI: 87P -3,865 ｜ 62P -2,939
12-18（MEDIUM △）仓位参考: Max Pain 101 ｜ Call Wall 100（+9.2%，弱）（OI 12.8k） ｜ Put Wall 87.5（-4.5%，弱）（OI 19.1k）

12-24（MEDIUM △）Top ΔOI: 105C +364
12-24（MEDIUM △）仓位参考: Max Pain 103 ｜ Put Wall 87.5（-4.5%，弱）（OI 1.7k）

📆 12-31 Forward Structure
存量OI: C 49.4k / P 28.9k，今日变化ΔOI: C +0.5k / P +0.7k，平值价格ATM: C $10.40 / P $5.93 ｜ ATM IV 110.1%，净 delta 敞口 -17k shares
Top ΔOI: C 120 -638 ｜ C 115 +343 ｜ P 90 +230
仓位参考: Max Pain 95 ｜ Put Wall 90（-1.7%，弱）（OI 1.4k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 110.1%｜历史 Rank 89%（近端代理）｜IV/RV 0.14×（近似）｜净 delta 敞口 负 16,739 股

📅 事件差分（观察，非因果）: 12-11（4D）ATM IV 145.3% vs 12-18 128.1%（差 +17.2pp）——覆盖 成屋销售、美联储利率决议、Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 1（? put_buy_confirmation）
验证状态: N=111 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=111）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-07/SNDK_morning.json