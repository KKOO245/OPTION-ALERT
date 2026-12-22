# 期权晨报 2026-12-22（快照 10:20 ET）

📊 市场环境

SPY $728.38 ｜ QQQ $667.53
VIX 17.99 ↑5.8%（5D -29.2%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 44.1（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-22 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-23 08:30　【高】Personal Spending MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】PCE 物价 Price Index MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】Personal Income MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.7
- 周三 12-23 08:30　【高】GDP 增速 Rate QoQ Final　预测 4.3 ｜ 实际 待公布 ｜ 前值 2.2
- 周三 12-23 08:30　【高】耐用品订单 Orders MoM　预测 -0.6 ｜ 实际 待公布 ｜ 前值 0.2

🔍 重点速览
🟡 **事件差分**: 12-23 ATM IV 56.9% vs 12-24 46.7%（差 +10.3pp）
   ⇒ 覆盖事件的期限隐含波动相对相邻期限偏高（观察，非因果）
🟡 **近现价集中开仓**: 12-28 140C ΔOI +9,578（距现价 +3.1%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-28 140C ΔOI +9,578 占该期限总 OI 15.7%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## NVDA---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
NVDA  昨收 141.44 → 今开 134.91（-4.6%） | 较昨收变动（含盘初走势） ｜ 今日高 136.45 ｜ 低 133.89

Options: P/C成交量 0.70 | OI比 0.43 | ATM IV 56.9% | Skew 1.8pp | Term 1.19 | ExpMove ±2.7%（近端） | Rank 78%
量化视角： IV 历史高位（Rank 78%，期权偏贵）｜期限结构正常偏陡（Term 1.19）｜保护溢价薄（Skew 1.8pp）｜存量 Call 偏重（OI比 0.43）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.70×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.43×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-23（1D）±2.7% ｜ 12-24（2D）±0.0% ｜ 12-28（6D）±4.3% ｜ 12-30（8D）±5.5%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 151,125,428 | GEX Change vs 上次快照 -148,310,315 | Flip: Primary Flip: 131.22（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 838 / LOW 292 / INVALID 1692
结构观察区: Primary Flip 131.22（全链重定价，覆盖 99%）
最近结构参考: Flip 131（现价高于该位 3.5%）
量化视角： 正 Gamma（1.51亿，无历史分位）｜正 Gamma 减弱（1.48亿）｜现价位于 Flip 上方 3.47%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 137（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 131（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 190.0C — Vol 52,782 | 最新价 $0.26 | OI 64319→105380 (ΔOI +41061张) | ΔOI/Volume 77.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增41061张（+63.8% vs前日OI），连续性待观察（方向未知）
12-23 245.0C — Vol 29,501 | 最新价 $0.01 | OI 0→29501 (ΔOI +29501张) | ΔOI/Volume 100.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增29501张（前日OI缺失），连续性待观察（方向未知）
12-23 240.0C — Vol 15,112 | 最新价 $0.01 | OI 0→15112 (ΔOI +15112张) | ΔOI/Volume 100.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增15112张（前日OI缺失），连续性待观察（方向未知）
12-24 150.0C — Vol 51,728 | 最新价 $0.41 | OI 26993→40480 (ΔOI +13487张) | ΔOI/Volume 26.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增13487张（+50.0% vs前日OI），连续性待观察（方向未知）
12-24 155.0C — Vol 22,173 | 最新价 $0.17 | OI 16833→27102 (ΔOI +10269张) | ΔOI/Volume 46.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增10269张（+61.0% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 109,430 张（Put 0 / Call 109,430），跨 3 个期限——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-23  C +108.9k / P +50.9k ｜ Activity HIGH ｜ 1D
12-24  C +58.0k / P +23.6k ｜ Activity HIGH ｜ 2D
12-28  C +19.4k / P +6.7k ｜ Activity HIGH ｜ 6D
12-30  C +8.5k / P +4.6k ｜ Activity HIGH ｜ 8D

📆 12-23 Forward Structure
存量OI: C 213.6k / P 92.4k，今日变化ΔOI: C +108.9k / P +50.9k，平值价格ATM: C $1.59 / P $2.08 ｜ ATM IV 56.9%，净 delta 敞口 -2.1M shares
仓位参考: Max Pain 137 ｜ Call Wall 140（+3.1%，弱）（OI 10.9k） ｜ Put Wall 135（-0.6%，弱）（OI 6.9k）
量化解读： 存量 Call 重｜ATM IV 56.9%｜历史 Rank 78%（近端代理）｜IV/RV 0.78×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 2,055,643 股

📆 12-24 Forward Structure
存量OI: C 541.5k / P 239.7k，今日变化ΔOI: C +58.0k / P +23.6k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 46.7%，净 delta 敞口 -1.4M shares
Top ΔOI: C 150 +13,487 ｜ C 155 +10,269
仓位参考: Max Pain 133 ｜ Call Wall 145（+6.8%，弱）（OI 47.5k） ｜ Put Wall 130（-4.3%，弱）（OI 14.6k）
量化解读： 存量 Call 重｜ATM IV 46.7%｜历史 Rank 78%（近端代理）｜IV/RV 0.64×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 1,435,773 股

📆 12-28 Forward Structure
存量OI: C 41.9k / P 19.1k，今日变化ΔOI: C +19.4k / P +6.7k，平值价格ATM: C $2.73 / P $3.10 ｜ ATM IV 41.1%，净 delta 敞口 60k shares
Top ΔOI: C 140 +9,578
仓位参考: Max Pain 135 ｜ Call Wall 140（+3.1%）（OI 11.4k） ｜ Put Wall 130（-4.3%，弱）（OI 1.6k）
量化解读： 存量 Call 重｜ATM IV 41.1%｜历史 Rank 78%（近端代理）｜IV/RV 0.57×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 60,147 股

📆 12-30 Forward Structure
存量OI: C 26.5k / P 16.8k，今日变化ΔOI: C +8.5k / P +4.6k，平值价格ATM: C $3.70 / P $3.80 ｜ ATM IV 45.9%，净 delta 敞口 -90k shares
Top ΔOI: P 137 +2,406 ｜ C 145 +1,559
仓位参考: Max Pain 135 ｜ Call Wall 145（+6.8%，弱）（OI 2.6k） ｜ Put Wall 135（-0.6%，弱）（OI 3.2k）
量化解读： 存量 Call 重｜ATM IV 45.9%｜历史 Rank 78%（近端代理）｜IV/RV 0.63×（近似）｜净 delta 敞口 负 90,289 股

📅 事件差分（观察，非因果）: 12-23（1D）ATM IV 56.9% vs 12-24 46.7%（差 +10.3pp）——覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-22/NVDA_morning.json