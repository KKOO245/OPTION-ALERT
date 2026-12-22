# 期权晚报 2026-12-21（快照 21:35 ET）

📊 市场环境

SPY $731.48 ｜ QQQ $677.99
VIX 17.00 ↓2.2%（5D -30.9%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 40.1（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-22 01:04） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-23 08:30　【高】Personal Spending MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】PCE 物价 Price Index MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】Personal Income MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.7
- 周三 12-23 08:30　【高】GDP 增速 Rate QoQ Final　预测 4.3 ｜ 实际 待公布 ｜ 前值 2.2
- 周三 12-23 08:30　【高】耐用品订单 Orders MoM　预测 -0.6 ｜ 实际 待公布 ｜ 前值 0.2

🔍 重点速览
🟡 **近现价集中开仓**: 01-08 150C ΔOI +109（距现价 +1.7%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SOXX---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SOXX: 今开 147.98 → 收盘 147.52（-0.3%） ｜ 今日高 148.42 ｜ 低 144.10 ｜ 昨收 148.74 → 收盘 147.52（-0.8%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 1.14 | OI比 0.94 | ATM IV 47.0% | Skew 9.9pp | Term 0.95 | ExpMove ±3.8%（近端） | Rank 75%
量化视角： IV 历史高位（Rank 75%，期权偏贵）｜期限结构正常（Term 0.95）｜保护溢价显著（Skew 9.9pp，Put 明显贵于 Call）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 1.14×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.94×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-24（3D）±3.8% ｜ 12-31（10D）±5.9% ｜ 01-08（18D）±10.1% ｜ 01-15（25D）±4.0%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 58,949,595 | GEX Change vs 上次快照 -6,529,490 | Flip: Primary Flip: 133.17（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 95%（带内） ｜ IV 有效性: VALID 458 / LOW 283 / INVALID 381
结构观察区: Primary Flip 133.17（全链重定价，覆盖 95%）
最近结构参考: Flip 133（现价高于该位 10.8%）
量化视角： 正 Gamma（5895万，无历史分位）｜正 Gamma 减弱（653万）｜现价位于 Flip 上方 10.78%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 131（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 133（全链重定价，覆盖 95%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 150.0C — Vol 3,278 | 最新价 $5.70 | OI 26564→68507 (ΔOI +41943张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增41943张（+157.9% vs前日OI），连续性待观察（方向未知）
01-15 140.0P — Vol 13,125 | 最新价 $3.74 | OI 11423→19995 (ΔOI +8572张) | ΔOI/Volume 65.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8572张（+75.0% vs前日OI），连续性待观察（方向未知）
01-15 166.67C — Vol 67 | 最新价 $0.80 | OI 25170→32041 (ΔOI +6871张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6871张（+27.3% vs前日OI），连续性待观察（方向未知）
01-15 100.0P — Vol 446 | 最新价 $0.15 | OI 5816→7720 (ΔOI +1904张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1904张（+32.7% vs前日OI），连续性待观察（方向未知）
12-24 140.0P — Vol 1,385 | 最新价 $0.60 | OI 1105→2425 (ΔOI +1320张) | ΔOI/Volume 95.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1320张（+119.5% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 60,610 张（Put 11,796 / Call 48,814），跨 2 个期限｜有实质成本保护 1 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +1.6k / P +2.9k ｜ Activity HIGH ｜ 3D
12-31  C +0.5k / P +1.8k ｜ Activity HIGH ｜ 10D
01-08  C +0.4k / P +0.2k ｜ Activity HIGH ｜ 18D
01-15  C +49.0k / P +8.4k ｜ Activity HIGH ｜ 25D

📆 12-24 Forward Structure
存量OI: C 38.5k / P 36.2k，今日变化ΔOI: C +1.6k / P +2.9k，平值价格ATM: C $2.00 / P $3.60 ｜ ATM IV 47.0%，净 delta 敞口 41k shares
Top ΔOI: P 140 +1,320 ｜ C 140 +721 ｜ P 138 +559
仓位参考: Max Pain 131 ｜ Call Wall 139（-5.8%）（OI 15.0k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 47.0%｜历史 Rank 75%（近端代理）｜IV/RV 0.64×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 41,079 股

📆 12-31 Forward Structure
存量OI: C 20.2k / P 17.7k，今日变化ΔOI: C +0.5k / P +1.8k，平值价格ATM: C $2.92 / P $5.80 ｜ ATM IV 39.9%，净 delta 敞口 -39k shares
Top ΔOI: P 141 +240 ｜ C 156 +234
仓位参考: Max Pain 140 ｜ Call Wall 140（-5.1%，弱）（OI 3.2k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 39.9%｜历史 Rank 75%（近端代理）｜IV/RV 0.55×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 38,518 股

📆 01-08 Forward Structure
存量OI: C 5.1k / P 17.9k，今日变化ΔOI: C +0.4k / P +0.2k，平值价格ATM: C $5.20 / P $9.75 ｜ ATM IV 41.1%，净 delta 敞口 -4k shares
Top ΔOI: C 150 +109 ｜ P 165 +109 ｜ P 156 +55
仓位参考: Max Pain 140 ｜ Call Wall 145（-1.7%，弱）（OI 0.3k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 41.1%｜历史 Rank 75%（近端代理）｜IV/RV 0.56×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 3,975 股

📆 01-15 Forward Structure
存量OI: C 528.0k / P 311.9k，今日变化ΔOI: C +49.0k / P +8.4k，平值价格ATM: C $5.90 / P $0.00 ｜ ATM IV 44.2%，净 delta 敞口 1.7M shares
Top ΔOI: C 150 +41,943 ｜ P 140 +8,572 ｜ C 166 +6,871
仓位参考: Max Pain 142 ｜ Call Wall 141.67（-4.0%，弱）（OI 72.2k） ｜ Put Wall 140（-5.1%，弱）（OI 20.0k）
量化解读： 存量 Call 重｜ATM IV 44.2%｜历史 Rank 75%（近端代理）｜IV/RV 0.61×（近似）｜净 delta 敞口 正 1,714,131 股

📅 事件差分（观察，非因果）: 12-24（3D）ATM IV 47.0% vs 12-31 39.9%（差 +7.1pp）——覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-21/SOXX_evening.json