# 期权晚报 2026-12-17（快照 16:40 ET）

📊 市场环境

SPY $719.14 ｜ QQQ $667.39
VIX 20.38 ↓14.3%（5D -22.3%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 32.0（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-11-23 15:15） —— 已自动降级 ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周四 12-17 08:30　【高】新屋开工　预测 1.254 ｜ 实际 1.191 ｜ 前值 1.282　✅ 今日已公布
- 周四 12-17 08:30　【高】建筑许可 Prel　预测 1.31 ｜ 实际 1.191 ｜ 前值 1.295　✅ 今日已公布

🔍 重点速览
🔴 **Gamma Regime 切换**: NEGATIVE → POSITIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）
🟡 **近现价集中开仓**: 12-24 430C ΔOI +7（距现价 +4.8%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## ISRG---YAHOO

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
ISRG: 今开 408.20 → 收盘 410.22（+0.5%） ｜ 今日高 413.05 ｜ 低 401.96 ｜ 昨收 407.17 → 收盘 410.22（+0.7%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-24，窗口结束前不做对错判定）

Options: P/C成交量 1.93 | OI比 0.65 | ATM IV 51.2% | Skew 23.4pp | Term 0.88 | ExpMove ±1.7%（近端） | Rank 85%
量化视角： IV 历史高位（Rank 85%，期权偏贵）｜期限结构倒挂（Term 0.88，近月 IV 高于远月）｜保护溢价显著（Skew 23.4pp，Put 明显贵于 Call）｜⚠️ 重点观察：存量 Call 重（OI比 0.65）+ 当日成交偏 Put（P/C量 1.93）——结构背离，买/卖方向不可观测——观察点，非方向信号
   ⇒ Put/Call Volume: 1.93×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 0.65×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-18（1D）±1.7% ｜ 12-24（7D）±3.9% ｜ 12-31（14D）±4.4% ｜ 01-08（22D）±6.8%
   ⇒ IV–VIX Spread: +30.8pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) nan | GEX Change vs 上次快照 nan | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 待盘点 ｜ IV 有效性: VALID 263 / LOW 239 / INVALID 65
结构观察区: NO_CROSS
量化视角： 正 Gamma（nan万，无历史分位）｜GEX 变化（nan万）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 410（MaxPain，仅结算参考）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 350.0P — Vol 6 | 最新价 $0.12 | OI 1160→1178 (ΔOI +18张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: LOW | 完整度: HIGH
   ⇒ 净增18张（量数据缺失），以日内换手为主
01-08 330.0P — Vol 44 | 最新价 $0.50 | OI 0→11 (ΔOI +11张) | ΔOI/Volume 25.0% | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增11张（前日OI缺失），值得跟踪（方向未知）
12-24 470.0C — Vol 12 | 最新价 $0.18 | OI 22→30 (ΔOI +8张) | ΔOI/Volume 66.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8张（+36.4% vs前日OI），连续性待观察（方向未知）
12-24 430.0C — Vol 10 | 最新价 $1.45 | OI 19→26 (ΔOI +7张) | ΔOI/Volume 70.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7张（+36.8% vs前日OI），连续性待观察（方向未知）
12-18 447.5C — Vol 1 | 最新价 $0.20 | OI 0→3 (ΔOI +3张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: LOW | 完整度: HIGH
   ⇒ 净增3张（量数据缺失），以日内换手为主
量化视角： 5 个事件合计 ΔOI ≈ 47 张（Put 29 / Call 18），跨 3 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-18  C -50 / P -48 ｜ Activity MEDIUM △ ｜ 1D
12-24  C +15 / P +0 ｜ Activity LOW ｜ 7D
12-31  C -4 / P +0 ｜ Activity LOW ｜ 14D
01-08  C +0 / P +11 ｜ Activity MEDIUM △ ｜ 22D

📆 12-18 Forward Structure
存量OI: C 15.1k / P 9.8k，今日变化ΔOI: C -50 / P -48，平值价格ATM: C $3.50 / P $3.30 ｜ ATM IV 51.2%，净 delta 敞口 7k shares
Top ΔOI: P 440 -66 ｜ C 435 -22 ｜ C 445 -19
仓位参考: Max Pain 410 ｜ Call Wall 400（-2.5%，弱）（OI 1.5k） ｜ Put Wall 420（+2.4%，弱）（OI 0.6k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 51.2%｜历史 Rank 85%（近端代理）｜IV/RV 1.68×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 6,561 股

12-24（Activity LOW）仓位参考: Max Pain 425 ｜ Call Wall 450（+9.7%，弱）（OI 67） ｜ Put Wall 400（-2.5%，弱）（OI 42）

12-31（Activity LOW）仓位参考: Max Pain 430 ｜ Call Wall 450（+9.7%，弱）（OI 66） ｜ Put Wall 400（-2.5%）（OI 0.3k）

01-08（MEDIUM △）仓位参考: Max Pain 410 ｜ Call Wall 410（-0.1%，弱）（OI 50） ｜ Put Wall 400（-2.5%，弱）（OI 6）

📅 事件差分（观察，非因果）: 12-18（1D）ATM IV 51.2% vs 12-24 45.2%（差 +6.0pp）——覆盖 新屋开工、建筑许可 Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime RANGE | Location ? | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-17/ISRG_evening.json