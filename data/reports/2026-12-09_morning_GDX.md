# 期权晨报 2026-12-09（快照 10:20 ET）

📊 市场环境

SPY $724.34 ｜ QQQ $653.69
VIX 20.83 ↓4.6%（5D +13.3%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 28.8（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-09 15:11） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-09 10:00　【高】成屋销售　预测 3.65 ｜ 实际 3.49 ｜ 前值 3.72　✅ 今日已公布
- 周三 12-09 14:00　【高】美联储利率决议　预测 4.25 ｜ 实际 4.25 ｜ 前值 4　✅ 今日已公布
- 周四 12-10 08:30　【高】Core Inflation Rate MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周四 12-10 08:30　【高】Core Inflation Rate YoY　预测 2.9 ｜ 实际 待公布 ｜ 前值 2.6
- 周四 12-10 08:30　【高】Inflation Rate MoM　预测 -0.1 ｜ 实际 待公布 ｜ 前值 0.4
- 周四 12-10 08:30　【高】Inflation Rate YoY　预测 3.7 ｜ 实际 待公布 ｜ 前值 3.7

🔍 重点速览
🔴 **事件差分**: 12-11（2D）ATM IV 70.1% vs 12-14 51.7%（差 +18.4pp），覆盖 成屋销售、美联储利率决议、Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-11 78P ΔOI +571（距现价 -4.5%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-14 78P ΔOI +505 占该期限总 OI 21.6%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## GDX---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
GDX  昨收 81.49 → 今开 82.71（+1.5%） | 较昨收变动（含盘初走势） ｜ 今日高 83.73 ｜ 低 82.45

Options: P/C成交量 0.34 | OI比 0.69 | ATM IV 78.0% | Skew -9.9pp | Term 0.59 | ExpMove ±5.6%（近端） | Rank 99%
量化视角： IV 历史高位（Rank 99%，期权偏贵）｜期限结构倒挂（Term 0.59，近月 IV 高于远月）｜Put 保护异常便宜（Skew -9.9pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.69）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.34×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.69×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-11（2D）±5.6% ｜ 12-14（5D）±5.6% ｜ 12-16（7D）±5.6% ｜ 12-18（9D）±6.2%
   ⇒ IV–VIX Spread: +57.2pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 19,631,499 | GEX Change vs 上次快照 4,348,544 | Flip: Primary Flip: 80.79（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 749 / LOW 234 / INVALID 449
结构观察区: Primary Flip 80.79（全链重定价，覆盖 99%）
最近结构参考: Flip 81（现价高于该位 1.1%）
量化视角： 正 Gamma（1963万，无历史分位）｜正 Gamma 增强（+435万）｜现价位于 Flip 上方 1.09%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 82（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 81（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-09 80.0P — Vol 869 | 最新价 $0.35 | OI 231→2887 (ΔOI +2656张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2656张（+1149.8% vs前日OI），连续性待观察（方向未知）
12-09 83.0C — Vol 254 | 最新价 $0.57 | OI 197→2438 (ΔOI +2241张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2241张（+1137.6% vs前日OI），连续性待观察（方向未知）
12-09 84.0C — Vol 1,073 | 最新价 $0.17 | OI 120→1485 (ΔOI +1365张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1365张（+1137.5% vs前日OI），连续性待观察（方向未知）
12-09 90.0C — Vol 15 | 最新价 $0.02 | OI 1452→2785 (ΔOI +1333张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1333张（+91.8% vs前日OI），连续性待观察（方向未知）
12-09 85.0C — Vol 1,004 | 最新价 $0.07 | OI 50→1293 (ΔOI +1243张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1243张（+2486.0% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 8,838 张（Put 2,656 / Call 6,182），跨 1 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 11.7k / P 8.1k，今日成交量: C 2.3k / P 0.8k，平值价格ATM: C $1.18 / P $0.35 ｜ ATM IV 78.0%，预期波动 ±1.9%，Max Pain 82
Top ΔOI: P 80 +2,656 ｜ C 83 +2,241 ｜ C 84 +1,365

📆 Forward Expiration Structure

12-11  C +3.2k / P +2.4k ｜ Activity MEDIUM △ ｜ 2D
12-14  C +0.6k / P +0.6k ｜ Activity HIGH ｜ 5D
12-16  C +0.2k / P +44 ｜ Activity MEDIUM △ ｜ 7D
12-18  C +1.6k / P +5.6k ｜ Activity MEDIUM △ ｜ 9D

📆 12-11 Forward Structure
存量OI: C 86.2k / P 34.4k，今日变化ΔOI: C +3.2k / P +2.4k，平值价格ATM: C $2.76 / P $1.81 ｜ ATM IV 70.1%，净 delta 敞口 68k shares
Top ΔOI: P 76 +1,046 ｜ C 86 +820 ｜ P 78 +571
仓位参考: Max Pain 80 ｜ Call Wall 84（+2.9%，弱）（OI 25.7k） ｜ Put Wall 77（-5.7%，弱）（OI 2.7k）
量化解读： 存量 Call 重｜ATM IV 70.1%｜历史 Rank 99%（近端代理）｜IV/RV 1.37×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 68,124 股

📆 12-14 Forward Structure
存量OI: C 1.0k / P 1.4k，今日变化ΔOI: C +0.6k / P +0.6k，平值价格ATM: C $3.00 / P $1.60 ｜ ATM IV 51.7%，净 delta 敞口 6k shares
Top ΔOI: P 78 +505 ｜ C 84 +265 ｜ C 88 +134
仓位参考: Max Pain 81 ｜ Call Wall 84（+2.9%）（OI 0.3k） ｜ Put Wall 78（-4.5%）（OI 0.6k）
量化解读： 存量 Put 重｜ATM IV 51.7%｜历史 Rank 99%（近端代理）｜IV/RV 1.01×（近似）｜净 delta 敞口 正 6,301 股

12-16（MEDIUM △）Top ΔOI: 87C +50 ｜ 88C +48
12-16（MEDIUM △）仓位参考: Max Pain 79 ｜ Call Wall 84（+2.9%）（OI 2.1k） ｜ Put Wall 78（-4.5%）（OI 43）

12-18（MEDIUM △）Top ΔOI: 85C -1,750 ｜ 80P +1,191
12-18（MEDIUM △）仓位参考: Max Pain 81 ｜ Call Wall 85（+4.1%，弱）（OI 25.5k） ｜ Put Wall 85（+4.1%，弱）（OI 19.4k）

📅 事件差分（观察，非因果）: 12-11（2D）ATM IV 70.1% vs 12-14 51.7%（差 +18.4pp）——覆盖 成屋销售、美联储利率决议、Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime DOWN | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-09/GDX_morning.json