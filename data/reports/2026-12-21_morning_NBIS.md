# 期权晨报 2026-12-21（快照 10:21 ET）

📊 市场环境

SPY $730.60 ｜ QQQ $675.50
VIX 17.79 ↑2.3%（5D -27.7%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 40.3（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-21 15:21） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-23 08:30　【高】Personal Spending MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】PCE 物价 Price Index MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】Personal Income MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.7
- 周三 12-23 08:30　【高】GDP 增速 Rate QoQ Final　预测 4.3 ｜ 实际 待公布 ｜ 前值 2.2
- 周三 12-23 08:30　【高】耐用品订单 Orders MoM　预测 -0.6 ｜ 实际 待公布 ｜ 前值 0.2

🔍 重点速览
🟡 **事件差分**: 12-24 ATM IV 107.2% vs 12-31 92.3%（差 +14.9pp）
   ⇒ 覆盖事件的期限隐含波动相对相邻期限偏高（观察，非因果）
🟡 **近现价集中开仓**: 12-24 100P ΔOI +5,447（距现价 +0.6%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## NBIS---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
NBIS  昨收 106.17 → 今开 106.22（+0.0%） | 较昨收变动（含盘初走势） ｜ 今日高 106.52 ｜ 低 98.73

Options: P/C成交量 0.50 | OI比 0.67 | ATM IV 107.2% | Skew 1.9pp | Term 0.87 | ExpMove ±8.1%（近端） | Rank 51%
量化视角： IV 中性（Rank 51%）｜期限结构倒挂（Term 0.87，近月 IV 高于远月）｜保护溢价薄（Skew 1.9pp）｜存量 Call 偏重（OI比 0.67）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.50×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.67×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-24（3D）±8.1% ｜ 12-31（10D）±12.5% ｜ 01-08（18D）±7.9% ｜ 01-15（25D）±20.0%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 3,622,464 | GEX Change vs 上次快照 -3,764,724 | Flip: Primary Flip: 94.46（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 461 / LOW 99 / INVALID 236
结构观察区: Primary Flip 94.46（全链重定价，覆盖 100%）
最近结构参考: Flip 94（现价高于该位 5.2%）
量化视角： 正 Gamma（362万，无历史分位）｜正 Gamma 减弱（376万）｜现价位于 Flip 上方 5.23%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 100（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 94（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-24 100.0P — Vol 13,121 | 最新价 $2.07 | OI 1736→7183 (ΔOI +5447张) | ΔOI/Volume 41.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5447张（+313.8% vs前日OI），连续性待观察（方向未知）
01-15 40.0P — Vol 5,100 | 最新价 $0.12 | OI 5935→8374 (ΔOI +2439张) | ΔOI/Volume 47.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2439张（+41.1% vs前日OI），连续性待观察（方向未知）
01-15 160.0C — Vol 1,877 | 最新价 $0.85 | OI 7097→8785 (ΔOI +1688张) | ΔOI/Volume 89.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1688张（+23.8% vs前日OI），连续性待观察（方向未知）
12-31 100.0C — Vol 2,388 | 最新价 $9.75 | OI 1387→2948 (ΔOI +1561张) | ΔOI/Volume 65.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1561张（+112.5% vs前日OI），连续性待观察（方向未知）
12-24 110.0C — Vol 4,715 | 最新价 $3.01 | OI 4400→5613 (ΔOI +1213张) | ΔOI/Volume 25.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1213张（+27.6% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 12,348 张（Put 7,886 / Call 4,462），跨 3 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $1M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +5.8k / P +7.1k ｜ Activity HIGH ｜ 3D
12-31  C +3.5k / P +0.9k ｜ Activity HIGH ｜ 10D
01-08  C +1.6k / P +0.5k ｜ Activity HIGH ｜ 18D
01-15  C +3.0k / P +3.5k ｜ Activity HIGH ｜ 25D

📆 12-24 Forward Structure
存量OI: C 36.1k / P 24.1k，今日变化ΔOI: C +5.8k / P +7.1k，平值价格ATM: C $4.14 / P $3.90 ｜ ATM IV 107.2%，净 delta 敞口 -244k shares
Top ΔOI: P 100 +5,447 ｜ C 110 +1,213
仓位参考: Max Pain 100 ｜ Call Wall 100（+0.6%，弱）（OI 2.0k） ｜ Put Wall 100（+0.6%）（OI 7.2k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 107.2%｜历史 Rank 51%（近端代理）｜IV/RV 0.92×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 244,141 股

📆 12-31 Forward Structure
存量OI: C 25.4k / P 13.2k，今日变化ΔOI: C +3.5k / P +0.9k，平值价格ATM: C $6.45 / P $6.00 ｜ ATM IV 92.3%，净 delta 敞口 85k shares
Top ΔOI: C 100 +1,561 ｜ P 104 +508
仓位参考: Max Pain 100 ｜ Call Wall 100（+0.6%，弱）（OI 2.9k） ｜ Put Wall 90（-9.5%，弱）（OI 0.5k）
量化解读： 存量 Call 重｜ATM IV 92.3%｜历史 Rank 51%（近端代理）｜IV/RV 0.79×（近似）｜净 delta 敞口 正 85,446 股

📆 01-08 Forward Structure
存量OI: C 8.7k / P 4.4k，今日变化ΔOI: C +1.6k / P +0.5k，平值价格ATM: C $0.00 / P $7.82 ｜ ATM IV 93.1%，净 delta 敞口 10k shares
Top ΔOI: P 90 +290 ｜ C 105 +187
仓位参考: Max Pain 95 ｜ Call Wall 105（+5.6%，弱）（OI 1.8k） ｜ Put Wall 90（-9.5%）（OI 1.1k）
量化解读： 存量 Call 重｜ATM IV 93.1%｜历史 Rank 51%（近端代理）｜IV/RV 0.80×（近似）｜净 delta 敞口 正 10,464 股

📆 01-15 Forward Structure
存量OI: C 267.9k / P 244.1k，今日变化ΔOI: C +3.0k / P +3.5k，平值价格ATM: C $10.51 / P $9.40 ｜ ATM IV 96.2%，净 delta 敞口 87k shares
Top ΔOI: C 160 +1,688
仓位参考: Max Pain 105 ｜ Call Wall 100（+0.6%，弱）（OI 9.1k） ｜ Put Wall 100（+0.6%，弱）（OI 9.3k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 96.2%｜历史 Rank 51%（近端代理）｜IV/RV 0.83×（近似）｜净 delta 敞口 正 87,452 股

📅 事件差分（观察，非因果）: 12-24（3D）ATM IV 107.2% vs 12-31 92.3%（差 +14.9pp）——覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-21/NBIS_morning.json