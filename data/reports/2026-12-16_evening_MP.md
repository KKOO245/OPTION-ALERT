# 期权晚报 2026-12-16（快照 16:40 ET）

📊 市场环境

SPY $696.15 ｜ QQQ $638.94
VIX 23.77 ↓6.4%（5D +14.7%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 22.6（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-11-23 17:05） —— 已自动降级 ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-16 08:30　【高】零售销售 MoM　预测 0 ｜ 实际 0 ｜ 前值 0.3　✅ 今日已公布
- 周四 12-17 08:30　【高】新屋开工　预测 1.254 ｜ 实际 待公布 ｜ 前值 1.309
- 周四 12-17 08:30　【高】建筑许可 Prel　预测 1.31 ｜ 实际 待公布 ｜ 前值 1.295

🔍 重点速览
🔴 **Gamma Regime 切换**: POSITIVE → NEGATIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）
🟡 **近现价集中开仓**: 12-24 33C ΔOI +19（距现价 +1.5%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## MP---YAHOO

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
MP: 今开 33.59 → 收盘 32.52（-3.2%） ｜ 今日高 33.66 ｜ 低 31.64 ｜ 昨收 33.18 → 收盘 32.52（-2.0%）
Target 等待验证: 3D_mdd >= 0.03（3D） — PENDING（评估日 ≈ 2026-12-21，窗口结束前不做对错判定）

Options: P/C成交量 0.52 | OI比 0.39 | ATM IV 69.5% | Skew -2.9pp | Term 0.98 | ExpMove ±5.1%（近端） | Rank 52%
量化视角： IV 中性（Rank 52%）｜期限结构正常（Term 0.98）｜Put 保护异常便宜（Skew -2.9pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.39）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.52×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.39×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-18（2D）±5.1%
   ⇒ IV–VIX Spread: +45.8pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) nan | GEX Change vs 上次快照 nan | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 待盘点 ｜ IV 有效性: VALID 277 / LOW 93 / INVALID 21
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: NO_CROSS
量化视角： 正 Gamma（nan万，无历史分位）｜GEX 变化（nan万）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 40（MaxPain，仅结算参考）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 38.0C — Vol 420 | 最新价 $0.06 | OI 794→1132 (ΔOI +338张) | ΔOI/Volume 80.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增338张（+42.6% vs前日OI），连续性待观察（方向未知）
12-18 36.5C — Vol 152 | 最新价 $0.17 | OI 52→158 (ΔOI +106张) | ΔOI/Volume 69.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增106张（+203.8% vs前日OI），连续性待观察（方向未知）
12-18 35.5C — Vol 159 | 最新价 $0.26 | OI 324→401 (ΔOI +77张) | ΔOI/Volume 48.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增77张（+23.8% vs前日OI），连续性待观察（方向未知）
12-18 32.5P — Vol 29 | 最新价 $0.74 | OI 50→85 (ΔOI +35张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增35张（+70.0% vs前日OI），值得跟踪（方向未知）
12-31 36.0C — Vol 9 | 最新价 $0.91 | OI 21→49 (ΔOI +28张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增28张（+133.3% vs前日OI），值得跟踪（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 584 张（Put 35 / Call 549），跨 2 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-18  C +0.8k / P +42 ｜ Activity HIGH ｜ 2D
12-24  C +99 / P -90 ｜ Activity MEDIUM △ ｜ 8D
12-31  C +12 / P +74 ｜ Activity HIGH ｜ 15D
01-08  C +3 / P +59 ｜ Activity MEDIUM △ ｜ 23D

📆 12-18 Forward Structure
存量OI: C 78.2k / P 30.8k，今日变化ΔOI: C +0.8k / P +42，平值价格ATM: C $0.90 / P $0.77 ｜ ATM IV 69.5%，净 delta 敞口 15k shares
Top ΔOI: C 33 +218
仓位参考: Max Pain 40 ｜ Put Wall 35（+7.6%）（OI 6.9k）
量化解读： 存量 Call 重｜ATM IV 69.5%｜历史 Rank 52%（近端代理）｜IV/RV 1.23×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 14,982 股

12-24（MEDIUM △）Top ΔOI: 42P -97 ｜ 33C +19
12-24（MEDIUM △）仓位参考: Max Pain 41 ｜ Put Wall 31（-4.7%）（OI 2.1k）

📆 12-31 Forward Structure
存量OI: C 1.9k / P 0.7k，今日变化ΔOI: C +12 / P +74，ATM IV 68.4%，净 delta 敞口 -5k shares
Top ΔOI: P 35 +58 ｜ C 34 +7
仓位参考: Max Pain 39 ｜ Put Wall 35（+7.6%）（OI 0.1k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 68.4%｜历史 Rank 52%（近端代理）｜IV/RV 1.21×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 5,026 股

01-08（MEDIUM △）Top ΔOI: 34C +3
01-08（MEDIUM △）仓位参考: Max Pain 40 ｜ Put Wall 35（+7.6%，弱）（OI 85）

📅 事件差分（观察，非因果）: 12-18（2D）ATM IV 69.5% vs 12-24 63.9%（差 +5.7pp）——覆盖 零售销售 MoM、新屋开工、建筑许可 Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup C v1 — Core Conditions
Price Regime DOWN | Location ? | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 1 ｜ ? 1（? put_buy_confirmation）
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_mdd >= 0.03 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-16/MP_evening.json