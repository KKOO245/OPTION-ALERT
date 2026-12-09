# 期权晨报 2026-12-09（快照 10:20 ET）

📊 市场环境

SPY $724.34 ｜ QQQ $653.69
VIX 20.83 ↓4.6%（5D +13.3%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 28.8（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-09 12:33） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-09 10:00　【高】成屋销售　预测 3.65 ｜ 实际 3.49 ｜ 前值 3.72　✅ 今日已公布
- 周三 12-09 14:00　【高】美联储利率决议　预测 4.25 ｜ 实际 4.25 ｜ 前值 4　✅ 今日已公布
- 周四 12-10 08:30　【高】Core Inflation Rate MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周四 12-10 08:30　【高】Core Inflation Rate YoY　预测 2.9 ｜ 实际 待公布 ｜ 前值 2.6
- 周四 12-10 08:30　【高】Inflation Rate MoM　预测 -0.1 ｜ 实际 待公布 ｜ 前值 0.4
- 周四 12-10 08:30　【高】Inflation Rate YoY　预测 3.7 ｜ 实际 待公布 ｜ 前值 3.7

🔍 重点速览
🔴 **事件差分**: 12-11（2D）ATM IV 88.9% vs 12-18 73.7%（差 +15.2pp），覆盖 成屋销售、美联储利率决议、Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-11 130P ΔOI +801（距现价 -0.7%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SOXX---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SOXX  昨收 130.95 → 今开 130.21（-0.6%） | 较昨收变动（含盘初走势） ｜ 今日高 134.86 ｜ 低 130.21

Options: P/C成交量 0.42 | OI比 1.59 | ATM IV 88.9% | Skew 9.7pp | Term 0.66 | ExpMove ±6.6%（近端） | Rank 99%
量化视角： IV 历史高位（Rank 99%，期权偏贵）｜期限结构倒挂（Term 0.66，近月 IV 高于远月）｜保护溢价显著（Skew 9.7pp，Put 明显贵于 Call）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.42×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 1.59×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 12-11（2D）±6.6% ｜ 12-18（9D）±9.6% ｜ 12-24（15D）±11.0% ｜ 12-31（22D）±13.1%
   ⇒ IV–VIX Spread: +68.1pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -26,616,278 | GEX Change vs 上次快照 149,088 | Flip: Primary Flip: 137.97（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 620 / LOW 392 / INVALID 492
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 137.97（全链重定价，覆盖 100%）
最近结构参考: Flip 138（现价低于该位 5.1%）
量化视角： 负 Gamma（2662万，无历史分位）｜负 Gamma 缓解（+15万）｜现价位于 Flip 下方 5.12%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 137（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 138（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 126.0P — Vol 500 | 最新价 $4.40 | OI 704→1616 (ΔOI +912张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增912张（+129.6% vs前日OI），连续性待观察（方向未知）
12-11 124.0C — Vol 21 | 最新价 $8.10 | OI 8→849 (ΔOI +841张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增841张（+10512.5% vs前日OI），连续性待观察（方向未知）
12-11 130.0P — Vol 1,292 | 最新价 $3.67 | OI 1110→1911 (ΔOI +801张) | ΔOI/Volume 62.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增801张（+72.2% vs前日OI），连续性待观察（方向未知）
12-18 145.0C — Vol 166 | 最新价 $1.40 | OI 59065→59824 (ΔOI +759张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增759张（+1.3% vs前日OI），值得跟踪（方向未知）
12-11 132.0P — Vol 21 | 最新价 $4.62 | OI 32→598 (ΔOI +566张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增566张（+1768.8% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 3,879 张（Put 2,279 / Call 1,600），跨 2 个期限｜近端保护（3 档，距现价 ≤5%，权利金合计约 $1M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-11  C +2.9k / P +1.7k ｜ Activity HIGH ｜ 2D
12-18  C -4.5k / P -5.6k ｜ Activity HIGH ｜ 9D
12-24  C +0.1k / P +0.1k ｜ Activity MEDIUM △ ｜ 15D
12-31  C +0.5k / P +73 ｜ Activity MEDIUM △ ｜ 22D

📆 12-11 Forward Structure
存量OI: C 19.0k / P 30.1k，今日变化ΔOI: C +2.9k / P +1.7k，平值价格ATM: C $4.50 / P $4.10 ｜ ATM IV 88.9%，净 delta 敞口 89k shares
Top ΔOI: C 124 +841 ｜ P 130 +801 ｜ P 132 +566
仓位参考: Max Pain 137 ｜ Call Wall 135（+3.1%，弱）（OI 2.5k） ｜ Put Wall 134（+2.4%，弱）（OI 2.3k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 88.9%｜历史 Rank 99%（近端代理）｜IV/RV 1.08×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 89,420 股

📆 12-18 Forward Structure
存量OI: C 302.0k / P 197.4k，今日变化ΔOI: C -4.5k / P -5.6k，平值价格ATM: C $6.40 / P $6.14 ｜ ATM IV 73.7%，净 delta 敞口 314k shares
Top ΔOI: P 125 -4,598 ｜ C 155 -3,473 ｜ P 130 -1,716
仓位参考: Max Pain 145 ｜ Put Wall 125（-4.5%，弱）（OI 19.7k）
量化解读： 存量 Call 重｜ATM IV 73.7%｜历史 Rank 99%（近端代理）｜IV/RV 0.90×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 314,304 股

12-24（MEDIUM △）Top ΔOI: 135P -399 ｜ 131P +233
12-24（MEDIUM △）仓位参考: Max Pain 131 ｜ Call Wall 131（+0.1%）（OI 10.0k）

12-31（MEDIUM △）Top ΔOI: 126P +181 ｜ 135P -143
12-31（MEDIUM △）仓位参考: Max Pain 140 ｜ Put Wall 135（+3.1%）（OI 15.4k）

📅 事件差分（观察，非因果）: 12-11（2D）ATM IV 88.9% vs 12-18 73.7%（差 +15.2pp）——覆盖 成屋销售、美联储利率决议、Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 1（? put_buy_confirmation）
验证状态: N=118 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=118）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-09/SOXX_morning.json