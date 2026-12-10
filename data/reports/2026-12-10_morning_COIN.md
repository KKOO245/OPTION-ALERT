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
🔴 **事件差分**: 12-11（1D）ATM IV 101.4% vs 12-18 84.8%（差 +16.6pp），覆盖 Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-11 105P ΔOI +2,132（距现价 +0.8%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## COIN---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
COIN  昨收 107.39 → 今开 104.42（-2.8%） | 较昨收变动（含盘初走势） ｜ 今日高 106.96 ｜ 低 102.22

Options: P/C成交量 1.06 | OI比 0.79 | ATM IV 101.4% | Skew 6.2pp | Term 0.72 | ExpMove ±4.5%（近端） | Rank 86%
量化视角： IV 历史高位（Rank 86%，期权偏贵）｜期限结构倒挂（Term 0.72，近月 IV 高于远月）｜保护溢价显著（Skew 6.2pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.79）——观察点，非方向信号
   ⇒ Put/Call Volume: 1.06×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.79×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-11（1D）±4.5% ｜ 12-18（8D）±9.6% ｜ 12-24（14D）±14.8% ｜ 12-31（21D）±15.1%
   ⇒ IV–VIX Spread: +79.7pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 12,288,321 | GEX Change vs 上次快照 1,543,003 | Flip: Primary Flip: 94.30（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 391 / LOW 259 / INVALID 436
结构观察区: Primary Flip 94.30（全链重定价，覆盖 99%）
最近结构参考: Flip 94（现价高于该位 10.5%）
量化视角： 正 Gamma（1229万，无历史分位）｜正 Gamma 增强（+154万）｜现价位于 Flip 上方 10.48%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 97（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 94（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 105.0P — Vol 5,276 | 最新价 $2.14 | OI 403→2535 (ΔOI +2132张) | ΔOI/Volume 40.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2132张（+529.0% vs前日OI），连续性待观察（方向未知）
12-11 103.0P — Vol 2,289 | 最新价 $1.50 | OI 150→2022 (ΔOI +1872张) | ΔOI/Volume 81.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1872张（+1248.0% vs前日OI），连续性待观察（方向未知）
12-11 102.0P — Vol 1,707 | 最新价 $1.22 | OI 107→1307 (ΔOI +1200张) | ΔOI/Volume 70.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1200张（+1121.5% vs前日OI），连续性待观察（方向未知）
12-24 55.0P — Vol 1,467 | 最新价 $0.16 | OI 701→1774 (ΔOI +1073张) | ΔOI/Volume 73.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1073张（+153.1% vs前日OI），连续性待观察（方向未知）
01-08 55.0P — Vol 1,475 | 最新价 $0.26 | OI 448→1504 (ΔOI +1056张) | ΔOI/Volume 71.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1056张（+235.7% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 7,333 张（Put 7,333 / Call 0），跨 3 个期限｜近端保护（3 档，距现价 ≤5%，权利金合计约 $1M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-11  C +2.0k / P +2.4k ｜ Activity HIGH ｜ 1D
12-18  C +0.7k / P +2.3k ｜ Activity HIGH ｜ 8D
12-24  C +0.7k / P +2.4k ｜ Activity HIGH ｜ 14D
12-31  C -35 / P +0.5k ｜ Activity MEDIUM △ ｜ 21D

📆 12-11 Forward Structure
存量OI: C 73.6k / P 58.3k，今日变化ΔOI: C +2.0k / P +2.4k，平值价格ATM: C $2.44 / P $2.30 ｜ ATM IV 101.4%，净 delta 敞口 -451k shares
Top ΔOI: P 105 +2,132 ｜ P 103 +1,872
仓位参考: Max Pain 97 ｜ Call Wall 100（-4.0%，弱）（OI 7.7k） ｜ Put Wall 105（+0.8%，弱）（OI 2.5k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 101.4%｜历史 Rank 86%（近端代理）｜IV/RV 1.27×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 451,456 股

📆 12-18 Forward Structure
存量OI: C 145.8k / P 66.9k，今日变化ΔOI: C +0.7k / P +2.3k，平值价格ATM: C $5.15 / P $4.85 ｜ ATM IV 84.8%，净 delta 敞口 -49k shares
仓位参考: Max Pain 117 ｜ Call Wall 100（-4.0%，弱）（OI 3.2k） ｜ Put Wall 110（+5.6%，弱）（OI 7.8k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 84.8%｜历史 Rank 86%（近端代理）｜IV/RV 1.06×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 48,805 股

📆 12-24 Forward Structure
存量OI: C 9.7k / P 9.2k，今日变化ΔOI: C +0.7k / P +2.4k，平值价格ATM: C $10.30 / P $5.10 ｜ ATM IV 80.9%，净 delta 敞口 -16k shares
仓位参考: Max Pain 105 ｜ Call Wall 110（+5.6%，弱）（OI 1.1k） ｜ Put Wall 95（-8.8%，弱）（OI 0.9k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 80.9%｜历史 Rank 86%（近端代理）｜IV/RV 1.01×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 15,683 股

12-31（MEDIUM △）Top ΔOI: 100P +293 ｜ 95P +148
12-31（MEDIUM △）仓位参考: Max Pain 110 ｜ Call Wall 110（+5.6%，弱）（OI 0.6k）

📅 事件差分（观察，非因果）: 12-11（1D）ATM IV 101.4% vs 12-18 84.8%（差 +16.6pp）——覆盖 Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-10/COIN_morning.json