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
🔴 **事件差分**: 12-24（1D）ATM IV 50.8% vs 12-28 29.6%（差 +21.1pp），覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-24 157C ΔOI +27,487（距现价 +1.7%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-24 157C ΔOI +27,487 占该期限总 OI 10.4%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## SPCX---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SPCX: 今开 153.99 → 收盘 154.91（+0.6%） ｜ 今日高 159.89 ｜ 低 152.02 ｜ 昨收 150.35 → 收盘 154.91（+3.0%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.43 | OI比 0.48 | ATM IV 47.0% | Skew -2.4pp | Term 1.03 | ExpMove ±0.2%（近端） | Rank 18%
量化视角： IV 历史低位（Rank 18%，期权偏便宜）｜期限结构正常（Term 1.03）｜Put 保护异常便宜（Skew -2.4pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.48）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.43×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.48×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-24（1D）±0.2% ｜ 12-28（5D）±2.8% ｜ 12-30（7D）±3.8% ｜ 12-31（8D）±0.0%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 233,196,725 | GEX Change vs 上次快照 -52,678,359 | Flip: Primary Flip: 146.04（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 98%（带内） ｜ IV 有效性: VALID 550 / LOW 231 / INVALID 1543
结构观察区: Primary Flip 146.04（全链重定价，覆盖 98%）
Call Wall 160（弱结构｜现价低于该位 3.2%）
最近结构参考: Call Wall 160（现价低于该位 3.2%）
量化视角： 正 Gamma（2.33亿，无历史分位）｜正 Gamma 减弱（5268万）｜现价位于 Flip 上方 6.07%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 146（MaxPain，仅结算参考）；上方 160（Call Wall，弱结构）。
• Gamma 区域：切换参考 146（全链重定价，覆盖 98%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-24 157.5C — Vol 53,394 | 最新价 $0.50 | OI 7980→35467 (ΔOI +27487张) | ΔOI/Volume 51.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增27487张（+344.4% vs前日OI），连续性待观察（方向未知）
12-24 160.0C — Vol 77,026 | 最新价 $0.17 | OI 22851→45943 (ΔOI +23092张) | ΔOI/Volume 30.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增23092张（+101.0% vs前日OI），连续性待观察（方向未知）
12-28 140.0P — Vol 490 | 最新价 $0.04 | OI 462→10516 (ΔOI +10054张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增10054张（+2176.2% vs前日OI），连续性待观察（方向未知）
12-28 145.0P — Vol 648 | 最新价 $0.10 | OI 434→10277 (ΔOI +9843张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9843张（+2268.0% vs前日OI），连续性待观察（方向未知）
01-08 160.0C — Vol 2,324 | 最新价 $2.80 | OI 4344→13621 (ΔOI +9277张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9277张（+213.6% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 79,753 张（Put 19,897 / Call 59,856），跨 3 个期限｜彩票/名义 1 档（价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +56.3k / P +5.3k ｜ Activity HIGH ｜ 1D
12-28  C +3.8k / P +21.9k ｜ Activity HIGH ｜ 5D
12-30  C +2.8k / P +0.8k ｜ Activity HIGH ｜ 7D
12-31  C +7.9k / P +4.2k ｜ Activity HIGH ｜ 8D

📆 12-24 Forward Structure
存量OI: C 178.8k / P 85.3k，今日变化ΔOI: C +56.3k / P +5.3k，平值价格ATM: C $0.28 / P $0.00 ｜ ATM IV 50.8%，净 delta 敞口 1.2M shares
Top ΔOI: C 157 +27,487 ｜ C 160 +23,092 ｜ C 155 +2,674
仓位参考: Max Pain 146 ｜ Call Wall 160（+3.3%，弱）（OI 45.9k） ｜ Put Wall 140（-9.6%，弱）（OI 7.8k）
量化解读： 存量 Call 重｜ATM IV 50.8%｜历史 Rank 18%（近端代理）｜IV/RV 1.43×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 1,173,463 股

📆 12-28 Forward Structure
存量OI: C 19.4k / P 27.0k，今日变化ΔOI: C +3.8k / P +21.9k，平值价格ATM: C $2.11 / P $2.20 ｜ ATM IV 29.6%，净 delta 敞口 138k shares
Top ΔOI: P 140 +10,054 ｜ P 145 +9,843 ｜ C 150 +1,289
仓位参考: Max Pain 145 ｜ Call Wall 160（+3.3%，弱）（OI 3.3k） ｜ Put Wall 140（-9.6%，弱）（OI 10.5k）
量化解读： 存量 Put 重｜ATM IV 29.6%｜历史 Rank 18%（近端代理）｜IV/RV 0.84×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 138,262 股

📆 12-30 Forward Structure
存量OI: C 6.8k / P 2.8k，今日变化ΔOI: C +2.8k / P +0.8k，平值价格ATM: C $2.97 / P $2.87 ｜ ATM IV 33.8%，净 delta 敞口 141k shares
Top ΔOI: C 160 +927 ｜ C 150 +583 ｜ C 152 +534
仓位参考: Max Pain 147 ｜ Call Wall 160（+3.3%）（OI 1.6k） ｜ Put Wall 145（-6.4%，弱）（OI 0.3k）
量化解读： 存量 Call 重｜ATM IV 33.8%｜历史 Rank 18%（近端代理）｜IV/RV 0.95×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 140,600 股

📆 12-31 Forward Structure
存量OI: C 97.0k / P 87.9k，今日变化ΔOI: C +7.9k / P +4.2k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 91.2%，净 delta 敞口 265k shares
Top ΔOI: C 160 +2,207 ｜ P 149 +1,139 ｜ C 157 +946
仓位参考: Max Pain 142 ｜ Call Wall 150（-3.2%）（OI 16.9k） ｜ Put Wall 143（-7.7%，弱）（OI 6.2k）
量化解读： 存量两侧均衡｜ATM IV 91.2%｜历史 Rank 18%（近端代理）｜IV/RV 2.57×（近似）｜净 delta 敞口 正 265,319 股

📅 事件差分（观察，非因果）: 12-24（1D）ATM IV 50.8% vs 12-28 29.6%（差 +21.1pp）——覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-23/SPCX_evening.json