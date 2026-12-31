# 期权晨报 2026-12-31（快照 10:20 ET）

📊 市场环境

SPY $725.20 ｜ QQQ $661.99
VIX 17.55 ↑4.3%（5D +11.9%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 41.7（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-31 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🔴 **Gamma Regime 切换**: NEGATIVE → POSITIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）
🟡 **近现价集中开仓**: 01-04 38C ΔOI +798（距现价 -2.2%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 01-06 36P ΔOI +4,382 占该期限总 OI 39.8%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## SLV---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SLV  昨收 36.42 → 今开 38.74（+6.4%） | 较昨收变动（含盘初走势） ｜ 今日高 38.97 ｜ 低 38.50

Options: P/C成交量 0.68 | OI比 0.10 | ATM IV 75.3% | Skew -1.3pp | Term 0.71 | ExpMove ±3.0%（近端） | Rank 95%
量化视角： IV 历史高位（Rank 95%，期权偏贵）｜期限结构倒挂（Term 0.71，近月 IV 高于远月）｜Put 保护异常便宜（Skew -1.3pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.10）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.68×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.10×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 01-04（4D）±3.0% ｜ 01-06（6D）±4.5% ｜ 01-08（8D）±0.0% ｜ 01-11（11D）±6.0%
   ⇒ IV–VIX Spread: +57.7pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 96,446,882 | GEX Change vs 上次快照 101,713,577 | Flip: Primary Flip: 36.20（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 94%（带内） ｜ IV 有效性: VALID 722 / LOW 249 / INVALID 813
结构观察区: Primary Flip 36.20（全链重定价，覆盖 94%）
最近结构参考: Flip 36（现价高于该位 7.3%）
量化视角： 正 Gamma（9645万，无历史分位）｜由负转正（+1.02亿）｜现价位于 Flip 上方 7.29%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 38（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 36（全链重定价，覆盖 94%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-29 41.0C — Vol 6,049 | 最新价 $0.54 | OI 678→6437 (ΔOI +5759张) | ΔOI/Volume 95.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5759张（+849.4% vs前日OI），连续性待观察（方向未知）
01-22 44.0C — Vol 6,712 | 最新价 $0.14 | OI 6104→11808 (ΔOI +5704张) | ΔOI/Volume 85.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5704张（+93.5% vs前日OI），连续性待观察（方向未知）
01-29 43.0C — Vol 5,713 | 最新价 $0.31 | OI 729→6352 (ΔOI +5623张) | ΔOI/Volume 98.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5623张（+771.3% vs前日OI），连续性待观察（方向未知）
01-06 36.0P — Vol 4,549 | 最新价 $0.59 | OI 190→4572 (ΔOI +4382张) | ΔOI/Volume 96.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4382张（+2306.3% vs前日OI），连续性待观察（方向未知）
01-22 43.0C — Vol 2,001 | 最新价 $0.19 | OI 793→2602 (ΔOI +1809张) | ΔOI/Volume 90.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1809张（+228.1% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 23,277 张（Put 4,382 / Call 18,895），跨 3 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 378.1k / P 38.4k，今日成交量: C 13.7k / P 9.3k，平值价格ATM: C $0.38 / P $0.62 ｜ ATM IV 75.3%，预期波动 ±2.6%，Max Pain 38
Top ΔOI: P 40 -3,004 ｜ C 38 -1,949 ｜ C 37 +1,411

📆 Forward Expiration Structure

01-04  C +2.2k / P +0.8k ｜ Activity HIGH ｜ 4D
01-06  C +0.6k / P +5.7k ｜ Activity HIGH ｜ 6D
01-08  C +3.1k / P +0.9k ｜ Activity HIGH ｜ 8D
01-11  C +0.2k / P +0.5k ｜ Activity HIGH ｜ 11D

📆 01-04 Forward Structure
存量OI: C 8.6k / P 4.0k，今日变化ΔOI: C +2.2k / P +0.8k，平值价格ATM: C $0.49 / P $0.68 ｜ ATM IV 33.6%，净 delta 敞口 159k shares
Top ΔOI: C 38 +798 ｜ C 39 +326 ｜ C 37 +320
仓位参考: Max Pain 37 ｜ Call Wall 37.5（-3.5%，弱）（OI 1.6k） ｜ Put Wall 36（-7.3%，弱）（OI 0.6k）
量化解读： 存量 Call 重｜ATM IV 33.6%｜历史 Rank 95%（近端代理）｜IV/RV 0.86×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 158,726 股

📆 01-06 Forward Structure
存量OI: C 3.4k / P 7.6k，今日变化ΔOI: C +0.6k / P +5.7k，平值价格ATM: C $0.70 / P $1.04 ｜ ATM IV 42.5%，净 delta 敞口 -9k shares
Top ΔOI: P 36 +4,382 ｜ P 35 +286
仓位参考: Max Pain 37 ｜ Call Wall 39（+0.4%）（OI 1.0k） ｜ Put Wall 36（-7.3%）（OI 4.6k）
量化解读： 存量 Put 重｜ATM IV 42.5%｜历史 Rank 95%（近端代理）｜IV/RV 1.09×（近似）｜净 delta 敞口 负 9,288 股

📆 01-08 Forward Structure
存量OI: C 57.8k / P 35.5k，今日变化ΔOI: C +3.1k / P +0.9k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 17.6%，净 delta 敞口 164k shares
Top ΔOI: C 37 +657 ｜ C 41 +631 ｜ C 39 +571
仓位参考: Max Pain 38 ｜ Call Wall 40（+3.0%，弱）（OI 4.6k） ｜ Put Wall 36（-7.3%，弱）（OI 4.0k）
量化解读： 存量 Call 重｜ATM IV 17.6%｜历史 Rank 95%（近端代理）｜IV/RV 0.45×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 163,695 股

📆 01-11 Forward Structure
存量OI: C 1.8k / P 1.1k，今日变化ΔOI: C +0.2k / P +0.5k，平值价格ATM: C $1.05 / P $1.27 ｜ ATM IV 44.6%，净 delta 敞口 7k shares
Top ΔOI: P 35 +333 ｜ P 36 +111 ｜ C 39 +43
仓位参考: Max Pain 36 ｜ Call Wall 40（+3.0%）（OI 0.8k） ｜ Put Wall 35（-9.9%）（OI 0.4k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 44.6%｜历史 Rank 95%（近端代理）｜IV/RV 1.15×（近似）｜净 delta 敞口 正 6,645 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=136 ｜ OOS Lift N/A ｜ CI 下界 N/A
历史验证卡（独立Episode）: 命中率 30.9%（95% CI 21.9%-39.8%） ｜ 同标的×月基率 23.2% ｜ 超额 +7.7pp
证据等级: 观察级：与基率不可区分（不可作为信号）
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，未达验证资格（N=136）：regimes=0 < 2；OOS Lift N/A < +5pp；95% CI 下界 N/A 未 > 0；OOS 不可计算（规则冻结后数据不足）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-31/SLV_morning.json