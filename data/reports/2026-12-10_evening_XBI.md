# 期权晚报 2026-12-10（快照 16:40 ET）

📊 市场环境

SPY $703.50 ｜ QQQ $632.60
VIX 26.23 ↑26.5%（5D +42.1%） ｜ Vol Regime: STRESS
CNN 恐惧贪婪 24.1（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-11-26 01:05） —— 已自动降级 ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周四 12-10 08:30　【高】Core Inflation Rate MoM　预测 0.2 ｜ 实际 0.2 ｜ 前值 0.3　✅ 今日已公布
- 周四 12-10 08:30　【高】Core Inflation Rate YoY　预测 2.9 ｜ 实际 2.9 ｜ 前值 2.6　✅ 今日已公布
- 周四 12-10 08:30　【高】Inflation Rate MoM　预测 -0.1 ｜ 实际 -0.1 ｜ 前值 0.4　✅ 今日已公布
- 周四 12-10 08:30　【高】Inflation Rate YoY　预测 3.7 ｜ 实际 3.7 ｜ 前值 3.7　✅ 今日已公布

🔍 重点速览
🔴 **Gamma Regime 切换**: POSITIVE → NEGATIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）
🔴 **Vol Regime 升档**: ELEVATED → STRESS（vol_regime_v1）
   ⇒ 波动环境升档仅作环境标签，不判方向、不参与 Gate
🟡 **近现价集中开仓**: 12-11 149P ΔOI +19（距现价 -4.8%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## XBI---YAHOO

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
XBI: 今开 159.16 → 收盘 156.48（-1.7%） ｜ 今日高 160.65 ｜ 低 156.16 ｜ 昨收 160.52 → 收盘 156.48（-2.5%）
Target 等待验证: 3D 收盘涨跌 <= -0.02（3D） — PENDING（评估日 ≈ 2026-12-15，窗口结束前不做对错判定）

Options: P/C成交量 1.44 | OI比 1.73 | ATM IV 41.7% | Skew -10.1pp | Term 0.89 | ExpMove ±2.2%（近端） | Rank 85%
量化视角： IV 历史高位（Rank 85%，期权偏贵）｜期限结构倒挂（Term 0.89，近月 IV 高于远月）｜Put 保护异常便宜（Skew -10.1pp，Put IV < Call IV）｜当日成交偏 Put（P/C量 1.44）——观察点，非方向信号
   ⇒ Put/Call Volume: 1.44×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 1.73×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 12-11（1D）±2.2% ｜ 12-18（8D）±4.0% ｜ 12-31（21D）±3.6%
   ⇒ IV–VIX Spread: +15.5pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -860,848 | GEX Change vs 上次快照 -6,175,617 | Flip: Primary Flip: 156.62（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 91%（带内） ｜ IV 有效性: VALID 483 / LOW 195 / INVALID 67
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 156.62（全链重定价，覆盖 91%）
Put Wall 150（弱结构｜现价高于该位 4.3%）
最近结构参考: Flip 157（现价低于该位 0.1%）
量化视角： 负 Gamma（86万，无历史分位）｜由正转负（618万）｜现价位于 Flip 下方 0.09%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 150（Put Wall，弱结构）；上方 160（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 157（全链重定价，覆盖 91%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 161.0C — Vol 1,011 | 最新价 $1.81 | OI 32→4232 (ΔOI +4200张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4200张（+13125.0% vs前日OI），连续性待观察（方向未知）
12-18 153.0P — Vol 2,257 | 最新价 $1.00 | OI 156→3682 (ΔOI +3526张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3526张（+2260.3% vs前日OI），连续性待观察（方向未知）
12-18 147.0P — Vol 2,014 | 最新价 $0.34 | OI 5069→7837 (ΔOI +2768张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2768张（+54.6% vs前日OI），连续性待观察（方向未知）
12-11 164.0C — Vol 2,066 | 最新价 $0.40 | OI 89→2098 (ΔOI +2009张) | ΔOI/Volume 97.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2009张（+2257.3% vs前日OI），连续性待观察（方向未知）
12-11 165.0C — Vol 24 | 最新价 $0.54 | OI 498→2484 (ΔOI +1986张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1986张（+398.8% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 14,489 张（Put 6,294 / Call 8,195），跨 2 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-11  C -3 / P +22 ｜ Activity LOW ｜ 1D
12-18  C +1 / P -6 ｜ Activity LOW ｜ 8D
12-24  C +0 / P +8 ｜ Activity LOW ｜ 14D
12-31  C +0 / P +0 ｜ Activity LOW ｜ 21D

📆 12-11 Forward Structure
存量OI: C 16.2k / P 28.1k，今日变化ΔOI: C -3 / P +22，平值价格ATM: C $1.80 / P $1.65 ｜ ATM IV 41.8%，净 delta 敞口 -359 shares
Top ΔOI: P 149 +19 ｜ C 154 -3 ｜ P 149 +3
仓位参考: Max Pain 160 ｜ Call Wall 161（+2.9%）（OI 4.2k） ｜ Put Wall 150（-4.1%，弱）（OI 4.0k）
量化解读： 存量 Put 重｜ATM IV 41.8%｜历史 Rank 85%（近端代理）｜IV/RV 1.21×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 359 股

12-18（Activity LOW）仓位参考: Max Pain 144 ｜ Put Wall 147（-6.1%，弱）（OI 7.8k）

12-24（Activity LOW）仓位参考: Max Pain 153 ｜ Call Wall 155（-0.9%）（OI 0.3k） ｜ Put Wall 148（-5.4%，弱）（OI 0.2k）

12-31（Activity LOW）仓位参考: Max Pain 159 ｜ Call Wall 162（+3.5%，弱）（OI 0.1k） ｜ Put Wall 150（-4.1%，弱）（OI 0.3k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 1（? put_buy_confirmation）
验证状态: N=118 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=118）
环境: Vol STRESS（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-10/XBI_evening.json