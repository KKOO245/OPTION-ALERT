# 期权晨报 2026-12-08（快照 10:20 ET）

📊 市场环境

SPY $723.15 ｜ QQQ $649.73
VIX 22.74 ↓2.2%（5D +18.1%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 30.7（fear）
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
🔴 **事件差分**: 12-11（3D）ATM IV 133.3% vs 12-18 113.6%（差 +19.7pp），覆盖 成屋销售、美联储利率决议、Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）


## BE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
BE  昨收 195.27 → 今开 196.96（+0.9%） | 较昨收变动（含盘初走势） ｜ 今日高 197.50 ｜ 低 185.50

Options: P/C成交量 0.70 | OI比 0.84 | ATM IV 133.3% | Skew 10.8pp | Term 0.71 | ExpMove ±10.0%（近端） | Rank 84%
量化视角： IV 历史高位（Rank 84%，期权偏贵）｜期限结构倒挂（Term 0.71，近月 IV 高于远月）｜保护溢价显著（Skew 10.8pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.84）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.70×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.84×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-11（3D）±10.0% ｜ 12-18（10D）±14.6% ｜ 12-24（16D）±17.0% ｜ 12-31（23D）±20.8%
   ⇒ IV–VIX Spread: +110.6pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -4,196,435 | GEX Change vs 上次快照 -1,870,525 | Flip: Primary Flip: 198.06（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 605 / LOW 139 / INVALID 234
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 198.06（全链重定价，覆盖 100%）
Call Wall 200（弱结构｜现价低于该位 6.3%）
最近结构参考: Flip 198（现价低于该位 5.4%）
量化视角： 负 Gamma（420万，无历史分位）｜负 Gamma 加深（187万）｜现价位于 Flip 下方 5.39%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 200（MaxPain，仅结算参考） / 200（Call Wall，弱结构）。
• Gamma 区域：切换参考 198（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 200.0P — Vol 2,206 | 最新价 $12.65 | OI 1061→1622 (ΔOI +561张) | ΔOI/Volume 25.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增561张（+52.9% vs前日OI），连续性待观察（方向未知）
12-11 200.0C — Vol 2,497 | 最新价 $8.10 | OI 1002→1476 (ΔOI +474张) | ΔOI/Volume 19.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增474张（+47.3% vs前日OI），连续性待观察（方向未知）
12-11 212.5C — Vol 724 | 最新价 $4.15 | OI 139→610 (ΔOI +471张) | ΔOI/Volume 65.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增471张（+338.9% vs前日OI），连续性待观察（方向未知）
12-11 177.5P — Vol 604 | 最新价 $3.66 | OI 502→919 (ΔOI +417张) | ΔOI/Volume 69.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增417张（+83.1% vs前日OI），连续性待观察（方向未知）
12-11 220.0C — Vol 1,229 | 最新价 $2.46 | OI 743→1158 (ΔOI +415张) | ΔOI/Volume 33.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增415张（+55.9% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 2,338 张（Put 978 / Call 1,360），跨 1 个期限｜有实质成本保护 2 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-11  C +4.4k / P +4.2k ｜ Activity HIGH ｜ 3D
12-18  C +2.0k / P -2.8k ｜ Activity HIGH ｜ 10D
12-24  C +0.2k / P -0.7k ｜ Activity MEDIUM △ ｜ 16D
12-31  C -40 / P +0.5k ｜ Activity MEDIUM △ ｜ 23D

📆 12-11 Forward Structure
存量OI: C 30.1k / P 25.1k，今日变化ΔOI: C +4.4k / P +4.2k，平值价格ATM: C $9.20 / P $9.55 ｜ ATM IV 133.3%，净 delta 敞口 -14k shares
Top ΔOI: P 200 +561 ｜ C 200 +474 ｜ C 212 +471
仓位参考: Max Pain 200 ｜ Call Wall 200（+6.7%，弱）（OI 1.5k） ｜ Put Wall 175（-6.6%，弱）（OI 2.1k）
量化解读： 存量 Call 重｜ATM IV 133.3%｜历史 Rank 84%（近端代理）｜IV/RV 0.98×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 13,581 股

📆 12-18 Forward Structure
存量OI: C 78.8k / P 88.5k，今日变化ΔOI: C +2.0k / P -2.8k，平值价格ATM: C $15.00 / P $12.40 ｜ ATM IV 113.6%，净 delta 敞口 194k shares
Top ΔOI: P 175 -2,540 ｜ P 195 -369 ｜ C 195 +364
仓位参考: Max Pain 200 ｜ Call Wall 200（+6.7%，弱）（OI 5.8k） ｜ Put Wall 200（+6.7%，弱）（OI 7.0k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 113.6%｜历史 Rank 84%（近端代理）｜IV/RV 0.83×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 194,260 股

12-24（MEDIUM △）Top ΔOI: 160P -346 ｜ 170P -140
12-24（MEDIUM △）仓位参考: Max Pain 180 ｜ Call Wall 180（-3.9%，弱）（OI 0.5k） ｜ Put Wall 170（-9.3%，弱）（OI 0.6k）

12-31（MEDIUM △）Top ΔOI: 175P +280 ｜ 200P +69
12-31（MEDIUM △）仓位参考: Max Pain 190 ｜ Call Wall 200（+6.7%，弱）（OI 0.5k） ｜ Put Wall 175（-6.6%，弱）（OI 0.5k）

📅 事件差分（观察，非因果）: 12-11（3D）ATM IV 133.3% vs 12-18 113.6%（差 +19.7pp）——覆盖 成屋销售、美联储利率决议、Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 1（? put_buy_confirmation）
验证状态: N=114 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=114）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-08/BE_morning.json