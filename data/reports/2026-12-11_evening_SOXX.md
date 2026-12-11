# 期权晚报 2026-12-11（快照 16:40 ET）

📊 市场环境

SPY $705.29 ｜ QQQ $640.57
VIX 23.25 ↓11.4%（5D +7.3%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 24.5（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-11 21:39） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览: 今日无重点项（机械检查 highlight_v1）

📌 周末待办：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull


## SOXX---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SOXX: 今开 130.10 → 收盘 133.75（+2.8%） ｜ 今日高 134.69 ｜ 低 128.76 ｜ 昨收 128.74 → 收盘 133.75（+3.9%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-18，窗口结束前不做对错判定）

Options: P/C成交量 0.88 | OI比 1.25 | ATM IV 234.9% | Skew 64.5pp | Term 0.24 | ExpMove ±7.0%（近端） | Rank 100%
量化视角： IV 历史高位（Rank 100%，期权偏贵）｜期限结构倒挂（Term 0.24，近月 IV 高于远月）｜保护溢价显著（Skew 64.5pp，Put 明显贵于 Call）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.88×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 1.25×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 12-18（7D）±7.0% ｜ 12-24（13D）±9.0% ｜ 12-31（20D）±10.7% ｜ 01-08（28D）±12.2%
   ⇒ IV–VIX Spread: +211.7pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -16,755,382 | GEX Change vs 上次快照 18,960,815 | Flip: Primary Flip: 137.36（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 95%（带内） ｜ IV 有效性: VALID 529 / LOW 362 / INVALID 629
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 137.36（全链重定价，覆盖 95%）
最近结构参考: Flip 137（现价低于该位 2.6%）
量化视角： 负 Gamma（1676万，无历史分位）｜负 Gamma 缓解（+1896万）｜现价位于 Flip 下方 2.63%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 135（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 137（全链重定价，覆盖 95%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-24 139.0C — Vol 65 | 最新价 $3.60 | OI 53→15018 (ΔOI +14965张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增14965张（+28235.8% vs前日OI），连续性待观察（方向未知）
12-24 120.0P — Vol 11 | 最新价 $2.95 | OI 3496→15058 (ΔOI +11562张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增11562张（+330.7% vs前日OI），连续性待观察（方向未知）
01-15 125.0P — Vol 12,312 | 最新价 $7.00 | OI 13736→20687 (ΔOI +6951张) | ΔOI/Volume 56.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6951张（+50.6% vs前日OI），连续性待观察（方向未知）
12-18 110.0P — Vol 344 | 最新价 $0.83 | OI 16816→21170 (ΔOI +4354张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4354张（+25.9% vs前日OI），连续性待观察（方向未知）
12-18 125.0P — Vol 7,498 | 最新价 $4.00 | OI 19745→22068 (ΔOI +2323张) | ΔOI/Volume 31.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2323张（+11.8% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 40,155 张（Put 25,190 / Call 14,965），跨 3 个期限｜有实质成本保护 3 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-18  C -1.1k / P -8.7k ｜ Activity HIGH ｜ 7D
12-24  C +0.3k / P -0.2k ｜ Activity MEDIUM △ ｜ 13D
12-31  C -17 / P +0.8k ｜ Activity MEDIUM △ ｜ 20D
01-08  C +0.3k / P -0.5k ｜ Activity MEDIUM △ ｜ 28D

📆 12-18 Forward Structure
存量OI: C 301.9k / P 196.6k，今日变化ΔOI: C -1.1k / P -8.7k，平值价格ATM: C $4.68 / P $4.70 ｜ ATM IV 66.2%，净 delta 敞口 254k shares
Top ΔOI: P 125 -2,966 ｜ P 120 -2,614 ｜ P 130 -2,017
仓位参考: Max Pain 145 ｜ Put Wall 130（-2.8%，弱）（OI 13.1k）
量化解读： 存量 Call 重｜ATM IV 66.2%｜历史 Rank 100%（近端代理）｜IV/RV 0.78×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 254,192 股

12-24（MEDIUM △）Top ΔOI: 140P -287 ｜ 145C +120
12-24（MEDIUM △）仓位参考: Max Pain 131 ｜ Call Wall 139（+3.9%）（OI 15.0k）

12-31（MEDIUM △）Top ΔOI: 120P +669 ｜ 144P +69
12-31（MEDIUM △）仓位参考: Max Pain 140 ｜ Call Wall 140（+4.7%，弱）（OI 3.3k） ｜ Put Wall 135（+0.9%）（OI 15.4k）

01-08（MEDIUM △）Top ΔOI: 120P -599
01-08（MEDIUM △）仓位参考: Max Pain 136 ｜ Call Wall 141（+5.4%，弱）（OI 0.2k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-11/SOXX_evening.json