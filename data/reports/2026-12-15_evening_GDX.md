# 期权晚报 2026-12-15（快照 16:40 ET）

📊 市场环境

SPY $688.57 ｜ QQQ $626.53
VIX 25.40 ↑3.2%（5D +16.4%） ｜ Vol Regime: STRESS
CNN 恐惧贪婪 22.1（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-15 21:40） ｜ ΔOI 口径：基准重建（中间有数据缺口，ΔOI 不计算）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周二 12-15 08:30　【高】PPI 生产者物价 MoM　预测 -0.2 ｜ 实际 -0.1 ｜ 前值 0.1　✅ 今日已公布
- 周三 12-16 08:30　【高】零售销售 MoM　预测 0 ｜ 实际 待公布 ｜ 前值 0.2
- 周四 12-17 08:30　【高】新屋开工　预测 1.253 ｜ 实际 待公布 ｜ 前值 1.309
- 周四 12-17 08:30　【高】建筑许可 Prel　预测 1.315 ｜ 实际 待公布 ｜ 前值 1.295

🔍 重点速览
🔴 **Vol Regime 升档**: ELEVATED → STRESS（vol_regime_v1）
   ⇒ 波动环境升档仅作环境标签，不判方向、不参与 Gate


## GDX---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
GDX: 今开 76.71 → 收盘 76.47（-0.3%） ｜ 今日高 77.72 ｜ 低 76.29 ｜ 昨收 75.91 → 收盘 76.47（+0.7%）
Target 等待验证: 3D 收盘涨跌 <= -0.02（3D） — PENDING（评估日 ≈ 2026-12-18，窗口结束前不做对错判定）

Options: P/C成交量 0.77 | OI比 0.56 | ATM IV 58.4% | Skew -1.4pp | Term 0.81 | ExpMove ±2.3%（近端） | Rank 91%
量化视角： IV 历史高位（Rank 91%，期权偏贵）｜期限结构倒挂（Term 0.81，近月 IV 高于远月）｜Put 保护异常便宜（Skew -1.4pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.56）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.77×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.56×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-16（1D）±2.3% ｜ 12-18（3D）±4.2% ｜ 12-21（6D）±4.7% ｜ 12-23（8D）±5.9%
   ⇒ IV–VIX Spread: +33.0pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -70,369,880 | GEX Change vs 上次快照 -12,706,061 | Flip: Primary Flip: 78.76（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 91%（带内） ｜ IV 有效性: VALID 602 / LOW 251 / INVALID 515
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 78.76（全链重定价，覆盖 91%）
Put Wall 75（现价高于该位 2.0%）
最近结构参考: Put Wall 75（现价高于该位 2.0%）
量化视角： 负 Gamma（7037万，无历史分位）｜负 Gamma 加深（1271万）｜现价位于 Flip 下方 2.90%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 75（Put Wall）；上方 77（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 79（全链重定价，覆盖 91%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 80.0C — Vol 1,008 | 最新价 $0.41 | OI 14483→29380 (ΔOI +14897张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增14897张（+102.9% vs前日OI），连续性待观察（方向未知）
12-18 83.0C — Vol 1,753 | 最新价 $0.12 | OI 3161→17315 (ΔOI +14154张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增14154张（+447.8% vs前日OI），连续性待观察（方向未知）
12-18 73.0P — Vol 137 | 最新价 $0.71 | OI 2071→11595 (ΔOI +9524张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9524张（+459.9% vs前日OI），连续性待观察（方向未知）
12-18 76.5P — Vol 341 | 最新价 $1.90 | OI 118→5052 (ΔOI +4934张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4934张（+4181.4% vs前日OI），连续性待观察（方向未知）
12-18 84.5C — Vol 46 | 最新价 $0.06 | OI 7752→11969 (ΔOI +4217张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4217张（+54.4% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 47,726 张（Put 14,458 / Call 33,268），跨 1 个期限｜近端保护（2 档，距现价 ≤5%，权利金合计约 $1M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-16  C N/A / P N/A ｜ Activity N/A ｜ 1D
12-18  C N/A / P N/A ｜ Activity N/A ｜ 3D
12-21  C N/A / P N/A ｜ Activity N/A ｜ 6D
12-23  C N/A / P N/A ｜ Activity N/A ｜ 8D
※ ΔOI 口径：基准重建（中间有数据缺口，ΔOI 不计算） —— 上次可用快照为 2026-12-11，中间缺 1 个交易日；ΔOI 是 2 天累计值而非日环比，不出数

📆 12-16 Forward Structure
存量OI: C 10.1k / P 5.7k，今日变化ΔOI: 不计算（基准重建，见上方口径说明），平值价格ATM: C $1.28 / P $0.48 ｜ ATM IV 58.4%
仓位参考: Max Pain 77 ｜ Call Wall 81（+5.9%，弱）（OI 2.8k） ｜ Put Wall 73（-4.5%）（OI 2.5k）
量化解读： 存量 Call 重｜ATM IV 58.4%｜历史 Rank 91%（近端代理）｜IV/RV 1.18×（近似）｜期限倒挂（近端 IV > 远月）

12-18（Activity LOW）仓位参考: Max Pain 80 ｜ Call Wall 80（+4.6%，弱）（OI 29.2k） ｜ Put Wall 75（-1.9%，弱）（OI 61.1k）

12-21（Activity LOW）仓位参考: Max Pain 81 ｜ Call Wall 81（+5.9%，弱）（OI 0.2k） ｜ Put Wall 74（-3.2%，弱）（OI 0.5k）

12-23（Activity LOW）仓位参考: Max Pain 80 ｜ Call Wall 81（+5.9%）（OI 0.2k） ｜ Put Wall 81（+5.9%，弱）（OI 18）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location near_put_concentration | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 1（? put_buy_confirmation）
验证状态: N=124 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=124）
环境: Vol STRESS（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-15/GDX_evening.json