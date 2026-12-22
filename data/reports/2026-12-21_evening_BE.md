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
🟡 **近现价集中开仓**: 12-24 220C ΔOI +1,066（距现价 +4.4%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## BE---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
BE: 今开 217.20 → 收盘 210.72（-3.0%） ｜ 今日高 218.20 ｜ 低 206.46 ｜ 昨收 212.87 → 收盘 210.72（-1.0%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.86 | OI比 0.85 | ATM IV 76.1% | Skew 0.3pp | Term 0.92 | ExpMove ±5.3%（近端） | Rank 30%
量化视角： IV 中性（Rank 30%）｜期限结构正常（Term 0.92）｜保护溢价薄（Skew 0.3pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.86×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.85×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-24（3D）±5.3% ｜ 12-31（10D）±9.0% ｜ 01-08（18D）±12.6% ｜ 01-15（25D）±15.2%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 7,900,140 | GEX Change vs 上次快照 1,207,816 | Flip: Primary Flip: 196.36（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 98%（带内） ｜ IV 有效性: VALID 404 / LOW 153 / INVALID 317
结构观察区: Primary Flip 196.36（全链重定价，覆盖 98%）
Call Wall 220（弱结构｜现价低于该位 4.2%）
最近结构参考: Call Wall 220（现价低于该位 4.2%）
量化视角： 正 Gamma（790万，无历史分位）｜正 Gamma 增强（+121万）｜现价位于 Flip 上方 7.32%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 190（MaxPain，仅结算参考）；上方 220（Call Wall，弱结构）。
• Gamma 区域：切换参考 196（全链重定价，覆盖 98%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-24 185.0C — Vol 15 | 最新价 $23.70 | OI 542→1694 (ΔOI +1152张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1152张（+212.6% vs前日OI），连续性待观察（方向未知）
12-24 220.0C — Vol 2,737 | 最新价 $2.36 | OI 1761→2827 (ΔOI +1066张) | ΔOI/Volume 39.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1066张（+60.5% vs前日OI），连续性待观察（方向未知）
01-15 250.0C — Vol 602 | 最新价 $4.20 | OI 6715→7075 (ΔOI +360张) | ΔOI/Volume 59.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增360张（+5.4% vs前日OI），连续性待观察（方向未知）
01-15 210.0P — Vol 248 | 最新价 $15.60 | OI 1876→2225 (ΔOI +349张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增349张（+18.6% vs前日OI），值得跟踪（方向未知）
12-24 200.0P — Vol 1,570 | 最新价 $1.85 | OI 670→996 (ΔOI +326张) | ΔOI/Volume 20.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增326张（+48.7% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 3,253 张（Put 675 / Call 2,578），跨 2 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $1M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +5.2k / P +2.6k ｜ Activity HIGH ｜ 3D
12-31  C +0.7k / P +0.2k ｜ Activity MEDIUM △ ｜ 10D
01-08  C +0.5k / P +0.2k ｜ Activity HIGH ｜ 18D
01-15  C +1.0k / P +0.1k ｜ Activity HIGH ｜ 25D

📆 12-24 Forward Structure
存量OI: C 23.3k / P 19.9k，今日变化ΔOI: C +5.2k / P +2.6k，平值价格ATM: C $5.90 / P $5.30 ｜ ATM IV 76.1%，净 delta 敞口 160k shares
Top ΔOI: C 185 +1,152 ｜ C 220 +1,066 ｜ P 200 +326
仓位参考: Max Pain 190 ｜ Call Wall 220（+4.4%，弱）（OI 2.8k） ｜ Put Wall 200（-5.1%，弱）（OI 1.0k）
量化解读： 存量两侧均衡｜ATM IV 76.1%｜历史 Rank 30%（近端代理）｜IV/RV 0.65×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 160,115 股

12-31（MEDIUM △）Top ΔOI: 210C +83 ｜ 212C +67
12-31（MEDIUM △）仓位参考: Max Pain 190 ｜ Call Wall 220（+4.4%，弱）（OI 1.2k） ｜ Put Wall 200（-5.1%，弱）（OI 0.4k）

📆 01-08 Forward Structure
存量OI: C 5.1k / P 3.5k，今日变化ΔOI: C +0.5k / P +0.2k，平值价格ATM: C $13.44 / P $13.10 ｜ ATM IV 69.8%，净 delta 敞口 15k shares
Top ΔOI: C 180 +125 ｜ P 190 -46
仓位参考: Max Pain 195 ｜ Call Wall 210（-0.3%，弱）（OI 0.6k） ｜ Put Wall 190（-9.8%，弱）（OI 0.4k）
量化解读： 存量 Call 重｜ATM IV 69.8%｜历史 Rank 30%（近端代理）｜IV/RV 0.60×（近似）｜净 delta 敞口 正 15,346 股

📆 01-15 Forward Structure
存量OI: C 167.7k / P 181.5k，今日变化ΔOI: C +1.0k / P +0.1k，平值价格ATM: C $16.50 / P $15.60 ｜ ATM IV 72.2%，净 delta 敞口 -9k shares
Top ΔOI: C 250 +360 ｜ P 210 +349 ｜ C 200 -223
仓位参考: Max Pain 170 ｜ Call Wall 200（-5.1%，弱）（OI 8.5k） ｜ Put Wall 220（+4.4%，弱）（OI 4.2k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 72.2%｜历史 Rank 30%（近端代理）｜IV/RV 0.62×（近似）｜净 delta 敞口 负 8,836 股

📅 事件差分（观察，非因果）: 12-24（3D）ATM IV 76.1% vs 12-31 69.6%（差 +6.5pp）——覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-21/BE_evening.json