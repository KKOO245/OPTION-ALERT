# 期权晚报 2026-12-10（快照 16:40 ET）

📊 市场环境

SPY $703.50 ｜ QQQ $632.60
VIX 26.23 ↑26.5%（5D +42.1%） ｜ Vol Regime: STRESS
CNN 恐惧贪婪 24.1（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-10 21:40） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周四 12-10 08:30　【高】Core Inflation Rate MoM　预测 0.2 ｜ 实际 0.2 ｜ 前值 0.3　✅ 今日已公布
- 周四 12-10 08:30　【高】Core Inflation Rate YoY　预测 2.9 ｜ 实际 2.9 ｜ 前值 2.6　✅ 今日已公布
- 周四 12-10 08:30　【高】Inflation Rate MoM　预测 -0.1 ｜ 实际 -0.1 ｜ 前值 0.4　✅ 今日已公布
- 周四 12-10 08:30　【高】Inflation Rate YoY　预测 3.7 ｜ 实际 3.7 ｜ 前值 3.7　✅ 今日已公布

🔍 重点速览
🔴 **事件差分**: 12-11（1D）ATM IV 62.6% vs 12-14 47.4%（差 +15.2pp），覆盖 Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🔴 **Vol Regime 升档**: ELEVATED → STRESS（vol_regime_v1）
   ⇒ 波动环境升档仅作环境标签，不判方向、不参与 Gate
🟡 **近现价集中开仓**: 12-11 357P ΔOI +3,777（距现价 +2.8%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## TSLA---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
TSLA: 今开 349.35 → 收盘 347.87（-0.4%） ｜ 今日高 362.45 ｜ 低 345.75 ｜ 昨收 349.02 → 收盘 347.87（-0.3%）
Target 等待验证: 3D 收盘涨跌 <= -0.02（3D） — PENDING（评估日 ≈ 2026-12-15，窗口结束前不做对错判定）

Options: P/C成交量 0.69 | OI比 1.52 | ATM IV 62.6% | Skew 5.1pp | Term 0.96 | ExpMove ±2.6%（近端） | Rank 73%
量化视角： IV 中性（Rank 73%）｜期限结构正常（Term 0.96）｜保护溢价中性（Skew 5.1pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.69×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 1.52×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 12-11（1D）±2.6% ｜ 12-14（4D）±3.9% ｜ 12-16（6D）±5.4% ｜ 12-18（8D）±6.6%
   ⇒ IV–VIX Spread: +36.4pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -37,204,511 | GEX Change vs 上次快照 -37,583,006 | Flip: Primary Flip: 355.66（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 1107 / LOW 371 / INVALID 1574
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 355.66（全链重定价，覆盖 99%）
最近结构参考: Flip 356（现价低于该位 2.2%）
量化视角： 负 Gamma（3720万，无历史分位）｜由正转负（3758万）｜现价位于 Flip 下方 2.19%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 362（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 356（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 360.0P — Vol 3,633 | 最新价 $13.20 | OI 2398→9837 (ΔOI +7439张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7439张（+310.2% vs前日OI），连续性待观察（方向未知）
12-11 372.5P — Vol 210 | 最新价 $22.50 | OI 752→6141 (ΔOI +5389张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5389张（+716.6% vs前日OI），连续性待观察（方向未知）
12-11 360.0C — Vol 14,630 | 最新价 $2.53 | OI 1210→5213 (ΔOI +4003张) | ΔOI/Volume 27.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4003张（+330.8% vs前日OI），连续性待观察（方向未知）
12-11 357.5C — Vol 10,174 | 最新价 $3.20 | OI 90→3626 (ΔOI +3536张) | ΔOI/Volume 34.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3536张（+3928.9% vs前日OI），连续性待观察（方向未知）
12-11 385.0C — Vol 6,393 | 最新价 $0.24 | OI 1665→4838 (ΔOI +3173张) | ΔOI/Volume 49.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3173张（+190.6% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 23,540 张（Put 12,828 / Call 10,712），跨 1 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $22M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-11  C +28.3k / P +8.4k ｜ Activity HIGH ｜ 1D
12-14  C -4.6k / P +2.4k ｜ Activity HIGH ｜ 4D
12-16  C +3.5k / P +2.2k ｜ Activity HIGH ｜ 6D
12-18  C +13.2k / P -3.0k ｜ Activity MEDIUM △ ｜ 8D

📆 12-11 Forward Structure
存量OI: C 178.7k / P 271.9k，今日变化ΔOI: C +28.3k / P +8.4k，平值价格ATM: C $4.76 / P $4.20 ｜ ATM IV 62.6%，净 delta 敞口 610k shares
Top ΔOI: P 357 +3,777 ｜ C 360 +3,280 ｜ C 370 +3,265
仓位参考: Max Pain 362 ｜ Call Wall 380（+9.2%，弱）（OI 9.2k） ｜ Put Wall 320（-8.0%，弱）（OI 14.4k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 62.6%｜历史 Rank 73%（近端代理）｜IV/RV 0.88×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 610,264 股

📆 12-14 Forward Structure
存量OI: C 31.7k / P 11.5k，今日变化ΔOI: C -4.6k / P +2.4k，平值价格ATM: C $7.15 / P $6.40 ｜ ATM IV 47.4%，净 delta 敞口 50k shares
Top ΔOI: C 390 -9,228 ｜ P 345 +1,307
仓位参考: Max Pain 365 ｜ Put Wall 345（-0.8%）（OI 1.9k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 47.4%｜历史 Rank 73%（近端代理）｜IV/RV 0.67×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 50,071 股

📆 12-16 Forward Structure
存量OI: C 11.6k / P 6.8k，今日变化ΔOI: C +3.5k / P +2.2k，平值价格ATM: C $10.25 / P $8.45 ｜ ATM IV 52.0%，净 delta 敞口 48k shares
仓位参考: Max Pain 375 ｜ Call Wall 365（+4.9%，弱）（OI 0.5k） ｜ Put Wall 340（-2.3%，弱）（OI 0.4k）
量化解读： 存量 Call 重｜ATM IV 52.0%｜历史 Rank 73%（近端代理）｜IV/RV 0.73×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 47,968 股

12-18（MEDIUM △）Top ΔOI: 440P -2,909 ｜ 360C +2,896
12-18（MEDIUM △）仓位参考: Max Pain 355 ｜ Call Wall 360（+3.5%，弱）（OI 10.4k） ｜ Put Wall 350（+0.6%，弱）（OI 14.4k）

📅 事件差分（观察，非因果）: 12-11（1D）ATM IV 62.6% vs 12-14 47.4%（差 +15.2pp）——覆盖 Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 1（? put_buy_confirmation）
验证状态: N=118 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=118）
环境: Vol STRESS（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-10/TSLA_evening.json