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
🟡 **事件差分**: 12-24 ATM IV 38.6% vs 12-28 26.3%（差 +12.3pp）
   ⇒ 覆盖事件的期限隐含波动相对相邻期限偏高（观察，非因果）
🟡 **近现价集中开仓**: 12-28 77C ΔOI +39（距现价 -0.2%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-30 69P ΔOI +153 占该期限总 OI 13.7%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## GDX---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
GDX: 今开 75.65 → 收盘 77.18（+2.0%） ｜ 今日高 77.46 ｜ 低 75.57 ｜ 昨收 76.05 → 收盘 77.18（+1.5%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.67 | OI比 0.67 | ATM IV 41.6% | Skew -20.8pp | Term 0.97 | ExpMove ±1.5%（近端） | Rank 58%
量化视角： IV 中性（Rank 58%）｜期限结构正常（Term 0.97）｜Put 保护异常便宜（Skew -20.8pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.67）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.67×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.67×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-24（1D）±1.5% ｜ 12-28（5D）±2.7% ｜ 12-30（7D）±4.0% ｜ 12-31（8D）±4.4%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 67,234,198 | GEX Change vs 上次快照 27,711,064 | Flip: Primary Flip: 75.45（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 94%（带内） ｜ IV 有效性: VALID 490 / LOW 220 / INVALID 566
结构观察区: Primary Flip 75.45（全链重定价，覆盖 94%）
Put Wall 74（弱结构｜现价高于该位 4.3%） | Call Wall 80（现价低于该位 3.5%）
最近结构参考: Flip 75（现价高于该位 2.3%）
量化视角： 正 Gamma（6723万，无历史分位）｜正 Gamma 增强（+2771万）｜现价位于 Flip 上方 2.29%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 74（Put Wall，弱结构） / 76（MaxPain，仅结算参考）；上方 80（Call Wall）。
• Gamma 区域：切换参考 75（全链重定价，覆盖 94%）。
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

12-24  C +0.5k / P -80 ｜ Activity LOW ｜ 1D
12-28  C +92 / P +0.1k ｜ Activity HIGH ｜ 5D
12-30  C +69 / P +0.2k ｜ Activity HIGH ｜ 7D
12-31  C +0.8k / P +0.9k ｜ Activity MEDIUM △ ｜ 8D

📆 12-24 Forward Structure
存量OI: C 91.3k / P 11.2k，今日变化ΔOI: C +0.5k / P -80，平值价格ATM: C $0.73 / P $0.40 ｜ ATM IV 38.6%，净 delta 敞口 47k shares
Top ΔOI: C 82 +200 ｜ P 73 +192 ｜ C 80 +183
仓位参考: Max Pain 77 ｜ Call Wall 78（+1.1%，弱）（OI 15.5k） ｜ Put Wall 80（+3.7%，弱）（OI 2.4k）
量化解读： 存量 Call 重｜ATM IV 38.6%｜历史 Rank 58%（近端代理）｜IV/RV 1.11×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 47,422 股

📆 12-28 Forward Structure
存量OI: C 0.7k / P 0.8k，今日变化ΔOI: C +92 / P +0.1k，平值价格ATM: C $1.18 / P $0.93 ｜ ATM IV 26.3%，净 delta 敞口 2k shares
Top ΔOI: P 75 +51 ｜ C 77 +39 ｜ P 70 +35
仓位参考: Max Pain 77 ｜ Call Wall 78（+1.1%，弱）（OI 0.1k） ｜ Put Wall 75（-2.8%）（OI 0.3k）
量化解读： 存量两侧均衡｜ATM IV 26.3%｜历史 Rank 58%（近端代理）｜IV/RV 0.76×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 2,155 股

📆 12-30 Forward Structure
存量OI: C 0.6k / P 0.6k，今日变化ΔOI: C +69 / P +0.2k，平值价格ATM: C $1.45 / P $1.65 ｜ ATM IV 36.3%，净 delta 敞口 2k shares
Top ΔOI: C 80 +32 ｜ P 73 +31
仓位参考: Max Pain 76 ｜ Call Wall 82（+6.2%，弱）（OI 0.2k） ｜ Put Wall 76（-1.5%，弱）（OI 0.2k）
量化解读： 存量两侧均衡｜ATM IV 36.3%｜历史 Rank 58%（近端代理）｜IV/RV 1.05×（近似）｜净 delta 敞口 正 1,985 股

12-31（MEDIUM △）Top ΔOI: 70P +576 ｜ 84C +332
12-31（MEDIUM △）仓位参考: Max Pain 78 ｜ Call Wall 80（+3.7%，弱）（OI 4.8k） ｜ Put Wall 75（-2.8%，弱）（OI 3.5k）

📅 事件差分（观察，非因果）: 12-24（1D）ATM IV 38.6% vs 12-28 26.3%（差 +12.3pp）——覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-23/GDX_evening.json