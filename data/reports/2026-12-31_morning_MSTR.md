# 期权晨报 2026-12-31（快照 10:20 ET）

📊 市场环境

SPY $725.20 ｜ QQQ $661.89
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
🟡 **近现价集中开仓**: 01-08 65C ΔOI +19,054（距现价 -3.0%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 01-08 65C ΔOI +19,054 占该期限总 OI 10.9%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## MSTR---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
MSTR  昨收 62.42 → 今开 66.24（+6.1%） | 较昨收变动（含盘初走势） ｜ 今日高 67.67 ｜ 低 65.99

Options: P/C成交量 0.91 | OI比 0.99 | ATM IV 121.0% | Skew -3.0pp | Term 0.75 | ExpMove ±10.8%（近端） | Rank 89%
量化视角： IV 历史高位（Rank 89%，期权偏贵）｜期限结构倒挂（Term 0.75，近月 IV 高于远月）｜Put 保护异常便宜（Skew -3.0pp，Put IV < Call IV）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.91×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.99×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量接近均衡
   ExpMove 期限化（expmove_v1）: 01-08（8D）±10.8% ｜ 01-15（15D）±14.9% ｜ 01-22（22D）±17.7% ｜ 01-29（29D）±20.2%
   ⇒ IV–VIX Spread: +103.4pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 62,328,856 | GEX Change vs 上次快照 22,024,806 | Flip: Primary Flip: 60.69（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 92%（带内） ｜ IV 有效性: VALID 385 / LOW 168 / INVALID 243
结构观察区: Primary Flip 60.69（全链重定价，覆盖 92%）
Call Wall 65（现价高于该位 3.1%）
最近结构参考: Call Wall 65（现价高于该位 3.1%）
量化视角： 正 Gamma（6233万，无历史分位）｜正 Gamma 增强（+2202万）｜现价位于 Flip 上方 10.42%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 61（MaxPain，仅结算参考） / 65（Call Wall）。
• Gamma 区域：切换参考 61（全链重定价，覆盖 92%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-08 65.0C — Vol 20,284 | 最新价 $2.44 | OI 7018→26072 (ΔOI +19054张) | ΔOI/Volume 93.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增19054张（+271.5% vs前日OI），连续性待观察（方向未知）
01-08 69.0C — Vol 13,352 | 最新价 $1.20 | OI 472→13517 (ΔOI +13045张) | ΔOI/Volume 97.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增13045张（+2763.8% vs前日OI），连续性待观察（方向未知）
01-08 68.0C — Vol 9,719 | 最新价 $1.44 | OI 438→9785 (ΔOI +9347张) | ΔOI/Volume 96.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9347张（+2134.0% vs前日OI），连续性待观察（方向未知）
01-08 66.0C — Vol 8,270 | 最新价 $2.07 | OI 499→8510 (ΔOI +8011张) | ΔOI/Volume 96.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8011张（+1605.4% vs前日OI），连续性待观察（方向未知）
01-08 70.0C — Vol 7,655 | 最新价 $1.07 | OI 2586→7973 (ΔOI +5387张) | ΔOI/Volume 70.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5387张（+208.3% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 54,844 张（Put 0 / Call 54,844），跨 1 个期限——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 200.6k / P 198.4k，今日成交量: C 47.9k / P 43.7k，平值价格ATM: C $0.89 / P $0.87 ｜ ATM IV 121.0%，预期波动 ±2.6%，Max Pain 61
Top ΔOI: C 71 -14,645 ｜ C 65 -5,386 ｜ C 61 -5,193

📆 Forward Expiration Structure

01-08  C +56.9k / P +11.9k ｜ Activity HIGH ｜ 8D
01-15  C -1.1k / P +1.6k ｜ Activity HIGH ｜ 15D
01-22  C +0.5k / P +2.6k ｜ Activity MEDIUM △ ｜ 22D
01-29  C -0.6k / P +2.0k ｜ Activity HIGH ｜ 29D

📆 01-08 Forward Structure
存量OI: C 90.7k / P 84.5k，今日变化ΔOI: C +56.9k / P +11.9k，平值价格ATM: C $3.65 / P $3.56 ｜ ATM IV 89.8%，净 delta 敞口 2.8M shares
Top ΔOI: C 65 +19,054 ｜ C 69 +13,045 ｜ C 68 +9,347
仓位参考: Max Pain 65 ｜ Call Wall 65（-3.0%）（OI 26.1k）
量化解读： 存量两侧均衡｜ATM IV 89.8%｜历史 Rank 89%（近端代理）｜IV/RV 1.35×（近似）｜净 delta 敞口 正 2,832,231 股

📆 01-15 Forward Structure
存量OI: C 472.1k / P 265.5k，今日变化ΔOI: C -1.1k / P +1.6k，平值价格ATM: C $5.00 / P $4.98 ｜ ATM IV 91.0%，净 delta 敞口 185k shares
Top ΔOI: P 100 -1,674 ｜ P 55 +1,220
仓位参考: Max Pain 65 ｜ Call Wall 65（-3.0%，弱）（OI 26.3k） ｜ Put Wall 65（-3.0%，弱）（OI 10.7k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 91.0%｜历史 Rank 89%（近端代理）｜IV/RV 1.37×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 185,063 股

01-22（MEDIUM △）Top ΔOI: 50P +756
01-22（MEDIUM △）仓位参考: Max Pain 70 ｜ Put Wall 65（-3.0%，弱）（OI 1.3k）

📆 01-29 Forward Structure
存量OI: C 9.7k / P 24.9k，今日变化ΔOI: C -0.6k / P +2.0k，平值价格ATM: C $7.82 / P $5.72 ｜ ATM IV 90.4%，净 delta 敞口 -59k shares
Top ΔOI: C 80 -629
仓位参考: Max Pain 75 ｜ Call Wall 70（+4.5%，弱）（OI 1.2k） ｜ Put Wall 65（-3.0%，弱）（OI 1.1k）
量化解读： 存量 Put 重｜ATM IV 90.4%｜历史 Rank 89%（近端代理）｜IV/RV 1.36×（近似）｜净 delta 敞口 负 59,032 股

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

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-31/MSTR_morning.json