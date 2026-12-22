# 期权晚报 2026-12-21（快照 21:35 ET）

📊 市场环境

SPY $731.48 ｜ QQQ $677.99
VIX 17.00 ↓2.2%（5D -30.9%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 40.1（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-11-23 17:05） —— 已自动降级 ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-23 08:30　【高】Personal Spending MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】PCE 物价 Price Index MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】Personal Income MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.7
- 周三 12-23 08:30　【高】GDP 增速 Rate QoQ Final　预测 4.3 ｜ 实际 待公布 ｜ 前值 2.2
- 周三 12-23 08:30　【高】耐用品订单 Orders MoM　预测 -0.6 ｜ 实际 待公布 ｜ 前值 0.2

🔍 重点速览
🟡 **近现价集中开仓**: 12-24 35C ΔOI +1,044（距现价 -2.3%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-24 35C ΔOI +1,044 占该期限总 OI 12.6%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## MP---YAHOO

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
MP: 今开 35.69 → 收盘 35.83（+0.4%） ｜ 今日高 37.37 ｜ 低 35.66 ｜ 昨收 35.11 → 收盘 35.83（+2.1%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.56 | OI比 0.76 | ATM IV 65.4% | Skew -34.6pp | Term 0.98 | ExpMove ±5.0%（近端） | Rank 45%
量化视角： IV 中性（Rank 45%）｜期限结构正常（Term 0.98）｜Put 保护异常便宜（Skew -34.6pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.76）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.56×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.76×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-24（3D）±5.0% ｜ 12-31（10D）±7.9% ｜ 01-08（18D）±17.1% ｜ 01-15（25D）±13.3%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 869,446 | GEX Change vs 上次快照 -241,941 | Flip: Primary Flip: 34.44（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 98%（带内） ｜ IV 有效性: VALID 253 / LOW 85 / INVALID 38
结构观察区: Primary Flip 34.44（全链重定价，覆盖 98%）
最近结构参考: Flip 34（现价高于该位 4.0%）
量化视角： 正 Gamma（87万，无历史分位）｜正 Gamma 减弱（24万）｜现价位于 Flip 上方 4.04%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 35（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 34（全链重定价，覆盖 98%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 35.0C — Vol 2,127 | 最新价 $3.00 | OI 3241→7437 (ΔOI +4196张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4196张（+129.5% vs前日OI），连续性待观察（方向未知）
12-24 35.0C — Vol 77 | 最新价 $1.47 | OI 46→1090 (ΔOI +1044张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1044张（+2269.6% vs前日OI），连续性待观察（方向未知）
01-15 37.0C — Vol 378 | 最新价 $1.90 | OI 1366→1950 (ΔOI +584张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增584张（+42.8% vs前日OI），连续性待观察（方向未知）
01-08 27.0P — Vol 2 | 最新价 $0.04 | OI 0→525 (ΔOI +525张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增525张（前日OI缺失），值得跟踪（方向未知）
01-22 39.0C — Vol 3 | 最新价 $1.65 | OI 53→465 (ΔOI +412张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增412张（+777.4% vs前日OI），值得跟踪（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 6,761 张（Put 525 / Call 6,236），跨 4 个期限｜远端彩票/名义（1 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +1.8k / P -0.2k ｜ Activity HIGH ｜ 3D（新行权价 C 0.1k / P 3）
12-31  C +0.9k / P +0.4k ｜ Activity HIGH ｜ 10D（新行权价 C 0.3k / P 0.1k）
01-08  C +0.3k / P +0.3k ｜ Activity HIGH ｜ 18D（新行权价 C 52 / P 0.5k）
01-15  C +4.4k / P -7.7k ｜ Activity HIGH ｜ 25D

📆 12-24 Forward Structure
存量OI: C 4.7k / P 3.6k，今日变化ΔOI: C +1.8k / P -0.2k（新行权价 C 0.1k / P 3），平值价格ATM: C $0.87 / P $0.91 ｜ ATM IV 65.4%，净 delta 敞口 127k shares
Top ΔOI: C 35 +1,044 ｜ P 42 -139 ｜ C 36 +133
仓位参考: Max Pain 35 ｜ Call Wall 35（-2.3%）（OI 1.1k）
量化解读： 存量 Call 重｜ATM IV 65.4%｜历史 Rank 45%（近端代理）｜IV/RV 1.09×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 126,849 股

📆 12-31 Forward Structure
存量OI: C 3.2k / P 1.3k，今日变化ΔOI: C +0.9k / P +0.4k（新行权价 C 0.3k / P 0.1k），平值价格ATM: C $1.44 / P $1.40 ｜ ATM IV 60.0%，净 delta 敞口 24k shares
Top ΔOI: C 38 +258 ｜ C 39 +200 ｜ C 34 +199
仓位参考: Max Pain 35 ｜ Call Wall 38（+6.1%，弱）（OI 0.3k） ｜ Put Wall 34（-5.1%，弱）（OI 0.1k）
量化解读： 存量 Call 重｜ATM IV 60.0%｜历史 Rank 45%（近端代理）｜IV/RV 1.00×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 24,488 股

📆 01-08 Forward Structure
存量OI: C 1.4k / P 1.6k，今日变化ΔOI: C +0.3k / P +0.3k（新行权价 C 52 / P 0.5k），平值价格ATM: C $2.05 / P $4.06 ｜ ATM IV 61.5%，净 delta 敞口 -8k shares
Top ΔOI: P 42 +243
仓位参考: Max Pain 39 ｜ Call Wall 37（+3.3%，弱）（OI 0.1k） ｜ Put Wall 33（-7.9%，弱）（OI 0.1k）
量化解读： 存量两侧均衡｜ATM IV 61.5%｜历史 Rank 45%（近端代理）｜IV/RV 1.02×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 8,124 股

📆 01-15 Forward Structure
存量OI: C 114.5k / P 64.7k，今日变化ΔOI: C +4.4k / P -7.7k，平值价格ATM: C $3.00 / P $1.76 ｜ ATM IV 64.6%，净 delta 敞口 911k shares
Top ΔOI: P 55 -4,835 ｜ C 35 +4,196 ｜ P 60 -2,033
仓位参考: Max Pain 40 ｜ Call Wall 35（-2.3%，弱）（OI 7.4k） ｜ Put Wall 35（-2.3%，弱）（OI 6.3k）
量化解读： 存量 Call 重｜ATM IV 64.6%｜历史 Rank 45%（近端代理）｜IV/RV 1.08×（近似）｜净 delta 敞口 正 911,118 股

📅 事件差分（观察，非因果）: 12-24（3D）ATM IV 65.4% vs 12-31 60.0%（差 +5.4pp）——覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-21/MP_evening.json