# 期权晨报 2026-12-10（快照 10:20 ET）

📊 市场环境

SPY $702.34 ｜ QQQ $632.60
VIX 21.64 ↑4.4%（5D +17.2%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 24.1（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-10 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周四 12-10 08:30　【高】Core Inflation Rate MoM　预测 0.2 ｜ 实际 0.2 ｜ 前值 0.3　✅ 今日已公布
- 周四 12-10 08:30　【高】Core Inflation Rate YoY　预测 2.9 ｜ 实际 2.9 ｜ 前值 2.6　✅ 今日已公布
- 周四 12-10 08:30　【高】Inflation Rate MoM　预测 -0.1 ｜ 实际 -0.1 ｜ 前值 0.4　✅ 今日已公布
- 周四 12-10 08:30　【高】Inflation Rate YoY　预测 3.7 ｜ 实际 3.7 ｜ 前值 3.7　✅ 今日已公布

🔍 重点速览
🔴 **事件差分**: 12-11（1D）ATM IV 94.2% vs 12-18 65.8%（差 +28.3pp），覆盖 Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-11 140P ΔOI -590（距现价 +3.8%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-24 139C ΔOI +14,965 占该期限总 OI 25.6%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## SOXX---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SOXX  昨收 135.55 → 今开 133.48（-1.5%） | 较昨收变动（含盘初走势） ｜ 今日高 137.20 ｜ 低 131.97

Options: P/C成交量 0.62 | OI比 1.53 | ATM IV 94.2% | Skew 2.9pp | Term 0.60 | ExpMove ±3.9%（近端） | Rank 99%
量化视角： IV 历史高位（Rank 99%，期权偏贵）｜期限结构倒挂（Term 0.60，近月 IV 高于远月）｜保护溢价中性（Skew 2.9pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.62×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 1.53×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 12-11（1D）±3.9% ｜ 12-18（8D）±8.3% ｜ 12-24（14D）±9.4% ｜ 12-31（21D）±12.3%
   ⇒ IV–VIX Spread: +72.5pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -14,478,661 | GEX Change vs 上次快照 -354,713 | Flip: Primary Flip: 137.40（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 95%（带内） ｜ IV 有效性: VALID 576 / LOW 423 / INVALID 521
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 137.40（全链重定价，覆盖 95%）
最近结构参考: Flip 137（现价低于该位 1.8%）
量化视角： 负 Gamma（1448万，无历史分位）｜负 Gamma 加深（35万）｜现价位于 Flip 下方 1.82%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 137（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 137（全链重定价，覆盖 95%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-24 139.0C — Vol 15,125 | 最新价 $5.07 | OI 53→15018 (ΔOI +14965张) | ΔOI/Volume 98.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增14965张（+28235.8% vs前日OI），连续性待观察（方向未知）
12-24 120.0P — Vol 13,371 | 最新价 $2.58 | OI 3496→15058 (ΔOI +11562张) | ΔOI/Volume 86.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增11562张（+330.7% vs前日OI），连续性待观察（方向未知）
12-18 110.0P — Vol 4,719 | 最新价 $0.65 | OI 16816→21170 (ΔOI +4354张) | ΔOI/Volume 92.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4354张（+25.9% vs前日OI），连续性待观察（方向未知）
12-18 125.0P — Vol 5,703 | 最新价 $2.38 | OI 19745→22068 (ΔOI +2323张) | ΔOI/Volume 40.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2323张（+11.8% vs前日OI），连续性待观察（方向未知）
12-18 136.0P — Vol 1,492 | 最新价 $7.40 | OI 32→1477 (ΔOI +1445张) | ΔOI/Volume 96.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1445张（+4515.6% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 34,649 张（Put 19,684 / Call 14,965），跨 2 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $5M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-11  C +0.6k / P -0.2k ｜ Activity HIGH ｜ 1D
12-18  C +1.0k / P +8.0k ｜ Activity HIGH ｜ 8D
12-24  C +12.8k / P +11.9k ｜ Activity HIGH ｜ 14D
12-31  C +0.6k / P +0.3k ｜ Activity MEDIUM △ ｜ 21D

📆 12-11 Forward Structure
存量OI: C 19.6k / P 29.9k，今日变化ΔOI: C +0.6k / P -0.2k，平值价格ATM: C $2.65 / P $2.65 ｜ ATM IV 94.2%，净 delta 敞口 65k shares
Top ΔOI: P 140 -590 ｜ P 125 +419 ｜ P 129 +193
仓位参考: Max Pain 137 ｜ Call Wall 135（+0.1%，弱）（OI 2.5k） ｜ Put Wall 134（-0.7%，弱）（OI 2.3k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 94.2%｜历史 Rank 99%（近端代理）｜IV/RV 1.13×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 64,833 股

📆 12-18 Forward Structure
存量OI: C 303.0k / P 205.4k，今日变化ΔOI: C +1.0k / P +8.0k，平值价格ATM: C $6.50 / P $4.70 ｜ ATM IV 65.8%，净 delta 敞口 -132k shares
Top ΔOI: P 110 +4,354 ｜ P 125 +2,323 ｜ P 136 +1,445
仓位参考: Max Pain 145 ｜ Put Wall 130（-3.6%，弱）（OI 15.1k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 65.8%｜历史 Rank 99%（近端代理）｜IV/RV 0.79×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 131,618 股

📆 12-24 Forward Structure
存量OI: C 30.9k / P 27.5k，今日变化ΔOI: C +12.8k / P +11.9k，平值价格ATM: C $6.95 / P $5.80 ｜ ATM IV 61.5%，净 delta 敞口 250k shares
Top ΔOI: C 139 +14,965 ｜ P 120 +11,562 ｜ C 131 -2,289
仓位参考: Max Pain 131 ｜ Call Wall 139（+3.0%）（OI 15.0k）
量化解读： 存量两侧均衡｜ATM IV 61.5%｜历史 Rank 99%（近端代理）｜IV/RV 0.74×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 250,040 股

12-31（MEDIUM △）Top ΔOI: 142C +128 ｜ 147P +121
12-31（MEDIUM △）仓位参考: Max Pain 140 ｜ Call Wall 140（+3.8%，弱）（OI 3.2k） ｜ Put Wall 135（+0.1%）（OI 15.4k）

📅 事件差分（观察，非因果）: 12-11（1D）ATM IV 94.2% vs 12-18 65.8%（差 +28.3pp）——覆盖 Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-10/SOXX_morning.json