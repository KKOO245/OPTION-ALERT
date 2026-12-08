# 期权晨报 2026-12-08（快照 10:20 ET）

📊 市场环境

SPY $722.98 ｜ QQQ $646.91
VIX 22.74 ↓2.2%（5D +18.1%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 31.0（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据来源：全部更新自 2026-12-08

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-09 10:00　【高】成屋销售　预测 3.65 ｜ 实际 待公布 ｜ 前值 3.75
- 周三 12-09 14:00　【高】美联储利率决议　预测 4.25 ｜ 实际 待公布
- 周四 12-10 08:30　【高】Core Inflation Rate MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周四 12-10 08:30　【高】Core Inflation Rate YoY　预测 2.9 ｜ 实际 待公布 ｜ 前值 2.6
- 周四 12-10 08:30　【高】Inflation Rate MoM　预测 -0.1 ｜ 实际 待公布 ｜ 前值 0.4
- 周四 12-10 08:30　【高】Inflation Rate YoY　预测 3.7 ｜ 实际 待公布 ｜ 前值 3.7

🔍 重点速览
🔴 **事件差分**: 12-11（3D）ATM IV 137.5% vs 12-18 120.1%（差 +17.3pp），覆盖 成屋销售、美联储利率决议、Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-24 65C ΔOI +1,293（距现价 +2.3%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## MSTR

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
MSTR  昨收 65.07 → 今开 64.87（-0.3%） | 较昨收变动（含盘初走势） ｜ 今日高 66.06 ｜ 低 62.56

Options: P/C成交量 1.07 | OI比 0.79 | ATM IV 137.5% | Skew 13.3pp | Term 0.78 | ExpMove ±10.3%（近端） | Rank 94%
量化视角： IV 历史高位（Rank 94%，期权偏贵）｜期限结构倒挂（Term 0.78，近月 IV 高于远月）｜保护溢价显著（Skew 13.3pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.79）——观察点，非方向信号
   ⇒ Put/Call Volume: 1.07×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.79×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-11（3D）±10.3% ｜ 12-18（10D）±15.8% ｜ 12-24（16D）±20.1% ｜ 12-31（23D）±21.6%
   ⇒ IV–VIX Spread: +114.7pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -13,191,572 | GEX Change vs 上次快照 -4,527,530 | Flip: Primary Flip: 65.82（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 508 / LOW 234 / INVALID 378
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 65.82（全链重定价，覆盖 100%）
最近结构参考: Flip 66（现价低于该位 3.5%）
量化视角： 负 Gamma（1319万，无历史分位）｜负 Gamma 加深（453万）｜现价位于 Flip 下方 3.52%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 69（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 66（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 15.0P — Vol 5,138 | 最新价 $0.05 | OI 10399→14215 (ΔOI +3816张) | ΔOI/Volume 74.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3816张（+36.7% vs前日OI），连续性待观察（方向未知）
12-11 30.0P — Vol 4,146 | 最新价 $0.04 | OI 9975→13218 (ΔOI +3243张) | ΔOI/Volume 78.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3243张（+32.5% vs前日OI），连续性待观察（方向未知）
12-24 66.0C — Vol 2,487 | 最新价 $6.20 | OI 0→2474 (ΔOI +2474张) | ΔOI/Volume 99.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2474张（前日OI缺失），连续性待观察（方向未知）
12-11 75.0C — Vol 6,925 | 最新价 $0.87 | OI 30672→32698 (ΔOI +2026张) | ΔOI/Volume 29.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2026张（+6.6% vs前日OI），连续性待观察（方向未知）
12-11 70.0C — Vol 10,249 | 最新价 $1.91 | OI 16580→18404 (ΔOI +1824张) | ΔOI/Volume 17.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1824张（+11.0% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 13,383 张（Put 7,059 / Call 6,324），跨 3 个期限｜远端彩票/名义（2 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-11  C +16.3k / P +8.9k ｜ Activity HIGH ｜ 3D
12-18  C +3.4k / P +4.5k ｜ Activity HIGH ｜ 10D
12-24  C +5.0k / P +3.5k ｜ Activity HIGH ｜ 16D
12-31  C +1.1k / P +0.2k ｜ Activity MEDIUM △ ｜ 23D

📆 12-11 Forward Structure
存量OI: C 252.8k / P 199.9k，今日变化ΔOI: C +16.3k / P +8.9k，平值价格ATM: C $3.10 / P $3.45 ｜ ATM IV 137.5%，净 delta 敞口 381k shares
Top ΔOI: C 75 +2,026 ｜ C 70 +1,824
仓位参考: Max Pain 69 ｜ Call Wall 69（+8.6%，弱）（OI 24.5k） ｜ Put Wall 60（-5.5%，弱）（OI 16.9k）
量化解读： 存量 Call 重｜ATM IV 137.5%｜历史 Rank 94%（近端代理）｜IV/RV 1.41×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 380,991 股

📆 12-18 Forward Structure
存量OI: C 298.1k / P 250.1k，今日变化ΔOI: C +3.4k / P +4.5k，平值价格ATM: C $4.85 / P $5.20 ｜ ATM IV 120.1%，净 delta 敞口 466k shares
Top ΔOI: P 120 -1,533
仓位参考: Max Pain 88 ｜ Put Wall 60（-5.5%，弱）（OI 10.5k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 120.1%｜历史 Rank 94%（近端代理）｜IV/RV 1.23×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 465,530 股

📆 12-24 Forward Structure
存量OI: C 20.2k / P 36.8k，今日变化ΔOI: C +5.0k / P +3.5k，平值价格ATM: C $6.70 / P $6.05 ｜ ATM IV 114.6%，净 delta 敞口 142k shares
Top ΔOI: C 66 +2,474 ｜ C 65 +1,293 ｜ P 65 +1,276
仓位参考: Max Pain 80 ｜ Call Wall 66（+3.9%，弱）（OI 2.5k） ｜ Put Wall 60（-5.5%，弱）（OI 4.0k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 114.6%｜历史 Rank 94%（近端代理）｜IV/RV 1.17×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 141,933 股

12-31（MEDIUM △）Top ΔOI: 50P -1,702 ｜ 40P +931
12-31（MEDIUM △）仓位参考: Max Pain 90

📅 事件差分（观察，非因果）: 12-11（3D）ATM IV 137.5% vs 12-18 120.1%（差 +17.3pp）——覆盖 成屋销售、美联储利率决议、Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 1（? put_buy_confirmation）
验证状态: N=114 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=114）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-08/MSTR_morning.json