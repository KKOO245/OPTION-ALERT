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
🟡 **近现价集中开仓**: 12-24 217C ΔOI +531（距现价 -0.0%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## BE---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
BE: 今开 204.16 → 收盘 217.51（+6.5%） ｜ 今日高 217.51 ｜ 低 201.08 ｜ 昨收 207.01 → 收盘 217.51（+5.1%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.71 | OI比 0.90 | ATM IV 73.0% | Skew -0.1pp | Term 0.99 | ExpMove ±3.0%（近端） | Rank 27%
量化视角： IV 中性（Rank 27%）｜期限结构正常（Term 0.99）｜Put 保护异常便宜（Skew -0.1pp，Put IV < Call IV）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.71×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.90×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-24（1D）±3.0% ｜ 12-31（8D）±7.9% ｜ 01-08（16D）±11.7% ｜ 01-15（23D）±14.5%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 12,462,960 | GEX Change vs 上次快照 4,869,763 | Flip: Primary Flip: 204.28（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 94%（带内） ｜ IV 有效性: VALID 416 / LOW 180 / INVALID 278
结构观察区: Primary Flip 204.28（全链重定价，覆盖 94%）
Call Wall 220（弱结构｜现价低于该位 1.1%）
最近结构参考: Call Wall 220（现价低于该位 1.1%）
量化视角： 正 Gamma（1246万，无历史分位）｜正 Gamma 增强（+487万）｜现价位于 Flip 上方 6.48%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 200（MaxPain，仅结算参考）；上方 220（Call Wall，弱结构）。
• Gamma 区域：切换参考 204（全链重定价，覆盖 94%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-24 210.0P — Vol 333 | 最新价 $6.25 | OI 613→1634 (ΔOI +1021张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1021张（+166.6% vs前日OI），连续性待观察（方向未知）
12-31 345.0C — Vol 8 | 最新价 $0.02 | OI 3585→4461 (ΔOI +876张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增876张（+24.4% vs前日OI），连续性待观察（方向未知）
12-24 200.0P — Vol 1,079 | 最新价 $1.89 | OI 996→1627 (ΔOI +631张) | ΔOI/Volume 58.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增631张（+63.4% vs前日OI），连续性待观察（方向未知）
12-24 205.0P — Vol 2,376 | 最新价 $3.65 | OI 299→804 (ΔOI +505张) | ΔOI/Volume 21.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增505张（+168.9% vs前日OI），连续性待观察（方向未知）
12-24 225.0C — Vol 703 | 最新价 $0.44 | OI 880→1274 (ΔOI +394张) | ΔOI/Volume 56.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增394张（+44.8% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 3,427 张（Put 2,157 / Call 1,270），跨 2 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $1M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +1.1k / P +0.9k ｜ Activity MEDIUM △ ｜ 1D
12-31  C +1.2k / P +0.8k ｜ Activity HIGH ｜ 8D
01-08  C +0.4k / P +0.4k ｜ Activity HIGH ｜ 16D
01-15  C +0.9k / P +2.4k ｜ Activity HIGH ｜ 23D

📆 12-24 Forward Structure
存量OI: C 26.8k / P 24.2k，今日变化ΔOI: C +1.1k / P +0.9k，平值价格ATM: C $3.10 / P $3.35 ｜ ATM IV 73.0%，净 delta 敞口 104k shares
Top ΔOI: C 217 +531 ｜ C 212 +448 ｜ P 202 +371
仓位参考: Max Pain 200 ｜ Call Wall 220（+1.1%，弱）（OI 2.7k） ｜ Put Wall 210（-3.5%，弱）（OI 1.6k）
量化解读： 存量两侧均衡｜ATM IV 73.0%｜历史 Rank 27%（近端代理）｜IV/RV 0.71×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 104,417 股

📆 12-31 Forward Structure
存量OI: C 20.9k / P 10.2k，今日变化ΔOI: C +1.2k / P +0.8k，平值价格ATM: C $8.20 / P $8.90 ｜ ATM IV 65.8%，净 delta 敞口 40k shares
Top ΔOI: C 210 +279 ｜ C 220 +253
仓位参考: Max Pain 195 ｜ Call Wall 220（+1.1%，弱）（OI 1.7k） ｜ Put Wall 200（-8.1%，弱）（OI 0.7k）
量化解读： 存量 Call 重｜ATM IV 65.8%｜历史 Rank 27%（近端代理）｜IV/RV 0.64×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 39,591 股

📆 01-08 Forward Structure
存量OI: C 5.7k / P 4.2k，今日变化ΔOI: C +0.4k / P +0.4k，平值价格ATM: C $11.85 / P $13.50 ｜ ATM IV 69.3%，净 delta 敞口 16k shares
Top ΔOI: C 210 +156 ｜ P 200 +107
仓位参考: Max Pain 200 ｜ Call Wall 210（-3.5%，弱）（OI 0.7k） ｜ Put Wall 215（-1.2%，弱）（OI 0.3k）
量化解读： 存量 Call 重｜ATM IV 69.3%｜历史 Rank 27%（近端代理）｜IV/RV 0.68×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 15,923 股

📆 01-15 Forward Structure
存量OI: C 168.7k / P 181.7k，今日变化ΔOI: C +0.9k / P +2.4k，平值价格ATM: C $15.00 / P $16.50 ｜ ATM IV 72.8%，净 delta 敞口 4k shares
Top ΔOI: P 200 +1,140 ｜ P 170 +340
仓位参考: Max Pain 170 ｜ Call Wall 200（-8.1%，弱）（OI 8.9k） ｜ Put Wall 200（-8.1%，弱）（OI 4.8k）
量化解读： 存量两侧均衡｜ATM IV 72.8%｜历史 Rank 27%（近端代理）｜IV/RV 0.71×（近似）｜净 delta 敞口 正 4,248 股

📅 事件差分（观察，非因果）: 12-24（1D）ATM IV 73.0% vs 12-31 65.8%（差 +7.3pp）——覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-23/BE_evening.json