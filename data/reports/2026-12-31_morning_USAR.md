# 期权晨报 2026-12-31（快照 10:20 ET）

📊 市场环境

SPY $725.20 ｜ QQQ $661.77
VIX 17.55 ↑4.3%（5D +11.9%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 41.7（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-31 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览: 今日无重点项（机械检查 highlight_v1）


## USAR---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
USAR  昨收 6.63 → 今开 6.65（+0.3%） | 较昨收变动（含盘初走势） ｜ 今日高 6.86 ｜ 低 6.36

Options: P/C成交量 0.51 | OI比 0.36 | ATM IV 182.3% | Skew 6.8pp | Term 0.59 | ExpMove ±13.9%（近端） | Rank 96%
量化视角： IV 历史高位（Rank 96%，期权偏贵）｜期限结构倒挂（Term 0.59，近月 IV 高于远月）｜保护溢价显著（Skew 6.8pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.36）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.51×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.36×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 01-08（8D）±13.9% ｜ 01-15（15D）±18.3% ｜ 01-22（22D）±26.5% ｜ 01-29（29D）±27.0%
   ⇒ IV–VIX Spread: +164.8pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 22,466,867 | GEX Change vs 上次快照 1,981,972 | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 84%（带内） ｜ IV 有效性: VALID 157 / LOW 66 / INVALID 127
结构观察区: NO_CROSS
量化视角： 正 Gamma（2247万，无历史分位）｜正 Gamma 增强（+198万）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 6（MaxPain，仅结算参考）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 7.0C — Vol 12,947 | 最新价 $0.08 | OI 16717→21001 (ΔOI +4284张) | ΔOI/Volume 33.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4284张（+25.6% vs前日OI），连续性待观察（方向未知）
01-15 10.0C — Vol 5,142 | 最新价 $0.19 | OI 32418→34199 (ΔOI +1781张) | ΔOI/Volume 34.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1781张（+5.5% vs前日OI），连续性待观察（方向未知）
12-31 8.0C — Vol 4,827 | 最新价 $0.01 | OI 10436→12131 (ΔOI +1695张) | ΔOI/Volume 35.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1695张（+16.2% vs前日OI），连续性待观察（方向未知）
12-31 6.5P — Vol 5,014 | 最新价 $0.16 | OI 2219→3842 (ΔOI +1623张) | ΔOI/Volume 32.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1623张（+73.1% vs前日OI），连续性待观察（方向未知）
01-08 7.0C — Vol 3,373 | 最新价 $0.33 | OI 4796→5884 (ΔOI +1088张) | ΔOI/Volume 32.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1088张（+22.7% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 10,471 张（Put 1,623 / Call 8,848），跨 3 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 65.8k / P 23.7k，今日成交量: C 4.0k / P 2.1k，平值价格ATM: C $0.07 / P $0.20 ｜ ATM IV 182.3%，预期波动 ±4.2%，Max Pain 6
Top ΔOI: C 7 +4,284 ｜ C 5 -1,717 ｜ C 8 +1,695

📆 Forward Expiration Structure

01-08  C +1.6k / P +1.6k ｜ Activity HIGH ｜ 8D
01-15  C +3.7k / P -0.7k ｜ Activity MEDIUM △ ｜ 15D
01-22  C -0.3k / P +0.2k ｜ Activity MEDIUM △ ｜ 22D
01-29  C +12 / P +0.3k ｜ Activity MEDIUM △ ｜ 29D

📆 01-08 Forward Structure
存量OI: C 39.0k / P 9.1k，今日变化ΔOI: C +1.6k / P +1.6k，平值价格ATM: C $0.38 / P $0.51 ｜ ATM IV 109.2%，净 delta 敞口 -87k shares
Top ΔOI: C 7 +1,088 ｜ P 8 +623
仓位参考: Max Pain 6 ｜ Call Wall 7（+9.2%，弱）（OI 5.9k） ｜ Put Wall 6（-6.4%，弱）（OI 1.8k）
量化解读： 存量 Call 重｜ATM IV 109.2%｜历史 Rank 96%（近端代理）｜IV/RV 0.92×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 87,198 股

01-15（MEDIUM △）仓位参考: Max Pain 8

01-22（MEDIUM △）Top ΔOI: 7C +95
01-22（MEDIUM △）仓位参考: Max Pain 6 ｜ Call Wall 7（+9.2%，弱）（OI 1.5k） ｜ Put Wall 6.5（+1.4%，弱）（OI 0.3k）

01-29（MEDIUM △）Top ΔOI: 7C -935
01-29（MEDIUM △）仓位参考: Max Pain 6 ｜ Call Wall 6.5（+1.4%，弱）（OI 2.3k） ｜ Put Wall 6（-6.4%，弱）（OI 0.3k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime DOWN | Location ? | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 0
验证状态: N=136 ｜ OOS Lift N/A ｜ CI 下界 N/A
历史验证卡（独立Episode）: 命中率 30.9%（95% CI 21.9%-39.8%） ｜ 同标的×月基率 23.2% ｜ 超额 +7.7pp
证据等级: 观察级：与基率不可区分（不可作为信号）
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，未达验证资格（N=136）：regimes=0 < 2；OOS Lift N/A < +5pp；95% CI 下界 N/A 未 > 0；OOS 不可计算（规则冻结后数据不足）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-31/USAR_morning.json