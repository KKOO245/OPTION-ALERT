# 期权晨报 2026-12-23（快照 10:21 ET）

📊 市场环境

SPY $734.46 ｜ QQQ $677.26
VIX 16.75 ↓1.5%（5D -34.1%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 48.7（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-23 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-23 08:30　【高】Personal Spending MoM　预测 0.3 ｜ 实际 0.4 ｜ 前值 0.2　✅ 今日已公布
- 周三 12-23 08:30　【高】PCE 物价 Price Index MoM　预测 0.2 ｜ 实际 0.2 ｜ 前值 0.3　✅ 今日已公布
- 周三 12-23 08:30　【高】Personal Income MoM　预测 0.3 ｜ 实际 0.3 ｜ 前值 0.8　✅ 今日已公布
- 周三 12-23 08:30　【高】GDP 增速 Rate QoQ Final　预测 4.3 ｜ 实际 4.3 ｜ 前值 2.2　✅ 今日已公布
- 周三 12-23 08:30　【高】耐用品订单 Orders MoM　预测 -0.6 ｜ 实际 -1.6 ｜ 前值 0.2　✅ 今日已公布

🔍 重点速览
🔵 **期限 OI 集中**: 12-30 69P ΔOI +153 占该期限总 OI 13.7%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## GDX---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
GDX  昨收 76.05 → 今开 75.65（-0.5%） | 较昨收变动（含盘初走势） ｜ 今日高 76.75 ｜ 低 75.57

Options: P/C成交量 0.20 | OI比 0.67 | ATM IV 42.3% | Skew -3.6pp | Term 0.92 | ExpMove ±1.9%（近端） | Rank 60%
量化视角： IV 中性（Rank 60%）｜期限结构正常（Term 0.92）｜Put 保护异常便宜（Skew -3.6pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.67）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.20×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.67×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-24（1D）±1.9% ｜ 12-28（5D）±2.9% ｜ 12-30（7D）±4.7% ｜ 12-31（8D）±4.7%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 39,523,134 | GEX Change vs 上次快照 17,701,533 | Flip: Primary Flip: 75.22（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 97%（带内） ｜ IV 有效性: VALID 487 / LOW 222 / INVALID 567
结构观察区: Primary Flip 75.22（全链重定价，覆盖 97%）
Put Wall 74（弱结构｜现价高于该位 3.1%） | Call Wall 80（现价低于该位 4.6%）
最近结构参考: Flip 75（现价高于该位 1.4%）
量化视角： 正 Gamma（3952万，无历史分位）｜正 Gamma 增强（+1770万）｜现价位于 Flip 上方 1.44%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 74（Put Wall，弱结构） / 76（MaxPain，仅结算参考）；上方 80（Call Wall）。
• Gamma 区域：切换参考 75（全链重定价，覆盖 97%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 80.0C — Vol 5,044 | 最新价 $1.86 | OI 90142→92919 (ΔOI +2777张) | ΔOI/Volume 55.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2777张（+3.1% vs前日OI），连续性待观察（方向未知）
01-15 78.5C — Vol 1,581 | 最新价 $2.34 | OI 14→1579 (ΔOI +1565张) | ΔOI/Volume 99.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1565张（+11178.6% vs前日OI），连续性待观察（方向未知）
01-15 79.5C — Vol 1,005 | 最新价 $2.07 | OI 26→1023 (ΔOI +997张) | ΔOI/Volume 99.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增997张（+3834.6% vs前日OI），连续性待观察（方向未知）
01-08 80.0P — Vol 1,045 | 最新价 $4.98 | OI 1416→2399 (ΔOI +983张) | ΔOI/Volume 94.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增983张（+69.4% vs前日OI），连续性待观察（方向未知）
01-15 83.0C — Vol 1,051 | 最新价 $1.09 | OI 4714→5634 (ΔOI +920张) | ΔOI/Volume 87.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增920张（+19.5% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 7,242 张（Put 983 / Call 6,259），跨 2 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $0M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 6.4k / P 4.2k，今日成交量: C 1.3k / P 0.3k，平值价格ATM: C $0.54 / P $0.20 ｜ ATM IV 42.3%，预期波动 ±1.0%，Max Pain 76
Top ΔOI: C 78 +688 ｜ C 79 +452 ｜ C 77 +291

📆 Forward Expiration Structure

12-24  C +0.5k / P -80 ｜ Activity MEDIUM △ ｜ 1D
12-28  C +92 / P +0.1k ｜ Activity HIGH ｜ 5D
12-30  C +69 / P +0.2k ｜ Activity MEDIUM △ ｜ 7D
12-31  C +0.8k / P +0.9k ｜ Activity MEDIUM △ ｜ 8D

📆 12-24 Forward Structure
存量OI: C 91.3k / P 11.2k，今日变化ΔOI: C +0.5k / P -80，平值价格ATM: C $0.60 / P $0.81 ｜ ATM IV 39.5%，净 delta 敞口 45k shares
Top ΔOI: C 82 +200 ｜ P 73 +192 ｜ C 80 +183
仓位参考: Max Pain 77 ｜ Call Wall 78（+2.2%，弱）（OI 15.5k） ｜ Put Wall 80（+4.8%，弱）（OI 2.4k）
量化解读： 存量 Call 重｜ATM IV 39.5%｜历史 Rank 60%（近端代理）｜IV/RV 1.14×（近似）｜净 delta 敞口 正 45,122 股

📆 12-28 Forward Structure
存量OI: C 0.7k / P 0.8k，今日变化ΔOI: C +92 / P +0.1k，平值价格ATM: C $1.32 / P $0.88 ｜ ATM IV 30.7%，净 delta 敞口 311 shares
Top ΔOI: P 75 +51 ｜ C 77 +39 ｜ P 70 +35
仓位参考: Max Pain 77 ｜ Call Wall 78（+2.2%，弱）（OI 0.1k） ｜ Put Wall 75（-1.7%）（OI 0.3k）
量化解读： 存量两侧均衡｜ATM IV 30.7%｜历史 Rank 60%（近端代理）｜IV/RV 0.89×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 311 股

12-30（MEDIUM △）Top ΔOI: 69P +153 ｜ 80C +32
12-30（MEDIUM △）仓位参考: Max Pain 76 ｜ Call Wall 80（+4.8%，弱）（OI 0.2k） ｜ Put Wall 76（-0.4%，弱）（OI 0.2k）

12-31（MEDIUM △）Top ΔOI: 70P +576 ｜ 80C +222
12-31（MEDIUM △）仓位参考: Max Pain 78 ｜ Call Wall 80（+4.8%，弱）（OI 4.8k） ｜ Put Wall 72（-5.6%，弱）（OI 5.7k）

📅 事件差分（观察，非因果）: 12-24（1D）ATM IV 39.5% vs 12-28 30.7%（差 +8.8pp）——覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-23/GDX_morning.json