# 期权晚报 2026-12-09（快照 16:40 ET）

📊 市场环境

SPY $724.75 ｜ QQQ $653.69
VIX 20.73 ↓5.0%（5D +12.8%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 28.8（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-11-23 15:15） —— 已自动降级 ｜ ΔOI 口径：跨源衔接（LOW，仅作参考，不进 Activity）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-09 10:00　【高】成屋销售　预测 3.65 ｜ 实际 3.49 ｜ 前值 3.72　✅ 今日已公布
- 周三 12-09 14:00　【高】美联储利率决议　预测 4.25 ｜ 实际 4.25 ｜ 前值 4　✅ 今日已公布
- 周四 12-10 08:30　【高】Core Inflation Rate MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周四 12-10 08:30　【高】Core Inflation Rate YoY　预测 2.9 ｜ 实际 待公布 ｜ 前值 2.6
- 周四 12-10 08:30　【高】Inflation Rate MoM　预测 -0.1 ｜ 实际 待公布 ｜ 前值 0.4
- 周四 12-10 08:30　【高】Inflation Rate YoY　预测 3.7 ｜ 实际 待公布 ｜ 前值 3.7

🔍 重点速览
🟡 **事件差分**: 12-11 ATM IV 62.0% vs 12-18 47.2%（差 +14.8pp）
   ⇒ 覆盖事件的期限隐含波动相对相邻期限偏高（观察，非因果）
🔵 **期限 OI 集中**: 12-31 400P ΔOI +292 占该期限总 OI 22.7%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## ISRG---YAHOO

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
ISRG: 今开 424.06 → 收盘 412.63（-2.7%） ｜ 今日高 425.99 ｜ 低 404.29 ｜ 昨收 423.17 → 收盘 412.63（-2.5%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-16，窗口结束前不做对错判定）

Options: P/C成交量 1.12 | OI比 0.66 | ATM IV 62.0% | Skew 7.5pp | Term 0.67 | ExpMove ±2.4%（近端） | Rank 94%
量化视角： IV 历史高位（Rank 94%，期权偏贵）｜期限结构倒挂（Term 0.67，近月 IV 高于远月）｜保护溢价显著（Skew 7.5pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.66）——观察点，非方向信号
   ⇒ Put/Call Volume: 1.12×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.66×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-11（2D）±2.4% ｜ 12-18（9D）±4.9% ｜ 12-31（22D）±10.9%
   ⇒ IV–VIX Spread: +41.3pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 522,737 | GEX Change vs 上次快照 -592,701 | Flip: Primary Flip: 407.87（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 91%（带内） ｜ IV 有效性: VALID 278 / LOW 224 / INVALID 66
结构观察区: Primary Flip 407.87（全链重定价，覆盖 91%）
最近结构参考: Flip 408（现价高于该位 1.2%）
量化视角： 正 Gamma（52万，无历史分位）｜正 Gamma 减弱（59万）｜现价位于 Flip 上方 1.17%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 420（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 408（全链重定价，覆盖 91%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 450.0C — Vol 47 | 最新价 $2.42 | OI 408→794 (ΔOI +386张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增386张（+94.6% vs前日OI），值得跟踪（方向未知）
12-18 417.5C — Vol 2 | 最新价 $15.90 | OI 0→351 (ΔOI +351张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: LOW | 完整度: HIGH
   ⇒ 净增351张（量数据缺失），以日内换手为主
12-31 400.0P — Vol 1 | 最新价 $7.52 | OI 7→299 (ΔOI +292张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增292张（+4171.4% vs前日OI），值得跟踪（方向未知）
12-18 440.0C — Vol 9 | 最新价 $4.50 | OI 262→461 (ΔOI +199张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增199张（+76.0% vs前日OI），值得跟踪（方向未知）
12-18 445.0C — Vol 3 | 最新价 $3.29 | OI 118→261 (ΔOI +143张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增143张（+121.2% vs前日OI），值得跟踪（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 1,371 张（Put 292 / Call 1,079），跨 2 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $0M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-11  C +1.0k / P +0.8k ｜ Activity HIGH ｜ 2D（新行权价 C 0.2k / P 0.1k）
12-18  C +0.9k / P +0.3k ｜ Activity MEDIUM △ ｜ 9D
12-24  C +0.4k / P +0.4k ｜ Activity MEDIUM △ ｜ 15D
12-31  C +0.4k / P +0.7k ｜ Activity HIGH ｜ 22D
※ ΔOI 口径：跨源衔接（LOW，仅作参考，不进 Activity） —— 跨源衔接（CBOE → YFINANCE，隔 1 个交易日）：口径同源但含少量合约噪声，仅作参考

📆 12-11 Forward Structure
存量OI: C 1.6k / P 1.1k，今日变化ΔOI: C +1.0k / P +0.8k（新行权价 C 0.2k / P 0.1k），平值价格ATM: C $3.40 / P $6.28 ｜ ATM IV 62.0%，净 delta 敞口 -9k shares
Top ΔOI: C 422 +137 ｜ C 450 +116 ｜ P 400 +116
仓位参考: Max Pain 420 ｜ Call Wall 450（+9.1%）（OI 0.2k） ｜ Put Wall 400（-3.1%，弱）（OI 0.1k）
量化解读： 存量 Call 重｜ATM IV 62.0%｜历史 Rank 94%（近端代理）｜IV/RV 1.99×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 8,836 股

12-18（MEDIUM △）Top ΔOI: 450C +394 ｜ 417C +351
12-18（MEDIUM △）仓位参考: Max Pain 415 ｜ Call Wall 400（-3.1%，弱）（OI 1.5k） ｜ Put Wall 420（+1.8%，弱）（OI 0.6k）

12-24（MEDIUM △）仓位参考: Max Pain 430 ｜ Call Wall 450（+9.1%，弱）（OI 67） ｜ Put Wall 400（-3.1%，弱）（OI 42）

📆 12-31 Forward Structure
存量OI: C 0.5k / P 0.8k，今日变化ΔOI: C +0.4k / P +0.7k，平值价格ATM: C $26.20 / P $18.71 ｜ ATM IV 43.8%，净 delta 敞口 -11k shares
Top ΔOI: P 400 +292
仓位参考: Max Pain 430 ｜ Call Wall 450（+9.1%，弱）（OI 66） ｜ Put Wall 400（-3.1%）（OI 0.3k）
量化解读： 存量 Put 重｜ATM IV 43.8%｜历史 Rank 94%（近端代理）｜IV/RV 1.41×（近似）｜净 delta 敞口 负 11,268 股

📅 事件差分（观察，非因果）: 12-11（2D）ATM IV 62.0% vs 12-18 47.2%（差 +14.8pp）——覆盖 成屋销售、美联储利率决议、Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime DOWN | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-09/ISRG_evening.json