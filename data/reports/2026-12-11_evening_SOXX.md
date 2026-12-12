# 期权晚报 2026-12-11（快照 21:00 ET）

📊 市场环境

SPY $705.29 ｜ QQQ $640.57
VIX 23.25 ↓11.4%（5D +7.3%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 24.5（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-12 01:04） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览: 今日无重点项（机械检查 highlight_v1）

📌 周末待办：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull


## SOXX---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SOXX: 今开 130.10 → 收盘 133.75（+2.8%） ｜ 今日高 134.69 ｜ 低 128.76 ｜ 昨收 128.74 → 收盘 133.75（+3.9%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-18，窗口结束前不做对错判定）

Options: P/C成交量 0.85 | OI比 0.65 | ATM IV 66.2% | Skew 9.7pp | Term 0.87 | ExpMove ±7.0%（近端） | Rank 91%
量化视角： IV 历史高位（Rank 91%，期权偏贵）｜期限结构倒挂（Term 0.87，近月 IV 高于远月）｜保护溢价显著（Skew 9.7pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.65）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.85×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.65×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-18（7D）±7.0% ｜ 12-24（13D）±9.0% ｜ 12-31（20D）±10.7% ｜ 01-08（28D）±12.2%
   ⇒ IV–VIX Spread: +42.9pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -19,082,850 | GEX Change vs 上次快照 16,633,347 | Flip: Primary Flip: 137.53（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 514 / LOW 334 / INVALID 342
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 137.53（全链重定价，覆盖 99%）
最近结构参考: Flip 138（现价低于该位 2.7%）
量化视角： 负 Gamma（1908万，无历史分位）｜负 Gamma 缓解（+1663万）｜现价位于 Flip 下方 2.75%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 145（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 138（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 115.0P — Vol 1,336 | 最新价 $2.95 | OI 5531→10302 (ΔOI +4771张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4771张（+86.3% vs前日OI），连续性待观察（方向未知）
01-15 120.0P — Vol 2,730 | 最新价 $4.29 | OI 7109→9027 (ΔOI +1918张) | ΔOI/Volume 70.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1918张（+27.0% vs前日OI），连续性待观察（方向未知）
12-31 120.0P — Vol 92 | 最新价 $2.50 | OI 429→1098 (ΔOI +669张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增669张（+155.9% vs前日OI），连续性待观察（方向未知）
12-18 136.0C — Vol 111 | 最新价 $3.70 | OI 331→716 (ΔOI +385张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增385张（+116.3% vs前日OI），值得跟踪（方向未知）
12-18 140.0C — Vol 834 | 最新价 $2.18 | OI 10912→11268 (ΔOI +356张) | ΔOI/Volume 42.7% | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增356张（+3.3% vs前日OI），值得跟踪（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 8,099 张（Put 7,358 / Call 741），跨 3 个期限｜有实质成本保护 3 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-18  C -1.1k / P -8.7k ｜ Activity HIGH ｜ 7D
12-24  C +0.3k / P -0.2k ｜ Activity MEDIUM △ ｜ 13D
12-31  C -17 / P +0.8k ｜ Activity MEDIUM △ ｜ 20D
01-08  C +0.3k / P -0.5k ｜ Activity MEDIUM △ ｜ 28D

📆 12-18 Forward Structure
存量OI: C 301.9k / P 196.6k，今日变化ΔOI: C -1.1k / P -8.7k，平值价格ATM: C $4.68 / P $4.70 ｜ ATM IV 66.2%，净 delta 敞口 254k shares
Top ΔOI: P 125 -2,966 ｜ P 120 -2,614 ｜ P 130 -2,017
仓位参考: Max Pain 145 ｜ Put Wall 130（-2.8%，弱）（OI 13.1k）
量化解读： 存量 Call 重｜ATM IV 66.2%｜历史 Rank 91%（近端代理）｜IV/RV 0.78×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 254,192 股

12-24（MEDIUM △）Top ΔOI: 140P -287 ｜ 145C +120
12-24（MEDIUM △）仓位参考: Max Pain 131 ｜ Call Wall 139（+3.9%）（OI 15.0k）

12-31（MEDIUM △）Top ΔOI: 120P +669 ｜ 144P +69
12-31（MEDIUM △）仓位参考: Max Pain 140 ｜ Call Wall 140（+4.7%，弱）（OI 3.3k） ｜ Put Wall 135（+0.9%）（OI 15.4k）

01-08（MEDIUM △）Top ΔOI: 120P -599
01-08（MEDIUM △）仓位参考: Max Pain 136 ｜ Call Wall 141（+5.4%，弱）（OI 0.2k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 3 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-11/SOXX_evening.json