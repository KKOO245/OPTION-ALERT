# 期权晚报 2026-12-23（快照 16:40 ET）

📊 市场环境

SPY $734.44 ｜ QQQ $677.26
VIX 15.68 ↓7.8%（5D -38.3%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 48.7（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-23 21:40） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-23 08:30　【高】Personal Spending MoM　预测 0.3 ｜ 实际 0.4 ｜ 前值 0.2　✅ 今日已公布
- 周三 12-23 08:30　【高】PCE 物价 Price Index MoM　预测 0.2 ｜ 实际 0.2 ｜ 前值 0.3　✅ 今日已公布
- 周三 12-23 08:30　【高】Personal Income MoM　预测 0.3 ｜ 实际 0.3 ｜ 前值 0.8　✅ 今日已公布
- 周三 12-23 08:30　【高】GDP 增速 Rate QoQ Final　预测 4.3 ｜ 实际 4.3 ｜ 前值 2.2　✅ 今日已公布
- 周三 12-23 08:30　【高】耐用品订单 Orders MoM　预测 -0.6 ｜ 实际 -1.6 ｜ 前值 0.2　✅ 今日已公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-24 260P ΔOI +5,145（距现价 -2.5%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## IWM---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
IWM: 今开 265.82 → 收盘 266.77（+0.4%） ｜ 今日高 266.98 ｜ 低 264.57 ｜ 昨收 265.58 → 收盘 266.77（+0.4%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.85 | OI比 1.05 | ATM IV 12.3% | Skew -4.9pp | Term 1.20 | ExpMove ±0.5%（近端） | Rank 90%
量化视角： IV 历史高位（Rank 90%，期权偏贵）｜期限结构正常偏陡（Term 1.20）｜Put 保护异常便宜（Skew -4.9pp，Put IV < Call IV）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.85×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 1.05×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-24（1D）±0.5% ｜ 12-28（5D）±0.8% ｜ 12-29（6D）±1.0% ｜ 12-30（7D）±1.2%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -354,224,433 | GEX Change vs 上次快照 83,220,536 | Flip: Primary Flip: 270.33（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 95%（带内） ｜ IV 有效性: VALID 1016 / LOW 297 / INVALID 2393
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 270.33（全链重定价，覆盖 95%）
Put Wall 250（弱结构｜现价高于该位 6.7%） | Call Wall 280（弱结构｜现价低于该位 4.7%）
最近结构参考: Flip 270（现价低于该位 1.3%）
量化视角： 负 Gamma（3.54亿，无历史分位）｜负 Gamma 缓解（+8322万）｜现价位于 Flip 下方 1.32%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 250（Put Wall，弱结构） / 265（MaxPain，仅结算参考）；上方 280（Call Wall，弱结构）。
• Gamma 区域：切换参考 270（全链重定价，覆盖 95%）。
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

12-24  C +5.4k / P +10.3k ｜ Activity HIGH ｜ 1D
12-28  C +1.1k / P +1.1k ｜ Activity HIGH ｜ 5D
12-29  C +0.4k / P +1.6k ｜ Activity HIGH ｜ 6D
12-30  C +1.1k / P +1.7k ｜ Activity HIGH ｜ 7D

📆 12-24 Forward Structure
存量OI: C 81.9k / P 118.8k，今日变化ΔOI: C +5.4k / P +10.3k，平值价格ATM: C $0.76 / P $0.58 ｜ ATM IV 12.6%，净 delta 敞口 144k shares
Top ΔOI: P 260 +5,145 ｜ P 264 +2,596 ｜ C 270 +1,887
仓位参考: Max Pain 265 ｜ Call Wall 291（+9.1%，弱）（OI 9.4k） ｜ Put Wall 260（-2.5%，弱）（OI 15.5k）
量化解读： 存量 Put 重｜ATM IV 12.6%｜历史 Rank 90%（近端代理）｜IV/RV 0.63×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 144,364 股

📆 12-28 Forward Structure
存量OI: C 7.8k / P 12.9k，今日变化ΔOI: C +1.1k / P +1.1k，平值价格ATM: C $1.18 / P $1.00 ｜ ATM IV 8.7%，净 delta 敞口 71k shares
Top ΔOI: P 265 +715 ｜ C 267 +420 ｜ C 262 +308
仓位参考: Max Pain 266 ｜ Call Wall 267（+0.1%，弱）（OI 1.2k） ｜ Put Wall 263（-1.4%，弱）（OI 2.1k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 8.7%｜历史 Rank 90%（近端代理）｜IV/RV 0.43×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 71,326 股

📆 12-29 Forward Structure
存量OI: C 9.2k / P 5.0k，今日变化ΔOI: C +0.4k / P +1.6k，平值价格ATM: C $1.38 / P $1.26 ｜ ATM IV 10.1%，净 delta 敞口 -3k shares
Top ΔOI: P 262 +1,007 ｜ P 254 +223 ｜ C 275 +178
仓位参考: Max Pain 262 ｜ Call Wall 276（+3.5%，弱）（OI 1.7k） ｜ Put Wall 262（-1.8%，弱）（OI 1.1k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 10.1%｜历史 Rank 90%（近端代理）｜IV/RV 0.50×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 3,297 股

📆 12-30 Forward Structure
存量OI: C 4.9k / P 5.0k，今日变化ΔOI: C +1.1k / P +1.7k，平值价格ATM: C $1.65 / P $1.54 ｜ ATM IV 11.0%，净 delta 敞口 38k shares
Top ΔOI: P 266 +507 ｜ P 248 +437 ｜ P 246 +430
仓位参考: Max Pain 266 ｜ Call Wall 267（+0.1%，弱）（OI 0.5k） ｜ Put Wall 266（-0.3%，弱）（OI 0.6k）
量化解读： 存量两侧均衡｜ATM IV 11.0%｜历史 Rank 90%（近端代理）｜IV/RV 0.55×（近似）｜净 delta 敞口 正 38,498 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-23/IWM_evening.json