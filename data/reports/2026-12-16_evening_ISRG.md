# 期权晚报 2026-12-16（快照 16:40 ET）

📊 市场环境

SPY $696.15 ｜ QQQ $638.94
VIX 23.77 ↓6.4%（5D +14.7%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 22.6（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-11-23 15:15） —— 已自动降级 ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-16 08:30　【高】零售销售 MoM　预测 0 ｜ 实际 0 ｜ 前值 0.3　✅ 今日已公布
- 周四 12-17 08:30　【高】新屋开工　预测 1.254 ｜ 实际 待公布 ｜ 前值 1.309
- 周四 12-17 08:30　【高】建筑许可 Prel　预测 1.31 ｜ 实际 待公布 ｜ 前值 1.295

🔍 重点速览
🔴 **Gamma Regime 切换**: POSITIVE → NEGATIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）


## ISRG---YAHOO

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
ISRG: 今开 413.97 → 收盘 407.17（-1.6%） ｜ 今日高 411.38 ｜ 低 399.25 ｜ 昨收 401.79 → 收盘 407.17（+1.3%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-23，窗口结束前不做对错判定）

Options: P/C成交量 2.34 | OI比 0.65 | ATM IV 53.3% | Skew 8.0pp | Term 0.85 | ExpMove ±2.1%（近端） | Rank 88%
量化视角： IV 历史高位（Rank 88%，期权偏贵）｜期限结构倒挂（Term 0.85，近月 IV 高于远月）｜保护溢价显著（Skew 8.0pp，Put 明显贵于 Call）｜⚠️ 重点观察：存量 Call 重（OI比 0.65）+ 当日成交偏 Put（P/C量 2.34）——结构背离，买/卖方向不可观测——观察点，非方向信号
   ⇒ Put/Call Volume: 2.34×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 0.65×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-18（2D）±2.1% ｜ 12-31（15D）±6.4% ｜ 01-08（23D）±10.9%
   ⇒ IV–VIX Spread: +29.5pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) nan | GEX Change vs 上次快照 nan | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 待盘点 ｜ IV 有效性: VALID 283 / LOW 218 / INVALID 66
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: NO_CROSS
量化视角： 正 Gamma（nan万，无历史分位）｜GEX 变化（nan万）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 412（MaxPain，仅结算参考）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 437.5C — Vol 7 | 最新价 $1.15 | OI 2→31 (ΔOI +29张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增29张（+1450.0% vs前日OI），值得跟踪（方向未知）
12-18 430.0C — Vol 7 | 最新价 $0.46 | OI 231→253 (ΔOI +22张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: LOW | 完整度: HIGH
   ⇒ 净增22张（量数据缺失），以日内换手为主
01-15 400.0P — Vol 129 | 最新价 $16.19 | OI 709→726 (ΔOI +17张) | ΔOI/Volume 13.2% | Magnitude: LOW | 完整度: HIGH
   ⇒ 净增仓仅占量13.2%，以日内换手为主
01-15 415.0C — Vol 3 | 最新价 $14.57 | OI 98→111 (ΔOI +13张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: LOW | 完整度: HIGH
   ⇒ 净增13张（量数据缺失），以日内换手为主
12-18 440.0C — Vol 4 | 最新价 $0.22 | OI 419→430 (ΔOI +11张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: LOW | 完整度: HIGH
   ⇒ 净增11张（量数据缺失），以日内换手为主
量化视角： 5 个事件合计 ΔOI ≈ 92 张（Put 17 / Call 75），跨 2 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $0M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-18  C -7 / P +1 ｜ Activity LOW ｜ 2D
12-24  C +2 / P +3 ｜ Activity LOW ｜ 8D
12-31  C +0 / P +0 ｜ Activity LOW ｜ 15D
01-08  C +0 / P +0 ｜ Activity LOW ｜ 23D

📆 12-18 Forward Structure
存量OI: C 15.2k / P 9.9k，今日变化ΔOI: C -7 / P +1，平值价格ATM: C $3.67 / P $5.00 ｜ ATM IV 53.3%，净 delta 敞口 -78 shares
Top ΔOI: C 440 -2 ｜ P 410 +2
仓位参考: Max Pain 412 ｜ Call Wall 400（-1.8%，弱）（OI 1.5k） ｜ Put Wall 420（+3.2%，弱）（OI 0.6k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 53.3%｜历史 Rank 88%（近端代理）｜IV/RV 1.80×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 78 股

12-24（Activity LOW）仓位参考: Max Pain 425 ｜ Call Wall 420（+3.2%，弱）（OI 31） ｜ Put Wall 400（-1.8%，弱）（OI 42）

12-31（Activity LOW）仓位参考: Max Pain 430 ｜ Call Wall 440（+8.1%，弱）（OI 35） ｜ Put Wall 400（-1.8%）（OI 0.3k）

01-08（Activity LOW）仓位参考: Max Pain 410 ｜ Call Wall 410（+0.7%，弱）（OI 50） ｜ Put Wall 400（-1.8%，弱）（OI 6）

📅 事件差分（观察，非因果）: 12-18（2D）ATM IV 53.3% vs 12-24 47.6%（差 +5.7pp）——覆盖 零售销售 MoM、新屋开工、建筑许可 Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location ? | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 3 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-16/ISRG_evening.json