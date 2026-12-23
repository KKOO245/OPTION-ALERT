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
🟡 **近现价集中开仓**: 12-23 265C ΔOI +2,517（距现价 -0.2%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## IWM---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
IWM: 今开 266.96 → 收盘 265.58（-0.5%） ｜ 今日高 267.21 ｜ 低 264.78 ｜ 昨收 267.59 → 收盘 265.58（-0.8%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 1.18 | OI比 0.80 | ATM IV 17.4% | Skew 1.9pp | Term 0.93 | ExpMove ±0.7%（近端） | Rank 15%
量化视角： IV 历史低位（Rank 15%，期权偏便宜）｜期限结构正常（Term 0.93）｜保护溢价薄（Skew 1.9pp）｜⚠️ 重点观察：存量 Call 重（OI比 0.80）+ 当日成交偏 Put（P/C量 1.18）——结构背离，买/卖方向不可观测——观察点，非方向信号
   ⇒ Put/Call Volume: 1.18×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.80×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-23（1D）±0.7% ｜ 12-24（2D）±0.9% ｜ 12-28（6D）±1.2% ｜ 12-29（7D）±1.3%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -404,375,106 | GEX Change vs 上次快照 -440,607 | Flip: Primary Flip: 270.63（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 96%（带内） ｜ IV 有效性: VALID 1090 / LOW 223 / INVALID 2227
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 270.63（全链重定价，覆盖 96%）
Put Wall 250（弱结构｜现价高于该位 6.2%） | Call Wall 280（弱结构｜现价低于该位 5.2%）
最近结构参考: Flip 271（现价低于该位 1.9%）
量化视角： 负 Gamma（4.04亿，无历史分位）｜负 Gamma 加深（44万）｜现价位于 Flip 下方 1.87%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 250（Put Wall，弱结构） / 265（MaxPain，仅结算参考）；上方 280（Call Wall，弱结构）。
• Gamma 区域：切换参考 271（全链重定价，覆盖 96%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 262.0P — Vol 871 | 最新价 $2.76 | OI 1385→36784 (ΔOI +35399张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增35399张（+2555.9% vs前日OI），连续性待观察（方向未知）
12-31 260.0P — Vol 14,224 | 最新价 $0.78 | OI 37226→46298 (ΔOI +9072张) | ΔOI/Volume 63.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9072张（+24.4% vs前日OI），连续性待观察（方向未知）
01-15 250.0P — Vol 3,581 | 最新价 $0.95 | OI 135045→140124 (ΔOI +5079张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增5079张（+3.8% vs前日OI），值得跟踪（方向未知）
01-15 245.0P — Vol 18,520 | 最新价 $0.63 | OI 50121→55112 (ΔOI +4991张) | ΔOI/Volume 26.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4991张（+10.0% vs前日OI），连续性待观察（方向未知）
12-31 250.0P — Vol 9,251 | 最新价 $0.12 | OI 36062→40940 (ΔOI +4878张) | ΔOI/Volume 52.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4878张（+13.5% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 59,419 张（Put 59,419 / Call 0），跨 2 个期限｜近端保护（2 档，距现价 ≤5%，权利金合计约 $10M，买/卖方向不可观测）｜多期限 Put 集中加仓呈尾部对冲特征（买/卖方向不可观测）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-23  C +5.7k / P +3.2k ｜ Activity HIGH ｜ 1D
12-24  C +8.1k / P +1.6k ｜ Activity HIGH ｜ 2D
12-28  C +1.1k / P +1.7k ｜ Activity HIGH ｜ 6D
12-29  C +1.3k / P +0.7k ｜ Activity HIGH ｜ 7D

📆 12-23 Forward Structure
存量OI: C 16.7k / P 13.4k，今日变化ΔOI: C +5.7k / P +3.2k，平值价格ATM: C $0.83 / P $1.14 ｜ ATM IV 17.4%，净 delta 敞口 69k shares
Top ΔOI: C 265 +2,517 ｜ C 266 +1,640 ｜ P 267 +1,112
仓位参考: Max Pain 265 ｜ Call Wall 265（-0.2%）（OI 4.4k） ｜ Put Wall 267（+0.5%，弱）（OI 1.7k）
量化解读： 存量 Call 重｜ATM IV 17.4%｜历史 Rank 15%（近端代理）｜IV/RV 0.87×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 69,069 股

📆 12-24 Forward Structure
存量OI: C 76.6k / P 108.5k，今日变化ΔOI: C +8.1k / P +1.6k，平值价格ATM: C $1.09 / P $1.27 ｜ ATM IV 15.3%，净 delta 敞口 -239k shares
Top ΔOI: C 273 +3,385 ｜ P 253 -2,281 ｜ P 263 -2,101
仓位参考: Max Pain 265 ｜ Call Wall 291（+9.6%，弱）（OI 9.4k） ｜ Put Wall 260（-2.1%，弱）（OI 10.4k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 15.3%｜历史 Rank 15%（近端代理）｜IV/RV 0.76×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 239,411 股

📆 12-28 Forward Structure
存量OI: C 6.7k / P 11.9k，今日变化ΔOI: C +1.1k / P +1.7k，平值价格ATM: C $1.52 / P $1.57 ｜ ATM IV 11.6%，净 delta 敞口 -55k shares
Top ΔOI: P 269 +345 ｜ C 275 +317 ｜ P 242 +284
仓位参考: Max Pain 266 ｜ Call Wall 270（+1.7%，弱）（OI 0.9k） ｜ Put Wall 263（-1.0%，弱）（OI 2.1k）
量化解读： 存量 Put 重｜ATM IV 11.6%｜历史 Rank 15%（近端代理）｜IV/RV 0.58×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 54,815 股

📆 12-29 Forward Structure
存量OI: C 8.8k / P 3.4k，今日变化ΔOI: C +1.3k / P +0.7k，平值价格ATM: C $1.59 / P $1.79 ｜ ATM IV 12.7%，净 delta 敞口 -10k shares
Top ΔOI: C 272 +325 ｜ C 275 +293 ｜ P 267 +245
仓位参考: Max Pain 262 ｜ Call Wall 276（+3.9%，弱）（OI 1.7k） ｜ Put Wall 240（-9.6%）（OI 0.9k）
量化解读： 存量 Call 重｜ATM IV 12.7%｜历史 Rank 15%（近端代理）｜IV/RV 0.63×（近似）｜净 delta 敞口 负 9,792 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-22/IWM_evening.json