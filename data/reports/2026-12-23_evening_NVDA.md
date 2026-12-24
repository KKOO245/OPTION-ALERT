# 期权晚报 2026-12-23（快照 21:00 ET）

📊 市场环境

SPY $734.44 ｜ QQQ $677.26
VIX 15.68 ↓9.6%（5D -34.0%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 48.7（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-24 01:04） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-23 08:30　【高】Personal Spending MoM　预测 0.3 ｜ 实际 0.4 ｜ 前值 0.2　✅ 今日已公布
- 周三 12-23 08:30　【高】PCE 物价 Price Index MoM　预测 0.2 ｜ 实际 0.2 ｜ 前值 0.3　✅ 今日已公布
- 周三 12-23 08:30　【高】Personal Income MoM　预测 0.3 ｜ 实际 0.3 ｜ 前值 0.8　✅ 今日已公布
- 周三 12-23 08:30　【高】GDP 增速 Rate QoQ Final　预测 4.3 ｜ 实际 4.3 ｜ 前值 2.2　✅ 今日已公布
- 周三 12-23 08:30　【高】耐用品订单 Orders MoM　预测 -0.6 ｜ 实际 -1.6 ｜ 前值 0.2　✅ 今日已公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-24 139C ΔOI -8,190（距现价 -1.3%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-28 137C ΔOI +10,460 占该期限总 OI 12.4%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## NVDA---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
NVDA: 今开 133.91 → 收盘 140.81（+5.2%） ｜ 今日高 141.15 ｜ 低 133.61 ｜ 昨收 134.93 → 收盘 140.81（+4.4%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.47 | OI比 0.44 | ATM IV 42.0% | Skew -2.1pp | Term 1.45 | ExpMove ±0.0%（近端） | Rank 44%
量化视角： IV 中性（Rank 44%）｜期限结构正常偏陡（Term 1.45）｜Put 保护异常便宜（Skew -2.1pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.44）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.47×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.44×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-24（1D）±0.0% ｜ 12-28（5D）±3.0% ｜ 12-30（7D）±4.3% ｜ 12-31（8D）±0.0%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 355,116,772 | GEX Change vs 上次快照 145,574,210 | Flip: Primary Flip: 133.10（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 98%（带内） ｜ IV 有效性: VALID 865 / LOW 316 / INVALID 1557
结构观察区: Primary Flip 133.10（全链重定价，覆盖 98%）
最近结构参考: Flip 133（现价高于该位 5.8%）
量化视角： 正 Gamma（3.55亿，无历史分位）｜正 Gamma 增强（+1.46亿）｜现价位于 Flip 上方 5.79%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 133（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 133（全链重定价，覆盖 98%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-24 240.0C — Vol 41 | 最新价 $0.01 | OI 4058→29388 (ΔOI +25330张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增25330张（+624.2% vs前日OI），连续性待观察（方向未知）
12-28 137.0C — Vol 15,053 | 最新价 $4.58 | OI 276→10736 (ΔOI +10460张) | ΔOI/Volume 69.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增10460张（+3789.9% vs前日OI），连续性待观察（方向未知）
12-31 143.0C — Vol 11,439 | 最新价 $2.63 | OI 3490→13125 (ΔOI +9635张) | ΔOI/Volume 84.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9635张（+276.1% vs前日OI），连续性待观察（方向未知）
12-31 137.0C — Vol 11,321 | 最新价 $5.85 | OI 1794→11362 (ΔOI +9568张) | ΔOI/Volume 84.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9568张（+533.3% vs前日OI），连续性待观察（方向未知）
12-31 140.0C — Vol 28,702 | 最新价 $4.00 | OI 18318→26908 (ΔOI +8590张) | ΔOI/Volume 29.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8590张（+46.9% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 63,583 张（Put 0 / Call 63,583），跨 3 个期限——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +29.9k / P +12.4k ｜ Activity MEDIUM △ ｜ 1D
12-28  C +13.5k / P +9.9k ｜ Activity HIGH ｜ 5D
12-30  C +6.7k / P +13.0k ｜ Activity HIGH ｜ 7D
12-31  C +38.3k / P +29.7k ｜ Activity HIGH ｜ 8D

📆 12-24 Forward Structure
存量OI: C 571.4k / P 252.0k，今日变化ΔOI: C +29.9k / P +12.4k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 37.8%，净 delta 敞口 825k shares
Top ΔOI: C 139 -8,190 ｜ C 140 +7,108
仓位参考: Max Pain 133 ｜ Call Wall 145（+3.0%，弱）（OI 42.0k） ｜ Put Wall 130（-7.7%，弱）（OI 15.9k）
量化解读： 存量 Call 重｜ATM IV 37.8%｜历史 Rank 44%（近端代理）｜IV/RV 0.51×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 825,247 股

📆 12-28 Forward Structure
存量OI: C 55.5k / P 29.0k，今日变化ΔOI: C +13.5k / P +9.9k，平值价格ATM: C $2.06 / P $2.20 ｜ ATM IV 32.1%，净 delta 敞口 974k shares
Top ΔOI: C 137 +10,460 ｜ C 140 -3,956
仓位参考: Max Pain 135 ｜ Call Wall 137（-2.7%，弱）（OI 10.7k） ｜ Put Wall 130（-7.7%，弱）（OI 2.0k）
量化解读： 存量 Call 重｜ATM IV 32.1%｜历史 Rank 44%（近端代理）｜IV/RV 0.43×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 973,584 股

📆 12-30 Forward Structure
存量OI: C 33.3k / P 29.8k，今日变化ΔOI: C +6.7k / P +13.0k，平值价格ATM: C $3.00 / P $3.12 ｜ ATM IV 39.2%，净 delta 敞口 257k shares
Top ΔOI: C 138 +1,756
仓位参考: Max Pain 135 ｜ Call Wall 140（-0.6%，弱）（OI 4.1k） ｜ Put Wall 135（-4.1%，弱）（OI 3.6k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 39.2%｜历史 Rank 44%（近端代理）｜IV/RV 0.53×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 257,070 股

📆 12-31 Forward Structure
存量OI: C 454.8k / P 228.3k，今日变化ΔOI: C +38.3k / P +29.7k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 57.0%，净 delta 敞口 1.9M shares
Top ΔOI: C 143 +9,635 ｜ C 137 +9,568 ｜ C 140 +8,590
仓位参考: Max Pain 133 ｜ Call Wall 150（+6.5%，弱）（OI 37.4k） ｜ Put Wall 130（-7.7%，弱）（OI 13.4k）
量化解读： 存量 Call 重｜ATM IV 57.0%｜历史 Rank 44%（近端代理）｜IV/RV 0.77×（近似）｜净 delta 敞口 正 1,908,655 股

📅 事件差分（观察，非因果）: 12-24（1D）ATM IV 37.8% vs 12-28 32.1%（差 +5.7pp）——覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-23/NVDA_evening.json