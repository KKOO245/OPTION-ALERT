# 期权晚报 2026-12-22（快照 21:01 ET）

📊 市场环境

SPY $728.70 ｜ QQQ $nan
VIX 17.35 ↑2.1%（5D -31.7%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 44.1（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-23 01:04） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-23 08:30　【高】Personal Spending MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】PCE 物价 Price Index MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】Personal Income MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.7
- 周三 12-23 08:30　【高】GDP 增速 Rate QoQ Final　预测 4.3 ｜ 实际 待公布 ｜ 前值 2.2
- 周三 12-23 08:30　【高】耐用品订单 Orders MoM　预测 -0.6 ｜ 实际 待公布 ｜ 前值 0.2

🔍 重点速览
🟡 **近现价集中开仓**: 12-23 77C ΔOI +665（距现价 +1.2%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-30 76P ΔOI +190 占该期限总 OI 22.2%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## GDX---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
GDX: 今开 75.49 → 收盘 76.05（+0.7%） ｜ 今日高 77.16 ｜ 低 75.34 ｜ 昨收 76.47 → 收盘 76.05（-0.5%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.17 | OI比 0.89 | ATM IV 43.0% | Skew -0.6pp | Term 0.97 | ExpMove ±1.9%（近端） | Rank 62%
量化视角： IV 中性（Rank 62%）｜期限结构正常（Term 0.97）｜Put 保护异常便宜（Skew -0.6pp，Put IV < Call IV）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.17×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.89×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-23（1D）±1.9% ｜ 12-24（2D）±2.5% ｜ 12-28（6D）±3.6% ｜ 12-30（8D）±4.6%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 21,821,600 | GEX Change vs 上次快照 -7,844,449 | Flip: Primary Flip: 75.41（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 98%（带内） ｜ IV 有效性: VALID 491 / LOW 207 / INVALID 558
结构观察区: Primary Flip 75.41（全链重定价，覆盖 98%）
Put Wall 74（弱结构｜现价高于该位 2.8%） | Call Wall 80（现价低于该位 4.9%）
最近结构参考: Flip 75（现价高于该位 0.8%）
量化视角： 正 Gamma（2182万，无历史分位）｜正 Gamma 减弱（784万）｜现价位于 Flip 上方 0.84%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 74（Put Wall，弱结构）；上方 77（MaxPain，仅结算参考） / 80（Call Wall）。
• Gamma 区域：切换参考 75（全链重定价，覆盖 98%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 80.0C — Vol 5,044 | 最新价 $1.86 | OI 82528→90142 (ΔOI +7614张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增7614张（+9.2% vs前日OI），值得跟踪（方向未知）
01-15 76.0P — Vol 167 | 最新价 $3.12 | OI 4007→5900 (ΔOI +1893张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1893张（+47.2% vs前日OI），连续性待观察（方向未知）
12-31 67.0P — Vol 1 | 最新价 $0.05 | OI 1673→3454 (ΔOI +1781张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1781张（+106.5% vs前日OI），连续性待观察（方向未知）
12-31 70.0P — Vol 580 | 最新价 $0.27 | OI 1980→3733 (ΔOI +1753张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1753张（+88.5% vs前日OI），连续性待观察（方向未知）
12-31 85.0C — Vol 13 | 最新价 $0.14 | OI 823→1906 (ΔOI +1083张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1083张（+131.6% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 14,124 张（Put 5,427 / Call 8,697），跨 2 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $1M，买/卖方向不可观测）｜远端彩票/名义（1 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-23  C +1.5k / P +1.5k ｜ Activity HIGH ｜ 1D
12-24  C +1.1k / P -0.6k ｜ Activity HIGH ｜ 2D
12-28  C +0.3k / P +0.3k ｜ Activity MEDIUM △ ｜ 6D
12-30  C +0.2k / P +0.2k ｜ Activity HIGH ｜ 8D

📆 12-23 Forward Structure
存量OI: C 4.6k / P 4.1k，今日变化ΔOI: C +1.5k / P +1.5k，平值价格ATM: C $0.75 / P $0.66 ｜ ATM IV 43.0%，净 delta 敞口 7k shares
Top ΔOI: C 77 +665 ｜ P 75 +612 ｜ C 78 +435
仓位参考: Max Pain 77 ｜ Call Wall 79（+3.9%）（OI 2.3k） ｜ Put Wall 73（-4.0%）（OI 2.2k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 43.0%｜历史 Rank 62%（近端代理）｜IV/RV 1.23×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 6,680 股

📆 12-24 Forward Structure
存量OI: C 90.8k / P 11.3k，今日变化ΔOI: C +1.1k / P -0.6k，平值价格ATM: C $1.00 / P $0.90 ｜ ATM IV 43.5%，净 delta 敞口 60k shares
Top ΔOI: C 80 +620 ｜ P 70 -578 ｜ P 76 +239
仓位参考: Max Pain 77 ｜ Call Wall 78（+2.6%，弱）（OI 15.4k） ｜ Put Wall 80（+5.2%，弱）（OI 2.6k）
量化解读： 存量 Call 重｜ATM IV 43.5%｜历史 Rank 62%（近端代理）｜IV/RV 1.24×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 60,319 股

12-28（MEDIUM △）Top ΔOI: 78C +85 ｜ 75C +79
12-28（MEDIUM △）仓位参考: Max Pain 77 ｜ Call Wall 78（+2.6%，弱）（OI 0.1k） ｜ Put Wall 75（-1.4%）（OI 0.2k）

📆 12-30 Forward Structure
存量OI: C 0.5k / P 0.4k，今日变化ΔOI: C +0.2k / P +0.2k，平值价格ATM: C $1.62 / P $1.87 ｜ ATM IV 37.8%，净 delta 敞口 -6k shares
Top ΔOI: P 76 +190 ｜ C 80 +102 ｜ C 78 +23
仓位参考: Max Pain 77 ｜ Call Wall 80（+5.2%，弱）（OI 0.1k） ｜ Put Wall 76（-0.1%）（OI 0.2k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 37.8%｜历史 Rank 62%（近端代理）｜IV/RV 1.08×（近似）｜净 delta 敞口 负 5,971 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-22/GDX_evening.json