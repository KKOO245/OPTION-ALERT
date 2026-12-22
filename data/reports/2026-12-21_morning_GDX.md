# 期权晨报 2026-12-21（快照 10:21 ET）

📊 市场环境

SPY $731.32 ｜ QQQ $677.99
VIX 17.79 ↑2.3%（5D -27.7%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 40.1（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-21 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-23 08:30　【高】Personal Spending MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】PCE 物价 Price Index MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】Personal Income MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.7
- 周三 12-23 08:30　【高】GDP 增速 Rate QoQ Final　预测 4.3 ｜ 实际 待公布 ｜ 前值 2.2
- 周三 12-23 08:30　【高】耐用品订单 Orders MoM　预测 -0.6 ｜ 实际 待公布 ｜ 前值 0.2

🔍 重点速览
🔴 **Gamma Regime 切换**: NEGATIVE → POSITIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）
🟡 **近现价集中开仓**: 12-23 79C ΔOI +2,234（距现价 +4.3%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-23 79C ΔOI +2,234 占该期限总 OI 39.1%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## GDX---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
GDX  昨收 77.07 → 今开 75.67（-1.8%） | 较昨收变动（含盘初走势） ｜ 今日高 76.33 ｜ 低 75.18

Options: P/C成交量 0.29 | OI比 0.64 | ATM IV 50.5% | Skew 3.9pp | Term 0.81 | ExpMove ±3.7%（近端） | Rank 79%
量化视角： IV 历史高位（Rank 79%，期权偏贵）｜期限结构倒挂（Term 0.81，近月 IV 高于远月）｜保护溢价中性（Skew 3.9pp）｜存量 Call 偏重（OI比 0.64）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.29×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.64×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-23（2D）±3.7% ｜ 12-24（3D）±3.2% ｜ 12-28（7D）±4.9% ｜ 12-30（9D）±4.5%
   ⇒ IV–VIX Spread: +32.7pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 23,555,925 | GEX Change vs 上次快照 33,472,458 | Flip: Primary Flip: 74.57（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 97%（带内） ｜ IV 有效性: VALID 547 / LOW 203 / INVALID 506
结构观察区: Primary Flip 74.57（全链重定价，覆盖 97%）
Put Wall 74（弱结构｜现价高于该位 2.4%） | Call Wall 80（现价低于该位 5.3%）
最近结构参考: Flip 75（现价高于该位 1.6%）
量化视角： 正 Gamma（2356万，无历史分位）｜由负转正（+3347万）｜现价位于 Flip 上方 1.62%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 74（Put Wall，弱结构）；上方 78（MaxPain，仅结算参考） / 80（Call Wall）。
• Gamma 区域：切换参考 75（全链重定价，覆盖 97%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 80.0C — Vol 70,795 | 最新价 $2.15 | OI 26076→82528 (ΔOI +56452张) | ΔOI/Volume 79.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增56452张（+216.5% vs前日OI），连续性待观察（方向未知）
12-24 80.0C — Vol 10,450 | 最新价 $0.39 | OI 919→10806 (ΔOI +9887张) | ΔOI/Volume 94.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9887张（+1075.8% vs前日OI），连续性待观察（方向未知）
12-24 77.0C — Vol 11,199 | 最新价 $1.21 | OI 420→10287 (ΔOI +9867张) | ΔOI/Volume 88.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9867张（+2349.3% vs前日OI），连续性待观察（方向未知）
12-24 78.5C — Vol 7,719 | 最新价 $0.83 | OI 5065→12262 (ΔOI +7197张) | ΔOI/Volume 93.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7197张（+142.1% vs前日OI），连续性待观察（方向未知）
12-24 81.0C — Vol 5,030 | 最新价 $0.27 | OI 10217→15126 (ΔOI +4909张) | ΔOI/Volume 97.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4909张（+48.0% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 88,312 张（Put 0 / Call 88,312），跨 2 个期限——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 6.0k / P 3.9k，今日成交量: C 0.9k / P 0.3k，平值价格ATM: C $0.30 / P $0.54 ｜ ATM IV 50.5%，预期波动 ±1.1%，Max Pain 78
Top ΔOI: C 78 +725 ｜ C 77 +546 ｜ P 74 +482

📆 Forward Expiration Structure

12-23  C +2.5k / P +2.4k ｜ Activity HIGH ｜ 2D
12-24  C +36.9k / P +1.4k ｜ Activity HIGH ｜ 3D
12-28  C +96 / P +0.3k ｜ Activity MEDIUM △ ｜ 7D
12-30  C +0.3k / P +0.1k ｜ Activity MEDIUM △ ｜ 9D

📆 12-23 Forward Structure
存量OI: C 3.1k / P 2.6k，今日变化ΔOI: C +2.5k / P +2.4k，平值价格ATM: C $1.68 / P $1.10 ｜ ATM IV 49.0%，净 delta 敞口 -7k shares
Top ΔOI: C 79 +2,234 ｜ P 73 +2,208 ｜ C 77 +135
仓位参考: Max Pain 77 ｜ Call Wall 79（+4.3%）（OI 2.3k） ｜ Put Wall 73（-3.7%）（OI 2.2k）
量化解读： 存量 Call 重｜ATM IV 49.0%｜历史 Rank 79%（近端代理）｜IV/RV 1.14×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 6,934 股

📆 12-24 Forward Structure
存量OI: C 89.7k / P 11.8k，今日变化ΔOI: C +36.9k / P +1.4k，平值价格ATM: C $1.17 / P $1.25 ｜ ATM IV 42.9%，净 delta 敞口 646k shares
Top ΔOI: C 80 +9,887 ｜ C 77 +9,867 ｜ C 78 +7,197
仓位参考: Max Pain 77 ｜ Call Wall 78（+2.9%，弱）（OI 15.3k） ｜ Put Wall 80（+5.6%，弱）（OI 2.6k）
量化解读： 存量 Call 重｜ATM IV 42.9%｜历史 Rank 79%（近端代理）｜IV/RV 1.00×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 646,483 股

12-28（MEDIUM △）Top ΔOI: 75P +220 ｜ 80C +27
12-28（MEDIUM △）仓位参考: Max Pain 77 ｜ Call Wall 80（+5.6%）（OI 0.1k） ｜ Put Wall 75（-1.0%）（OI 0.2k）

12-30（MEDIUM △）Top ΔOI: 82C +176 ｜ 81C +28
12-30（MEDIUM △）仓位参考: Max Pain 77 ｜ Put Wall 74（-2.3%，弱）（OI 15）

📅 事件差分（观察，非因果）: 12-23（2D）ATM IV 49.0% vs 12-24 42.9%（差 +6.1pp）——覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime DOWN | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-21/GDX_morning.json