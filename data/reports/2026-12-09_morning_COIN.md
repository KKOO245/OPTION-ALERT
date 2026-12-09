# 期权晨报 2026-12-09（快照 10:20 ET）

📊 市场环境

SPY $724.34 ｜ QQQ $653.69
VIX 20.83 ↓4.6%（5D +13.3%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 28.8（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-09 12:34） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-09 10:00　【高】成屋销售　预测 3.65 ｜ 实际 3.49 ｜ 前值 3.72　✅ 今日已公布
- 周三 12-09 14:00　【高】美联储利率决议　预测 4.25 ｜ 实际 4.25 ｜ 前值 4　✅ 今日已公布
- 周四 12-10 08:30　【高】Core Inflation Rate MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周四 12-10 08:30　【高】Core Inflation Rate YoY　预测 2.9 ｜ 实际 待公布 ｜ 前值 2.6
- 周四 12-10 08:30　【高】Inflation Rate MoM　预测 -0.1 ｜ 实际 待公布 ｜ 前值 0.4
- 周四 12-10 08:30　【高】Inflation Rate YoY　预测 3.7 ｜ 实际 待公布 ｜ 前值 3.7

🔍 重点速览
🟡 **事件差分**: 12-11 ATM IV 102.7% vs 12-18 88.8%（差 +13.9pp）
   ⇒ 覆盖事件的期限隐含波动相对相邻期限偏高（观察，非因果）
🟡 **近现价集中开仓**: 12-11 101P ΔOI -2,429（距现价 +2.7%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## COIN---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
COIN  昨收 98.67 → 今开 103.46（+4.9%） | 较昨收变动（含盘初走势） ｜ 今日高 111.72 ｜ 低 103.46

Options: P/C成交量 0.90 | OI比 0.78 | ATM IV 102.7% | Skew 3.8pp | Term 0.79 | ExpMove ±7.3%（近端） | Rank 87%
量化视角： IV 历史高位（Rank 87%，期权偏贵）｜期限结构倒挂（Term 0.79，近月 IV 高于远月）｜保护溢价中性（Skew 3.8pp）｜存量 Call 偏重（OI比 0.78）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.90×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.78×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-11（2D）±7.3% ｜ 12-18（9D）±11.9% ｜ 12-24（15D）±13.6% ｜ 12-31（22D）±16.1%
   ⇒ IV–VIX Spread: +81.9pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 11,363,201 | GEX Change vs 上次快照 1,250,872 | Flip: Primary Flip: 93.51（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 442 / LOW 247 / INVALID 301
结构观察区: Primary Flip 93.51（全链重定价，覆盖 100%）
最近结构参考: Flip 94（现价高于该位 5.2%）
量化视角： 正 Gamma（1136万，无历史分位）｜正 Gamma 增强（+125万）｜现价位于 Flip 上方 5.21%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 95（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 94（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 65.0P — Vol 184 | 最新价 $0.03 | OI 2790→5439 (ΔOI +2649张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2649张（+95.0% vs前日OI），连续性待观察（方向未知）
12-11 110.0C — Vol 1,432 | 最新价 $0.52 | OI 1913→2815 (ΔOI +902张) | ΔOI/Volume 63.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增902张（+47.1% vs前日OI），连续性待观察（方向未知）
12-11 105.0C — Vol 2,311 | 最新价 $1.36 | OI 1813→2484 (ΔOI +671张) | ΔOI/Volume 29.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增671张（+37.0% vs前日OI），连续性待观察（方向未知）
12-11 115.0C — Vol 690 | 最新价 $0.22 | OI 587→1214 (ΔOI +627张) | ΔOI/Volume 90.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增627张（+106.8% vs前日OI），连续性待观察（方向未知）
12-11 91.0P — Vol 831 | 最新价 $1.02 | OI 1105→1726 (ΔOI +621张) | ΔOI/Volume 74.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增621张（+56.2% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 5,470 张（Put 3,270 / Call 2,200），跨 1 个期限｜有实质成本保护 1 档（权利金 >$1，买/卖方向不可观测）｜远端彩票/名义（1 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-11  C +8.2k / P +3.0k ｜ Activity HIGH ｜ 2D
12-18  C -5.6k / P -3.8k ｜ Activity HIGH ｜ 9D
12-24  C +0.8k / P +0.3k ｜ Activity HIGH ｜ 15D
12-31  C +0.6k / P -0.2k ｜ Activity HIGH ｜ 22D

📆 12-11 Forward Structure
存量OI: C 71.6k / P 56.0k，今日变化ΔOI: C +8.2k / P +3.0k，平值价格ATM: C $3.85 / P $3.30 ｜ ATM IV 102.7%，净 delta 敞口 394k shares
Top ΔOI: P 101 -2,429 ｜ P 87 -1,364
仓位参考: Max Pain 95 ｜ Call Wall 100（+1.6%，弱）（OI 8.2k） ｜ Put Wall 89（-9.5%，弱）（OI 5.5k）
量化解读： 存量 Call 重｜ATM IV 102.7%｜历史 Rank 87%（近端代理）｜IV/RV 1.42×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 394,360 股

📆 12-18 Forward Structure
存量OI: C 145.1k / P 64.6k，今日变化ΔOI: C -5.6k / P -3.8k，平值价格ATM: C $6.47 / P $5.20 ｜ ATM IV 88.8%，净 delta 敞口 547k shares
Top ΔOI: C 140 -6,575 ｜ P 150 -1,172
仓位参考: Max Pain 119 ｜ Call Wall 100（+1.6%，弱）（OI 3.4k） ｜ Put Wall 100（+1.6%，弱）（OI 2.8k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 88.8%｜历史 Rank 87%（近端代理）｜IV/RV 1.22×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 546,508 股

📆 12-24 Forward Structure
存量OI: C 9.0k / P 6.9k，今日变化ΔOI: C +0.8k / P +0.3k，平值价格ATM: C $7.20 / P $6.20 ｜ ATM IV 85.0%，净 delta 敞口 16k shares
Top ΔOI: C 95 +109 ｜ P 95 +105
仓位参考: Max Pain 100 ｜ Call Wall 105（+6.7%，弱）（OI 0.7k） ｜ Put Wall 95（-3.4%，弱）（OI 1.1k）
量化解读： 存量 Call 重｜ATM IV 85.0%｜历史 Rank 87%（近端代理）｜IV/RV 1.17×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 16,368 股

📆 12-31 Forward Structure
存量OI: C 7.3k / P 17.6k，今日变化ΔOI: C +0.6k / P -0.2k，平值价格ATM: C $7.20 / P $8.61 ｜ ATM IV 80.4%，净 delta 敞口 1k shares
Top ΔOI: P 90 +273
仓位参考: Max Pain 105 ｜ Call Wall 95（-3.4%，弱）（OI 0.4k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 80.4%｜历史 Rank 87%（近端代理）｜IV/RV 1.11×（近似）｜净 delta 敞口 正 1,080 股

📅 事件差分（观察，非因果）: 12-11（2D）ATM IV 102.7% vs 12-18 88.8%（差 +13.9pp）——覆盖 成屋销售、美联储利率决议、Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime RANGE | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 3 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-09/COIN_morning.json