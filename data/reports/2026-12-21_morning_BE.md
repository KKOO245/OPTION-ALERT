# 期权晨报 2026-12-21（快照 10:21 ET）

📊 市场环境

SPY $730.60 ｜ QQQ $675.42
VIX 17.79 ↑2.3%（5D -27.7%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 40.3（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-21 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-23 08:30　【高】Personal Spending MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】PCE 物价 Price Index MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】Personal Income MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.7
- 周三 12-23 08:30　【高】GDP 增速 Rate QoQ Final　预测 4.3 ｜ 实际 待公布 ｜ 前值 2.2
- 周三 12-23 08:30　【高】耐用品订单 Orders MoM　预测 -0.6 ｜ 实际 待公布 ｜ 前值 0.2

🔍 重点速览
🟡 **事件差分**: 12-24 ATM IV 81.5% vs 12-31 70.9%（差 +10.6pp）
   ⇒ 覆盖事件的期限隐含波动相对相邻期限偏高（观察，非因果）
🟡 **近现价集中开仓**: 12-24 200P ΔOI +326（距现价 -4.2%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## BE---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
BE  昨收 212.87 → 今开 217.20（+2.0%） | 较昨收变动（含盘初走势） ｜ 今日高 218.20 ｜ 低 207.28

Options: P/C成交量 1.06 | OI比 0.85 | ATM IV 81.5% | Skew 2.4pp | Term 0.89 | ExpMove ±6.0%（近端） | Rank 36%
量化视角： IV 中性（Rank 36%）｜期限结构倒挂（Term 0.89，近月 IV 高于远月）｜保护溢价中性（Skew 2.4pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 1.06×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.85×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-24（3D）±6.0% ｜ 12-31（10D）±9.8% ｜ 01-08（18D）±12.8% ｜ 01-15（25D）±15.6%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 6,692,324 | GEX Change vs 上次快照 -743,680 | Flip: Primary Flip: 194.12（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 425 / LOW 137 / INVALID 312
结构观察区: Primary Flip 194.12（全链重定价，覆盖 99%）
Call Wall 220（弱结构｜现价低于该位 5.1%）
最近结构参考: Call Wall 220（现价低于该位 5.1%）
量化视角： 正 Gamma（669万，无历史分位）｜正 Gamma 减弱（74万）｜现价位于 Flip 上方 7.59%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 190（MaxPain，仅结算参考）；上方 220（Call Wall，弱结构）。
• Gamma 区域：切换参考 194（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-24 185.0C — Vol 1,219 | 最新价 $29.28 | OI 542→1694 (ΔOI +1152张) | ΔOI/Volume 94.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1152张（+212.6% vs前日OI），连续性待观察（方向未知）
12-24 220.0C — Vol 2,974 | 最新价 $4.45 | OI 1761→2827 (ΔOI +1066张) | ΔOI/Volume 35.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1066张（+60.5% vs前日OI），连续性待观察（方向未知）
01-15 250.0C — Vol 760 | 最新价 $5.60 | OI 6715→7075 (ΔOI +360张) | ΔOI/Volume 47.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增360张（+5.4% vs前日OI），连续性待观察（方向未知）
01-15 210.0P — Vol 812 | 最新价 $15.35 | OI 1876→2225 (ΔOI +349张) | ΔOI/Volume 43.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增349张（+18.6% vs前日OI），连续性待观察（方向未知）
12-24 200.0P — Vol 601 | 最新价 $2.58 | OI 670→996 (ΔOI +326张) | ΔOI/Volume 54.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增326张（+48.7% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 3,253 张（Put 675 / Call 2,578），跨 2 个期限｜近端保护（2 档，距现价 ≤5%，权利金合计约 $1M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +5.2k / P +2.6k ｜ Activity HIGH ｜ 3D
12-31  C +0.7k / P +0.2k ｜ Activity MEDIUM △ ｜ 10D
01-08  C +0.5k / P +0.2k ｜ Activity MEDIUM △ ｜ 18D
01-15  C +1.0k / P +0.1k ｜ Activity HIGH ｜ 25D

📆 12-24 Forward Structure
存量OI: C 23.3k / P 19.9k，今日变化ΔOI: C +5.2k / P +2.6k，平值价格ATM: C $5.75 / P $6.73 ｜ ATM IV 81.5%，净 delta 敞口 138k shares
Top ΔOI: C 185 +1,152 ｜ C 220 +1,066 ｜ P 200 +326
仓位参考: Max Pain 190 ｜ Call Wall 220（+5.3%，弱）（OI 2.8k） ｜ Put Wall 200（-4.2%，弱）（OI 1.0k）
量化解读： 存量两侧均衡｜ATM IV 81.5%｜历史 Rank 36%（近端代理）｜IV/RV 0.69×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 137,702 股

12-31（MEDIUM △）Top ΔOI: 210C +83 ｜ 212C +67
12-31（MEDIUM △）仓位参考: Max Pain 190 ｜ Call Wall 220（+5.3%，弱）（OI 1.2k） ｜ Put Wall 200（-4.2%，弱）（OI 0.4k）

01-08（MEDIUM △）Top ΔOI: 180C +125 ｜ 190P -46
01-08（MEDIUM △）仓位参考: Max Pain 195 ｜ Call Wall 210（+0.5%，弱）（OI 0.6k） ｜ Put Wall 190（-9.0%，弱）（OI 0.4k）

📆 01-15 Forward Structure
存量OI: C 167.7k / P 181.5k，今日变化ΔOI: C +1.0k / P +0.1k，平值价格ATM: C $15.70 / P $16.78 ｜ ATM IV 74.0%，净 delta 敞口 -10k shares
Top ΔOI: C 250 +360 ｜ P 210 +349 ｜ C 200 -223
仓位参考: Max Pain 170 ｜ Call Wall 200（-4.2%，弱）（OI 8.5k） ｜ Put Wall 220（+5.3%，弱）（OI 4.2k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 74.0%｜历史 Rank 36%（近端代理）｜IV/RV 0.63×（近似）｜净 delta 敞口 负 9,568 股

📅 事件差分（观察，非因果）: 12-24（3D）ATM IV 81.5% vs 12-31 70.9%（差 +10.6pp）——覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-21/BE_morning.json