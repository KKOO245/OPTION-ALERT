# 期权晚报 2026-12-09（快照 16:40 ET）

📊 市场环境

SPY $724.75 ｜ QQQ $653.69
VIX 20.73 ↓5.0%（5D +12.8%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 28.8（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-09 21:40） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-09 10:00　【高】成屋销售　预测 3.65 ｜ 实际 3.49 ｜ 前值 3.72　✅ 今日已公布
- 周三 12-09 14:00　【高】美联储利率决议　预测 4.25 ｜ 实际 4.25 ｜ 前值 4　✅ 今日已公布
- 周四 12-10 08:30　【高】Core Inflation Rate MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周四 12-10 08:30　【高】Core Inflation Rate YoY　预测 2.9 ｜ 实际 待公布 ｜ 前值 2.6
- 周四 12-10 08:30　【高】Inflation Rate MoM　预测 -0.1 ｜ 实际 待公布 ｜ 前值 0.4
- 周四 12-10 08:30　【高】Inflation Rate YoY　预测 3.7 ｜ 实际 待公布 ｜ 前值 3.7

🔍 重点速览
🔴 **事件差分**: 12-11（2D）ATM IV 78.5% vs 12-14 53.5%（差 +24.9pp），覆盖 成屋销售、美联储利率决议、Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-11 86C ΔOI +820（距现价 +2.1%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-14 78P ΔOI +505 占该期限总 OI 21.6%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## GDX---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
GDX: 今开 82.71 → 收盘 84.27（+1.9%） ｜ 今日高 84.36 ｜ 低 80.06 ｜ 昨收 81.49 → 收盘 84.27（+3.4%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-16，窗口结束前不做对错判定）

Options: P/C成交量 0.65 | OI比 0.69 | ATM IV 135.1% | Skew 70.5pp | Term 0.36 | ExpMove ±6.6%（近端） | Rank 100%
量化视角： IV 历史高位（Rank 100%，期权偏贵）｜期限结构倒挂（Term 0.36，近月 IV 高于远月）｜保护溢价显著（Skew 70.5pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.69）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.65×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.69×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-11（2D）±6.6% ｜ 12-14（5D）±6.7% ｜ 12-16（7D）±3.3% ｜ 12-18（9D）±8.7%
   ⇒ IV–VIX Spread: +114.4pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 63,399,988 | GEX Change vs 上次快照 43,768,488 | Flip: Primary Flip: 80.92（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 98%（带内） ｜ IV 有效性: VALID 590 / LOW 237 / INVALID 605
结构观察区: Primary Flip 80.92（全链重定价，覆盖 98%）
最近结构参考: Flip 81（现价高于该位 4.1%）
量化视角： 正 Gamma（6340万，无历史分位）｜正 Gamma 增强（+4377万）｜现价位于 Flip 上方 4.14%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 82（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 81（全链重定价，覆盖 98%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 76.0P — Vol 4 | 最新价 $0.33 | OI 667→1711 (ΔOI +1044张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1044张（+156.5% vs前日OI），连续性待观察（方向未知）
量化视角： 1 个事件合计 ΔOI ≈ 1,044 张（Put 1,044 / Call 0），跨 1 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-11  C +3.2k / P +2.4k ｜ Activity HIGH ｜ 2D
12-14  C +0.6k / P +0.6k ｜ Activity HIGH ｜ 5D
12-16  C +0.2k / P +44 ｜ Activity HIGH ｜ 7D
12-18  C +1.6k / P +5.6k ｜ Activity HIGH ｜ 9D

📆 12-11 Forward Structure
存量OI: C 86.2k / P 34.4k，今日变化ΔOI: C +3.2k / P +2.4k，平值价格ATM: C $1.54 / P $4.05 ｜ ATM IV 78.5%，净 delta 敞口 118k shares
Top ΔOI: P 76 +1,046 ｜ C 86 +820 ｜ P 78 +571
仓位参考: Max Pain 80 ｜ Call Wall 87（+3.2%，弱）（OI 25.9k） ｜ Put Wall 80（-5.1%，弱）（OI 1.9k）
量化解读： 存量 Call 重｜ATM IV 78.5%｜历史 Rank 100%（近端代理）｜IV/RV 1.53×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 117,994 股

📆 12-14 Forward Structure
存量OI: C 1.0k / P 1.4k，今日变化ΔOI: C +0.6k / P +0.6k，平值价格ATM: C $2.14 / P $3.50 ｜ ATM IV 53.5%，净 delta 敞口 16k shares
Top ΔOI: P 78 +505 ｜ C 84 +265 ｜ C 88 +134
仓位参考: Max Pain 81 ｜ Call Wall 84（-0.3%）（OI 0.3k） ｜ Put Wall 80（-5.1%，弱）（OI 0.3k）
量化解读： 存量 Put 重｜ATM IV 53.5%｜历史 Rank 100%（近端代理）｜IV/RV 1.05×（近似）｜净 delta 敞口 正 16,096 股

📆 12-16 Forward Structure
存量OI: C 2.9k / P 0.2k，今日变化ΔOI: C +0.2k / P +44，平值价格ATM: C $2.75 / P $0.00 ｜ ATM IV 53.4%，净 delta 敞口 6k shares
Top ΔOI: C 87 +50 ｜ C 88 +48 ｜ C 82 +26
仓位参考: Max Pain 79 ｜ Call Wall 84（-0.3%）（OI 2.1k） ｜ Put Wall 80（-5.1%，弱）（OI 27）
量化解读： 存量 Call 重｜ATM IV 53.4%｜历史 Rank 100%（近端代理）｜IV/RV 1.05×（近似）｜净 delta 敞口 正 6,013 股

📆 12-18 Forward Structure
存量OI: C 376.9k / P 376.7k，今日变化ΔOI: C +1.6k / P +5.6k，平值价格ATM: C $3.00 / P $4.30 ｜ ATM IV 55.0%，净 delta 敞口 -62k shares
Top ΔOI: C 85 -1,750 ｜ P 80 +1,191 ｜ C 88 +938
仓位参考: Max Pain 81 ｜ Call Wall 85（+0.9%，弱）（OI 25.5k） ｜ Put Wall 85（+0.9%，弱）（OI 19.4k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 55.0%｜历史 Rank 100%（近端代理）｜IV/RV 1.08×（近似）｜净 delta 敞口 负 61,913 股

📅 事件差分（观察，非因果）: 12-11（2D）ATM IV 78.5% vs 12-14 53.5%（差 +24.9pp）——覆盖 成屋销售、美联储利率决议、Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-09/GDX_evening.json