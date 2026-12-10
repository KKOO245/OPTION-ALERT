# 期权晚报 2026-12-10（快照 16:40 ET）

📊 市场环境

SPY $703.50 ｜ QQQ $632.60
VIX 26.23 ↑26.5%（5D +42.1%） ｜ Vol Regime: STRESS
CNN 恐惧贪婪 24.1（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-11-23 15:59） —— 已自动降级 ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周四 12-10 08:30　【高】Core Inflation Rate MoM　预测 0.2 ｜ 实际 0.2 ｜ 前值 0.3　✅ 今日已公布
- 周四 12-10 08:30　【高】Core Inflation Rate YoY　预测 2.9 ｜ 实际 2.9 ｜ 前值 2.6　✅ 今日已公布
- 周四 12-10 08:30　【高】Inflation Rate MoM　预测 -0.1 ｜ 实际 -0.1 ｜ 前值 0.4　✅ 今日已公布
- 周四 12-10 08:30　【高】Inflation Rate YoY　预测 3.7 ｜ 实际 3.7 ｜ 前值 3.7　✅ 今日已公布

🔍 重点速览
🔴 **Vol Regime 升档**: ELEVATED → STRESS（vol_regime_v1）
   ⇒ 波动环境升档仅作环境标签，不判方向、不参与 Gate


## NNE---YAHOO

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
NNE: 今开 7.53 → 收盘 7.01（-6.9%） ｜ 今日高 7.69 ｜ 低 6.98 ｜ 昨收 7.68 → 收盘 7.01（-8.7%）
Target 等待验证: 3D_mdd >= 0.03（3D） — PENDING（评估日 ≈ 2026-12-15，窗口结束前不做对错判定）

Options: P/C成交量 0.20 | OI比 0.29 | ATM IV 78.5% | Skew -32.2pp | Term 1.16 | ExpMove ±5.1%（近端） | Rank 9%
量化视角： IV 历史低位（Rank 9%，期权偏便宜）｜期限结构正常偏陡（Term 1.16）｜Put 保护异常便宜（Skew -32.2pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.29）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.20×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.29×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-11（1D）±5.1% ｜ 12-18（8D）±12.8% ｜ 12-31（21D）±18.8%
   ⇒ IV–VIX Spread: +52.3pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 145,264 | GEX Change vs 上次快照 -56,408 | Flip: Primary Flip: 6.26（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 91%（带内） ｜ IV 有效性: VALID 145 / LOW 118 / INVALID 29
结构观察区: Primary Flip 6.26（全链重定价，覆盖 91%）
最近结构参考: Flip 6（现价高于该位 12.0%）
量化视角： 正 Gamma（15万，无历史分位）｜正 Gamma 减弱（6万）｜现价位于 Flip 上方 11.98%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 9（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 6（全链重定价，覆盖 91%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 7.5C — Vol 101 | 最新价 $0.28 | OI 9→105 (ΔOI +96张) | ΔOI/Volume 95.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增96张（+1066.7% vs前日OI），连续性待观察（方向未知）
12-18 8.5C — Vol 10 | 最新价 $0.15 | OI 117→177 (ΔOI +60张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增60张（+51.3% vs前日OI），值得跟踪（方向未知）
12-11 8.0C — Vol 189 | 最新价 $0.12 | OI 69→117 (ΔOI +48张) | ΔOI/Volume 25.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增48张（+69.6% vs前日OI），连续性待观察（方向未知）
12-18 9.0C — Vol 74 | 最新价 $0.11 | OI 35→70 (ΔOI +35张) | ΔOI/Volume 47.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增35张（+100.0% vs前日OI），连续性待观察（方向未知）
12-24 8.0P — Vol 10 | 最新价 $0.62 | OI 14→30 (ΔOI +16张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增16张（+114.3% vs前日OI），值得跟踪（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 255 张（Put 16 / Call 239），跨 3 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-11  C +6 / P +0 ｜ Activity LOW ｜ 1D
12-18  C +0 / P +10 ｜ Activity LOW ｜ 8D
12-24  C +0 / P +0 ｜ Activity LOW ｜ 14D
12-31  C +4 / P +0 ｜ Activity LOW ｜ 21D

📆 12-11 Forward Structure
存量OI: C 2.1k / P 0.6k，今日变化ΔOI: C +6 / P +0，平值价格ATM: C $0.20 / P $0.16 ｜ ATM IV 78.5%，净 delta 敞口 345 shares
Top ΔOI: C 7 +6
仓位参考: Max Pain 9 ｜ Call Wall 7.5（+7.0%，弱）（OI 0.1k）
量化解读： 存量 Call 重｜ATM IV 78.5%｜历史 Rank 9%（近端代理）｜IV/RV 0.91×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 345 股

12-18（Activity LOW）仓位参考: Max Pain 10

12-24（Activity LOW）仓位参考: Max Pain 11

12-31（Activity LOW）仓位参考: Max Pain 10 ｜ Put Wall 6.5（-7.3%）（OI 77）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup C v1 — Core Conditions
Price Regime DOWN | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 1 ｜ ? 1（? put_buy_confirmation）
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_mdd >= 0.03 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol STRESS（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-10/NNE_evening.json