# 期权晨报 2026-12-22（快照 10:20 ET）

📊 市场环境

SPY $728.38 ｜ QQQ $667.64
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
🟡 **事件差分**: 12-24 ATM IV 98.5% vs 12-31 86.9%（差 +11.5pp）
   ⇒ 覆盖事件的期限隐含波动相对相邻期限偏高（观察，非因果）
🟡 **近现价集中开仓**: 12-31 58P ΔOI +8,746（距现价 -1.6%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## MSTR---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
MSTR  昨收 57.98 → 今开 58.13（+0.3%） | 较昨收变动（含盘初走势） ｜ 今日高 60.55 ｜ 低 57.92

Options: P/C成交量 0.80 | OI比 0.63 | ATM IV 98.5% | Skew 3.1pp | Term 0.90 | ExpMove ±6.1%（近端） | Rank 74%
量化视角： IV 中性（Rank 74%）｜期限结构正常（Term 0.90）｜保护溢价中性（Skew 3.1pp）｜存量 Call 偏重（OI比 0.63）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.80×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.63×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-24（2D）±6.1% ｜ 12-31（9D）±11.3% ｜ 01-08（17D）±16.5% ｜ 01-15（24D）±18.6%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 36,827,465 | GEX Change vs 上次快照 7,108,153 | Flip: Primary Flip: 55.73（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 540 / LOW 200 / INVALID 252
结构观察区: Primary Flip 55.73（全链重定价，覆盖 100%）
Call Wall 60（弱结构｜现价低于该位 1.7%）
最近结构参考: Call Wall 60（现价低于该位 1.7%）
量化视角： 正 Gamma（3683万，无历史分位）｜正 Gamma 增强（+711万）｜现价位于 Flip 上方 5.82%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 56（MaxPain，仅结算参考）；上方 60（Call Wall，弱结构）。
• Gamma 区域：切换参考 56（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 53.0P — Vol 11,372 | 最新价 $1.60 | OI 183→11344 (ΔOI +11161张) | ΔOI/Volume 98.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增11161张（+6098.9% vs前日OI），连续性待观察（方向未知）
12-31 58.0P — Vol 9,232 | 最新价 $3.50 | OI 652→9398 (ΔOI +8746张) | ΔOI/Volume 94.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8746张（+1341.4% vs前日OI），连续性待观察（方向未知）
12-31 65.0C — Vol 7,865 | 最新价 $1.18 | OI 4510→10408 (ΔOI +5898张) | ΔOI/Volume 75.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5898张（+130.8% vs前日OI），连续性待观察（方向未知）
12-31 215.0C — Vol 4,000 | 最新价 $0.01 | OI 178→4160 (ΔOI +3982张) | ΔOI/Volume 99.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3982张（+2237.1% vs前日OI），连续性待观察（方向未知）
01-15 35.0P — Vol 3,871 | 最新价 $0.50 | OI 5749→8177 (ΔOI +2428张) | ΔOI/Volume 62.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2428张（+42.2% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 32,215 张（Put 22,335 / Call 9,880），跨 2 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $5M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +16.1k / P +6.4k ｜ Activity MEDIUM △ ｜ 2D
12-31  C +11.8k / P +29.3k ｜ Activity HIGH ｜ 9D
01-08  C +1.4k / P +2.6k ｜ Activity HIGH ｜ 17D
01-15  C +3.8k / P +8.8k ｜ Activity MEDIUM △ ｜ 24D

📆 12-24 Forward Structure
存量OI: C 224.1k / P 140.9k，今日变化ΔOI: C +16.1k / P +6.4k，平值价格ATM: C $1.72 / P $1.86 ｜ ATM IV 98.5%，净 delta 敞口 534k shares
Top ΔOI: C 60 +1,990
仓位参考: Max Pain 56 ｜ Call Wall 60（+1.7%，弱）（OI 31.9k） ｜ Put Wall 55（-6.7%，弱）（OI 12.8k）
量化解读： 存量 Call 重｜ATM IV 98.5%｜历史 Rank 74%（近端代理）｜IV/RV 1.09×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 533,825 股

📆 12-31 Forward Structure
存量OI: C 48.4k / P 118.7k，今日变化ΔOI: C +11.8k / P +29.3k，平值价格ATM: C $3.39 / P $3.28 ｜ ATM IV 86.9%，净 delta 敞口 -436k shares
Top ΔOI: P 53 +11,161 ｜ P 58 +8,746 ｜ C 65 +5,898
仓位参考: Max Pain 65 ｜ Put Wall 58（-1.6%，弱）（OI 9.4k）
量化解读： 存量 Put 重｜ATM IV 86.9%｜历史 Rank 74%（近端代理）｜IV/RV 0.97×（近似）｜净 delta 敞口 负 435,736 股

📆 01-08 Forward Structure
存量OI: C 19.5k / P 39.3k，今日变化ΔOI: C +1.4k / P +2.6k，平值价格ATM: C $4.75 / P $5.00 ｜ ATM IV 89.3%，净 delta 敞口 14k shares
Top ΔOI: P 50 +741 ｜ C 60 +380
仓位参考: Max Pain 65 ｜ Call Wall 60（+1.7%，弱）（OI 2.1k） ｜ Put Wall 55（-6.7%，弱）（OI 2.2k）
量化解读： 存量 Put 重｜ATM IV 89.3%｜历史 Rank 74%（近端代理）｜IV/RV 0.99×（近似）｜净 delta 敞口 正 14,005 股

01-15（MEDIUM △）Top ΔOI: 35P +2,428 ｜ 50P +1,574
01-15（MEDIUM △）仓位参考: Max Pain 80 ｜ Call Wall 60（+1.7%，弱）（OI 8.9k） ｜ Put Wall 60（+1.7%，弱）（OI 10.6k）

📅 事件差分（观察，非因果）: 12-24（2D）ATM IV 98.5% vs 12-31 86.9%（差 +11.5pp）——覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-22/MSTR_morning.json