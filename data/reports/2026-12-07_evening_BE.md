# 期权晚报 2026-12-07（快照 16:40 ET）

📊 市场环境

SPY $721.14 ｜ QQQ $644.16
VIX 23.26 ↑7.3%（5D +5.9%） ｜ Vol Regime: ELEVATED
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
🟡 **事件差分**: 12-11 ATM IV 125.0% vs 12-18 110.9%（差 +14.2pp）
   ⇒ 覆盖事件的期限隐含波动相对相邻期限偏高（观察，非因果）
🟡 **近现价集中开仓**: 12-18 190P ΔOI +236（距现价 -2.7%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## BE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
BE: 今开 201.49 → 收盘 195.27（-3.1%） ｜ 今日高 202.00 ｜ 低 189.64 ｜ 昨收 215.51 → 收盘 195.27（-9.4%）
Target 等待验证: 3D 收盘涨跌 <= -0.02（3D） — PENDING（评估日 ≈ 2026-12-10，窗口结束前不做对错判定）

Options: P/C成交量 0.73 | OI比 0.81 | ATM IV 125.0% | Skew 10.2pp | Term 0.77 | ExpMove ±10.4%（近端） | Rank 79%
量化视角： IV 历史高位（Rank 79%，期权偏贵）｜期限结构倒挂（Term 0.77，近月 IV 高于远月）｜保护溢价显著（Skew 10.2pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.81）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.73×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.81×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-11（4D）±10.4% ｜ 12-18（11D）±15.8% ｜ 12-24（17D）±18.0% ｜ 12-31（24D）±20.3%
   ⇒ IV–VIX Spread: +101.8pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -1,887,447 | GEX Change vs 上次快照 -209,491 | Flip: Primary Flip: 200.72（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 639 / LOW 124 / INVALID 215
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 200.72（全链重定价，覆盖 100%）
Call Wall 200（弱结构｜现价低于该位 2.4%）
最近结构参考: Call Wall 200（现价低于该位 2.4%）
量化视角： 负 Gamma（189万，无历史分位）｜负 Gamma 加深（21万）｜现价位于 Flip 下方 2.72%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 205（MaxPain，仅结算参考） / 200（Call Wall，弱结构）。
• Gamma 区域：切换参考 201（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 150.0C — Vol 5 | 最新价 $44.61 | OI 56→1355 (ΔOI +1299张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1299张（+2319.6% vs前日OI），连续性待观察（方向未知）
12-18 170.0P — Vol 231 | 最新价 $5.16 | OI 3671→4695 (ΔOI +1024张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1024张（+27.9% vs前日OI），连续性待观察（方向未知）
12-11 118.0P — Vol 1,000（Yahoo补） | 最新价 $0.04 | OI 2→1002 (ΔOI +1000张) | ΔOI/Volume 100.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1000张（+50000.0% vs前日OI），连续性待观察（方向未知）
12-11 227.5P — Vol 765（Yahoo补） | 最新价 $18.40 | OI 21→740 (ΔOI +719张) | ΔOI/Volume 94.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增719张（+3423.8% vs前日OI），连续性待观察（方向未知）
12-11 237.5C — Vol 566 | 最新价 $0.74 | OI 49→728 (ΔOI +679张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增679张（+1385.7% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 4,721 张（Put 2,743 / Call 1,978），跨 2 个期限｜有实质成本保护 2 档（权利金 >$1，买/卖方向不可观测）｜远端彩票/名义（3 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-11  C +6.5k / P +5.7k ｜ Activity HIGH ｜ 4D
12-18  C +1.2k / P +2.1k ｜ Activity MEDIUM △ ｜ 11D
12-24  C +0.4k / P -1 ｜ Activity HIGH ｜ 17D
12-31  C +0.2k / P +0.6k ｜ Activity HIGH ｜ 24D

📆 12-11 Forward Structure
存量OI: C 25.7k / P 20.9k，今日变化ΔOI: C +6.5k / P +5.7k，平值价格ATM: C $10.38 / P $10.00 ｜ ATM IV 125.0%，净 delta 敞口 -95k shares
Top ΔOI: C 150 +1,299 ｜ P 227 +719
仓位参考: Max Pain 205 ｜ Call Wall 200（+2.4%，弱）（OI 1.0k） ｜ Put Wall 200（+2.4%，弱）（OI 1.1k）
量化解读： 存量 Call 重｜ATM IV 125.0%｜历史 Rank 79%（近端代理）｜IV/RV 0.92×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 94,652 股

12-18（MEDIUM △）Top ΔOI: 170P +1,024 ｜ 230C +247
12-18（MEDIUM △）仓位参考: Max Pain 200 ｜ Call Wall 200（+2.4%，弱）（OI 5.6k） ｜ Put Wall 200（+2.4%，弱）（OI 7.1k）

📆 12-24 Forward Structure
存量OI: C 7.2k / P 7.9k，今日变化ΔOI: C +0.4k / P -1，平值价格ATM: C $17.72 / P $17.40 ｜ ATM IV 104.1%，净 delta 敞口 9k shares
Top ΔOI: C 250 +228
仓位参考: Max Pain 180 ｜ Call Wall 180（-7.8%，弱）（OI 0.5k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 104.1%｜历史 Rank 79%（近端代理）｜IV/RV 0.77×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 8,504 股

📆 12-31 Forward Structure
存量OI: C 9.7k / P 4.8k，今日变化ΔOI: C +0.2k / P +0.6k，平值价格ATM: C $20.16 / P $19.45 ｜ ATM IV 97.4%，净 delta 敞口 -12k shares
Top ΔOI: P 170 +150 ｜ P 155 +135
仓位参考: Max Pain 190 ｜ Call Wall 200（+2.4%，弱）（OI 0.5k） ｜ Put Wall 180（-7.8%，弱）（OI 0.4k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 97.4%｜历史 Rank 79%（近端代理）｜IV/RV 0.72×（近似）｜净 delta 敞口 负 12,494 股

📅 事件差分（观察，非因果）: 12-11（4D）ATM IV 125.0% vs 12-18 110.9%（差 +14.2pp）——覆盖 成屋销售、美联储利率决议、Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 1（? put_buy_confirmation）
验证状态: N=111 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=111）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-07/BE_evening.json