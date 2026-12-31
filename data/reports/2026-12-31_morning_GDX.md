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
🟡 **近现价集中开仓**: 01-08 76C ΔOI +6,942（距现价 -0.4%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 01-06 78C ΔOI +225 占该期限总 OI 19.7%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## GDX---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
GDX  昨收 74.08 → 今开 75.95（+2.5%） | 较昨收变动（含盘初走势） ｜ 今日高 76.46 ｜ 低 75.46

Options: P/C成交量 0.21 | OI比 0.39 | ATM IV 54.3% | Skew -0.1pp | Term 0.76 | ExpMove ±2.4%（近端） | Rank 85%
量化视角： IV 历史高位（Rank 85%，期权偏贵）｜期限结构倒挂（Term 0.76，近月 IV 高于远月）｜Put 保护异常便宜（Skew -0.1pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.39）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.21×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.39×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 01-04（4D）±2.4% ｜ 01-06（6D）±3.8% ｜ 01-08（8D）±6.5% ｜ 01-11（11D）±2.9%
   ⇒ IV–VIX Spread: +36.8pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 26,350,840 | GEX Change vs 上次快照 66,628,119 | Flip: Primary Flip: 75.26（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 93%（带内） ｜ IV 有效性: VALID 442 / LOW 192 / INVALID 536
结构观察区: Primary Flip 75.26（全链重定价，覆盖 93%）
Put Wall 74（弱结构｜现价高于该位 3.1%） | Call Wall 80（现价低于该位 4.7%）
最近结构参考: Flip 75（现价高于该位 1.3%）
量化视角： 正 Gamma（2635万，无历史分位）｜由负转正（+6663万）｜现价位于 Flip 上方 1.34%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 74（Put Wall，弱结构） / 76（MaxPain，仅结算参考）；上方 80（Call Wall）。
• Gamma 区域：切换参考 75（全链重定价，覆盖 93%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-08 76.0C — Vol 7,024 | 最新价 $1.27 | OI 134→7076 (ΔOI +6942张) | ΔOI/Volume 98.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6942张（+5180.6% vs前日OI），连续性待观察（方向未知）
01-08 78.0C — Vol 7,359 | 最新价 $0.69 | OI 2483→9187 (ΔOI +6704张) | ΔOI/Volume 91.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6704张（+270.0% vs前日OI），连续性待观察（方向未知）
12-31 71.5P — Vol 3,000 | 最新价 $0.05 | OI 110→3095 (ΔOI +2985张) | ΔOI/Volume 99.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2985张（+2713.6% vs前日OI），连续性待观察（方向未知）
12-31 76.5C — Vol 2,348 | 最新价 $0.08 | OI 588→2647 (ΔOI +2059张) | ΔOI/Volume 87.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2059张（+350.2% vs前日OI），连续性待观察（方向未知）
12-31 77.5C — Vol 1,040 | 最新价 $0.02 | OI 190→1130 (ΔOI +940张) | ΔOI/Volume 90.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增940张（+494.7% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 19,630 张（Put 2,985 / Call 16,645），跨 2 个期限｜彩票/名义 1 档（价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 75.2k / P 29.5k，今日成交量: C 2.6k / P 3.6k，平值价格ATM: C $0.31 / P $0.61 ｜ ATM IV 54.3%，预期波动 ±1.2%，Max Pain 76
Top ΔOI: P 71 +2,985 ｜ C 76 +2,059 ｜ C 79 -2,052

📆 Forward Expiration Structure

01-04  C +0.5k / P +0.2k ｜ Activity HIGH ｜ 4D
01-06  C +0.4k / P +0.1k ｜ Activity MEDIUM △ ｜ 6D
01-08  C +13.8k / P +0.9k ｜ Activity HIGH ｜ 8D
01-11  C +78 / P +12 ｜ Activity MEDIUM △ ｜ 11D

📆 01-04 Forward Structure
存量OI: C 0.9k / P 1.0k，今日变化ΔOI: C +0.5k / P +0.2k，平值价格ATM: C $0.72 / P $1.10 ｜ ATM IV 28.0%，净 delta 敞口 20k shares
Top ΔOI: C 76 +189 ｜ C 78 +135 ｜ C 75 +101
仓位参考: Max Pain 76 ｜ Call Wall 80（+4.9%，弱）（OI 0.2k） ｜ Put Wall 72（-5.6%，弱）（OI 0.2k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 28.0%｜历史 Rank 85%（近端代理）｜IV/RV 0.82×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 19,719 股

01-06（MEDIUM △）Top ΔOI: 78C +225 ｜ 76C +102
01-06（MEDIUM △）仓位参考: Max Pain 75 ｜ Call Wall 78（+2.3%）（OI 0.2k） ｜ Put Wall 74（-3.0%）（OI 93）

📆 01-08 Forward Structure
存量OI: C 24.1k / P 15.6k，今日变化ΔOI: C +13.8k / P +0.9k，平值价格ATM: C $1.75 / P $3.24 ｜ ATM IV 40.3%，净 delta 敞口 619k shares
Top ΔOI: C 76 +6,942 ｜ C 78 +6,704 ｜ P 75 +267
仓位参考: Max Pain 76 ｜ Call Wall 78（+2.3%，弱）（OI 9.2k） ｜ Put Wall 77（+1.0%，弱）（OI 2.6k）
量化解读： 存量 Call 重｜ATM IV 40.3%｜历史 Rank 85%（近端代理）｜IV/RV 1.19×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 618,920 股

01-11（MEDIUM △）Top ΔOI: 78C +33 ｜ 77C +20
01-11（MEDIUM △）仓位参考: Max Pain 74 ｜ Call Wall 78（+2.3%，弱）（OI 33） ｜ Put Wall 74（-3.0%，弱）（OI 22）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 0
验证状态: N=136 ｜ OOS Lift N/A ｜ CI 下界 N/A
历史验证卡（独立Episode）: 命中率 30.9%（95% CI 21.9%-39.8%） ｜ 同标的×月基率 23.2% ｜ 超额 +7.7pp
证据等级: 观察级：与基率不可区分（不可作为信号）
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，未达验证资格（N=136）：regimes=0 < 2；OOS Lift N/A < +5pp；95% CI 下界 N/A 未 > 0；OOS 不可计算（规则冻结后数据不足）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-31/GDX_morning.json