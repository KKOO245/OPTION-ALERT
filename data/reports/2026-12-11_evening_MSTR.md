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


## MSTR---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
MSTR: 今开 63.94 → 收盘 60.16（-5.9%） ｜ 今日高 64.00 ｜ 低 60.13 ｜ 昨收 64.33 → 收盘 60.16（-6.5%）
Target 等待验证: 3D 收盘涨跌 <= -0.02（3D） — PENDING（评估日 ≈ 2026-12-16，窗口结束前不做对错判定）

Options: P/C成交量 0.47 | OI比 0.71 | ATM IV 108.3% | Skew 13.2pp | Term 0.93 | ExpMove ±12.0%（近端） | Rank 84%
量化视角： IV 历史高位（Rank 84%，期权偏贵）｜期限结构正常（Term 0.93）｜保护溢价显著（Skew 13.2pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.71）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.47×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.71×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-18（7D）±12.0% ｜ 12-24（13D）±16.2% ｜ 12-31（20D）±19.4% ｜ 01-08（28D）±22.6%
   ⇒ IV–VIX Spread: +85.0pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -18,051,730 | GEX Change vs 上次快照 8,752,726 | Flip: Primary Flip: 66.56（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 388 / LOW 230 / INVALID 326
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 66.56（全链重定价，覆盖 100%）
最近结构参考: Flip 67（现价低于该位 9.6%）
量化视角： 负 Gamma（1805万，无历史分位）｜负 Gamma 缓解（+875万）｜现价位于 Flip 下方 9.62%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 72（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 67（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 68.0C — Vol 25,867 | 最新价 $1.02 | OI 705→33794 (ΔOI +33089张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增33089张（+4693.5% vs前日OI），连续性待观察（方向未知）
12-18 73.0C — Vol 493 | 最新价 $0.39 | OI 2527→18990 (ΔOI +16463张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增16463张（+651.5% vs前日OI），连续性待观察（方向未知）
12-18 35.0P — Vol 9,994 | 最新价 $0.11 | OI 9868→25511 (ΔOI +15643张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增15643张（+158.5% vs前日OI），连续性待观察（方向未知）
12-18 72.0C — Vol 1,146 | 最新价 $0.49 | OI 1936→15898 (ΔOI +13962张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增13962张（+721.2% vs前日OI），连续性待观察（方向未知）
12-31 65.0C — Vol 3,053 | 最新价 $3.70 | OI 293→2744 (ΔOI +2451张) | ΔOI/Volume 80.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2451张（+836.5% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 81,608 张（Put 15,643 / Call 65,965），跨 2 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-18  C +68.1k / P +8.0k ｜ Activity HIGH ｜ 7D
12-24  C +0.5k / P +2.4k ｜ Activity MEDIUM △ ｜ 13D
12-31  C +2.9k / P +2.8k ｜ Activity HIGH ｜ 20D
01-08  C +0.2k / P +1.1k ｜ Activity HIGH ｜ 28D

📆 12-18 Forward Structure
存量OI: C 376.0k / P 267.2k，今日变化ΔOI: C +68.1k / P +8.0k，平值价格ATM: C $3.72 / P $3.50 ｜ ATM IV 108.3%，净 delta 敞口 2.6M shares
Top ΔOI: C 68 +33,089 ｜ C 73 +16,463 ｜ P 35 +15,643
仓位参考: Max Pain 72 ｜ Put Wall 60（-0.3%，弱）（OI 12.3k）
量化解读： 存量 Call 重｜ATM IV 108.3%｜历史 Rank 84%（近端代理）｜IV/RV 1.04×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 2,585,583 股

12-24（MEDIUM △）Top ΔOI: 50P +1,055 ｜ 55P +911
12-24（MEDIUM △）仓位参考: Max Pain 72 ｜ Call Wall 65（+8.0%）（OI 2.9k） ｜ Put Wall 55（-8.6%，弱）（OI 6.6k）

📆 12-31 Forward Structure
存量OI: C 23.3k / P 47.5k，今日变化ΔOI: C +2.9k / P +2.8k，平值价格ATM: C $6.00 / P $5.68 ｜ ATM IV 103.5%，净 delta 敞口 120k shares
Top ΔOI: C 65 +2,451 ｜ P 45 +1,499 ｜ P 40 +764
仓位参考: Max Pain 80 ｜ Call Wall 65（+8.0%，弱）（OI 2.7k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 103.5%｜历史 Rank 84%（近端代理）｜IV/RV 0.99×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 119,718 股

📆 01-08 Forward Structure
存量OI: C 12.4k / P 20.3k，今日变化ΔOI: C +0.2k / P +1.1k，平值价格ATM: C $7.25 / P $6.32 ｜ ATM IV 100.6%，净 delta 敞口 -21k shares
Top ΔOI: P 50 +332
仓位参考: Max Pain 65 ｜ Call Wall 65（+8.0%）（OI 5.6k） ｜ Put Wall 65（+8.0%，弱）（OI 1.6k）
量化解读： 存量 Put 重｜ATM IV 100.6%｜历史 Rank 84%（近端代理）｜IV/RV 0.96×（近似）｜净 delta 敞口 负 20,582 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 1（? put_buy_confirmation）
验证状态: N=118 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=118）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-11/MSTR_evening.json