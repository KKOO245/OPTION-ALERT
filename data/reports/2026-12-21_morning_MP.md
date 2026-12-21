# 期权晨报 2026-12-21（快照 10:21 ET）

📊 市场环境

SPY $730.60 ｜ QQQ $675.48
VIX 17.79 ↑2.3%（5D -27.7%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 40.3（fear）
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
🔴 **Gamma Regime 切换**: NEGATIVE → POSITIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）
🟡 **事件差分**: 12-24 ATM IV 67.5% vs 12-31 54.1%（差 +13.3pp）
   ⇒ 覆盖事件的期限隐含波动相对相邻期限偏高（观察，非因果）
🟡 **近现价集中开仓**: 12-24 35C ΔOI +1,044（距现价 -2.2%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## MP---YAHOO

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
MP  昨收 35.11 → 今开 35.69（+1.7%） | 较昨收变动（含盘初走势） ｜ 今日高 37.37 ｜ 低 35.66

Options: P/C成交量 0.47 | OI比 0.76 | ATM IV 67.5% | Skew 9.7pp | Term 0.95 | ExpMove ±4.7%（近端） | Rank 49%
量化视角： IV 中性（Rank 49%）｜期限结构正常（Term 0.95）｜保护溢价显著（Skew 9.7pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.76）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.47×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.76×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-24（3D）±4.7% ｜ 12-31（10D）±13.8% ｜ 01-08（18D）±19.3% ｜ 01-15（25D）±14.2%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 1,111,388 | GEX Change vs 上次快照 nan | Flip: Primary Flip: 34.06（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 258 / LOW 80 / INVALID 38
结构观察区: Primary Flip 34.06（全链重定价，覆盖 100%）
最近结构参考: Flip 34（现价高于该位 5.0%）
量化视角： 正 Gamma（111万，无历史分位）｜GEX 变化（nan万）｜现价位于 Flip 上方 5.04%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 35（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 34（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 35.0C — Vol 364 | 最新价 $2.46 | OI 3241→7437 (ΔOI +4196张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4196张（+129.5% vs前日OI），连续性待观察（方向未知）
12-24 35.0C — Vol 760 | 最新价 $1.16 | OI 46→1090 (ΔOI +1044张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1044张（+2269.6% vs前日OI），连续性待观察（方向未知）
01-15 37.0C — Vol 262 | 最新价 $1.55 | OI 1366→1950 (ΔOI +584张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增584张（+42.8% vs前日OI），连续性待观察（方向未知）
01-08 27.0P — Vol 4 | 最新价 $0.10 | OI 0→525 (ΔOI +525张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增525张（前日OI缺失），值得跟踪（方向未知）
01-22 39.0C — Vol 3 | 最新价 $1.23 | OI 53→465 (ΔOI +412张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增412张（+777.4% vs前日OI），值得跟踪（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 6,761 张（Put 525 / Call 6,236），跨 4 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +1.8k / P -0.2k ｜ Activity HIGH ｜ 3D（新行权价 C 0.1k / P 3）
12-31  C +0.9k / P +0.4k ｜ Activity HIGH ｜ 10D（新行权价 C 0.3k / P 0.1k）
01-08  C +0.3k / P +0.3k ｜ Activity HIGH ｜ 18D（新行权价 C 52 / P 0.5k）
01-15  C +4.4k / P -7.7k ｜ Activity MEDIUM △ ｜ 25D

📆 12-24 Forward Structure
存量OI: C 4.7k / P 3.6k，今日变化ΔOI: C +1.8k / P -0.2k（新行权价 C 0.1k / P 3），平值价格ATM: C $0.91 / P $0.77 ｜ ATM IV 67.5%，净 delta 敞口 115k shares
Top ΔOI: C 35 +1,044 ｜ P 42 -139 ｜ C 36 +133
仓位参考: Max Pain 35 ｜ Call Wall 35（-2.2%）（OI 1.1k）
量化解读： 存量 Call 重｜ATM IV 67.5%｜历史 Rank 49%（近端代理）｜IV/RV 1.12×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 114,966 股

📆 12-31 Forward Structure
存量OI: C 3.2k / P 1.3k，今日变化ΔOI: C +0.9k / P +0.4k（新行权价 C 0.3k / P 0.1k），平值价格ATM: C $1.65 / P $3.30 ｜ ATM IV 54.1%，净 delta 敞口 22k shares
Top ΔOI: C 38 +258 ｜ C 39 +200 ｜ C 34 +199
仓位参考: Max Pain 35 ｜ Call Wall 38（+6.2%，弱）（OI 0.3k） ｜ Put Wall 34（-5.0%，弱）（OI 0.1k）
量化解读： 存量 Call 重｜ATM IV 54.1%｜历史 Rank 49%（近端代理）｜IV/RV 0.90×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 21,609 股

📆 01-08 Forward Structure
存量OI: C 1.4k / P 1.6k，今日变化ΔOI: C +0.3k / P +0.3k（新行权价 C 52 / P 0.5k），平值价格ATM: C $2.85 / P $4.06 ｜ ATM IV 64.5%，净 delta 敞口 -7k shares
Top ΔOI: P 42 +243
仓位参考: Max Pain 39 ｜ Call Wall 37（+3.4%，弱）（OI 0.1k） ｜ Put Wall 33（-7.8%，弱）（OI 0.1k）
量化解读： 存量两侧均衡｜ATM IV 64.5%｜历史 Rank 49%（近端代理）｜IV/RV 1.07×（近似）｜净 delta 敞口 负 6,656 股

01-15（MEDIUM △）Top ΔOI: 55P -4,835 ｜ 35C +4,196
01-15（MEDIUM △）仓位参考: Max Pain 40 ｜ Call Wall 35（-2.2%，弱）（OI 7.4k） ｜ Put Wall 35（-2.2%，弱）（OI 6.3k）

📅 事件差分（观察，非因果）: 12-24（3D）ATM IV 67.5% vs 12-31 54.1%（差 +13.3pp）——覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-21/MP_morning.json