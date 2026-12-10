# 期权晨报 2026-12-10（快照 10:20 ET）

📊 市场环境

SPY $702.34 ｜ QQQ $632.60
VIX 21.64 ↑4.4%（5D +17.2%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 24.1（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-11-23 15:15） —— 已自动降级 ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周四 12-10 08:30　【高】Core Inflation Rate MoM　预测 0.2 ｜ 实际 0.2 ｜ 前值 0.3　✅ 今日已公布
- 周四 12-10 08:30　【高】Core Inflation Rate YoY　预测 2.9 ｜ 实际 2.9 ｜ 前值 2.6　✅ 今日已公布
- 周四 12-10 08:30　【高】Inflation Rate MoM　预测 -0.1 ｜ 实际 -0.1 ｜ 前值 0.4　✅ 今日已公布
- 周四 12-10 08:30　【高】Inflation Rate YoY　预测 3.7 ｜ 实际 3.7 ｜ 前值 3.7　✅ 今日已公布

🔍 重点速览
🔴 **Gamma Regime 切换**: POSITIVE → NEGATIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）
🟡 **事件差分**: 12-11 ATM IV 52.3% vs 12-18 39.9%（差 +12.4pp）
   ⇒ 覆盖事件的期限隐含波动相对相邻期限偏高（观察，非因果）
🟡 **近现价集中开仓**: 12-11 410P ΔOI +4（距现价 +1.9%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## ISRG---YAHOO

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
ISRG  昨收 412.63 → 今开 406.49（-1.5%） | 较昨收变动（含盘初走势） ｜ 今日高 409.62 ｜ 低 401.34

Options: P/C成交量 1.42 | OI比 0.65 | ATM IV 52.3% | Skew -0.6pp | Term 0.69 | ExpMove ±2.0%（近端） | Rank 88%
量化视角： IV 历史高位（Rank 88%，期权偏贵）｜期限结构倒挂（Term 0.69，近月 IV 高于远月）｜Put 保护异常便宜（Skew -0.6pp，Put IV < Call IV）｜⚠️ 重点观察：存量 Call 重（OI比 0.65）+ 当日成交偏 Put（P/C量 1.42）——结构背离，买/卖方向不可观测——观察点，非方向信号
   ⇒ Put/Call Volume: 1.42×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 0.65×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-11（1D）±2.0% ｜ 12-31（21D）±9.7%
   ⇒ IV–VIX Spread: +30.7pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -1,483,112 | GEX Change vs 上次快照 -1,858,674 | Flip: Primary Flip: 412.43（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 95%（带内） ｜ IV 有效性: VALID 301 / LOW 200 / INVALID 67
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 412.43（全链重定价，覆盖 95%）
最近结构参考: Flip 412（现价低于该位 2.5%）
量化视角： 负 Gamma（148万，无历史分位）｜由正转负（186万）｜现价位于 Flip 下方 2.48%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 420（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 412（全链重定价，覆盖 95%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 425.0C — Vol 111 | 最新价 $4.57 | OI 119→191 (ΔOI +72张) | ΔOI/Volume 64.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增72张（+60.5% vs前日OI），连续性待观察（方向未知）
12-18 455.0C — Vol 74 | 最新价 $1.23 | OI 293→335 (ΔOI +42张) | ΔOI/Volume 56.8% | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增42张（+14.3% vs前日OI），值得跟踪（方向未知）
12-18 375.0P — Vol 29 | 最新价 $0.85 | OI 74→95 (ΔOI +21张) | ΔOI/Volume 72.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增21张（+28.4% vs前日OI），连续性待观察（方向未知）
12-11 422.5C — Vol 40 | 最新价 $2.45 | OI 137→155 (ΔOI +18张) | ΔOI/Volume 45.0% | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增18张（+13.1% vs前日OI），值得跟踪（方向未知）
12-18 500.0C — Vol 15 | 最新价 $0.27 | OI 1263→1268 (ΔOI +5张) | ΔOI/Volume 33.3% | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增5张（+0.4% vs前日OI），值得跟踪（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 158 张（Put 21 / Call 137），跨 2 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-11  C +19 / P +4 ｜ Activity LOW ｜ 1D
12-18  C +0.1k / P +21 ｜ Activity LOW ｜ 8D
12-24  C +0 / P +0 ｜ Activity LOW ｜ 14D
12-31  C +0 / P -1 ｜ Activity LOW ｜ 21D

📆 12-11 Forward Structure
存量OI: C 1.7k / P 1.1k，今日变化ΔOI: C +19 / P +4，平值价格ATM: C $6.00 / P $1.92 ｜ ATM IV 52.3%，净 delta 敞口 -220 shares
Top ΔOI: C 422 +18 ｜ P 410 +4 ｜ C 417 +1
仓位参考: Max Pain 420 ｜ Call Wall 422.5（+5.0%，弱）（OI 0.2k） ｜ Put Wall 400（-0.5%，弱）（OI 0.1k）
量化解读： 存量 Call 重｜ATM IV 52.3%｜历史 Rank 88%（近端代理）｜IV/RV 1.62×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 220 股

12-18（Activity LOW）仓位参考: Max Pain 415 ｜ Call Wall 400（-0.5%，弱）（OI 1.5k） ｜ Put Wall 420（+4.4%，弱）（OI 0.6k）

12-24（Activity LOW）仓位参考: Max Pain 430 ｜ Call Wall 420（+4.4%，弱）（OI 31） ｜ Put Wall 400（-0.5%，弱）（OI 42）

12-31（Activity LOW）仓位参考: Max Pain 425 ｜ Call Wall 440（+9.4%，弱）（OI 35） ｜ Put Wall 400（-0.5%）（OI 0.3k）

📅 事件差分（观察，非因果）: 12-11（1D）ATM IV 52.3% vs 12-18 39.9%（差 +12.4pp）——覆盖 Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 1（? put_buy_confirmation）
验证状态: N=118 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=118）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-10/ISRG_morning.json