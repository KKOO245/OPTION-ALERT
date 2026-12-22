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
🟡 **事件差分**: 12-24 ATM IV 95.9% vs 12-31 85.8%（差 +10.2pp）
   ⇒ 覆盖事件的期限隐含波动相对相邻期限偏高（观察，非因果）
🟡 **近现价集中开仓**: 12-24 100P ΔOI +5,447（距现价 +0.6%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## NBIS---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
NBIS: 今开 106.22 → 收盘 99.37（-6.4%） ｜ 今日高 106.65 ｜ 低 98.33 ｜ 昨收 106.17 → 收盘 99.37（-6.4%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.49 | OI比 0.67 | ATM IV 95.9% | Skew 0.3pp | Term 0.95 | ExpMove ±6.8%（近端） | Rank 34%
量化视角： IV 中性（Rank 34%）｜期限结构正常（Term 0.95）｜保护溢价薄（Skew 0.3pp）｜存量 Call 偏重（OI比 0.67）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.49×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.67×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-24（3D）±6.8% ｜ 12-31（10D）±11.2% ｜ 01-08（18D）±15.8% ｜ 01-15（25D）±18.7%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 2,276,963 | GEX Change vs 上次快照 -1,345,501 | Flip: Primary Flip: 96.61（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 428 / LOW 107 / INVALID 261
结构观察区: Primary Flip 96.61（全链重定价，覆盖 100%）
最近结构参考: Flip 97（现价高于该位 2.9%）
量化视角： 正 Gamma（228万，无历史分位）｜正 Gamma 减弱（135万）｜现价位于 Flip 上方 2.86%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 100（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 97（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-24 100.0P — Vol 1,997 | 最新价 $3.75 | OI 1736→7183 (ΔOI +5447张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5447张（+313.8% vs前日OI），连续性待观察（方向未知）
01-15 40.0P — Vol 15 | 最新价 $0.06 | OI 5935→8374 (ΔOI +2439张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2439张（+41.1% vs前日OI），连续性待观察（方向未知）
01-15 160.0C — Vol 132 | 最新价 $0.40 | OI 7097→8785 (ΔOI +1688张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1688张（+23.8% vs前日OI），连续性待观察（方向未知）
12-31 100.0C — Vol 2,280 | 最新价 $5.00 | OI 1387→2948 (ΔOI +1561张) | ΔOI/Volume 68.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1561张（+112.5% vs前日OI），连续性待观察（方向未知）
12-24 110.0C — Vol 4,403 | 最新价 $0.58 | OI 4400→5613 (ΔOI +1213张) | ΔOI/Volume 27.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1213张（+27.6% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 12,348 张（Put 7,886 / Call 4,462），跨 3 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $2M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +5.8k / P +7.1k ｜ Activity HIGH ｜ 3D
12-31  C +3.5k / P +0.9k ｜ Activity HIGH ｜ 10D
01-08  C +1.6k / P +0.5k ｜ Activity HIGH ｜ 18D
01-15  C +3.0k / P +3.5k ｜ Activity HIGH ｜ 25D

📆 12-24 Forward Structure
存量OI: C 36.1k / P 24.1k，今日变化ΔOI: C +5.8k / P +7.1k，平值价格ATM: C $3.62 / P $3.12 ｜ ATM IV 95.9%，净 delta 敞口 -270k shares
Top ΔOI: P 100 +5,447 ｜ C 110 +1,213
仓位参考: Max Pain 100 ｜ Call Wall 100（+0.6%，弱）（OI 2.0k） ｜ Put Wall 100（+0.6%）（OI 7.2k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 95.9%｜历史 Rank 34%（近端代理）｜IV/RV 0.81×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 269,817 股

📆 12-31 Forward Structure
存量OI: C 25.4k / P 13.2k，今日变化ΔOI: C +3.5k / P +0.9k，平值价格ATM: C $5.40 / P $5.70 ｜ ATM IV 85.8%，净 delta 敞口 78k shares
Top ΔOI: C 100 +1,561 ｜ P 104 +508
仓位参考: Max Pain 100 ｜ Call Wall 100（+0.6%，弱）（OI 2.9k） ｜ Put Wall 90（-9.4%，弱）（OI 0.5k）
量化解读： 存量 Call 重｜ATM IV 85.8%｜历史 Rank 34%（近端代理）｜IV/RV 0.72×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 77,899 股

📆 01-08 Forward Structure
存量OI: C 8.7k / P 4.4k，今日变化ΔOI: C +1.6k / P +0.5k，平值价格ATM: C $8.33 / P $7.40 ｜ ATM IV 88.1%，净 delta 敞口 9k shares
Top ΔOI: P 90 +290 ｜ C 105 +187
仓位参考: Max Pain 95 ｜ Call Wall 105（+5.7%，弱）（OI 1.8k） ｜ Put Wall 90（-9.4%）（OI 1.1k）
量化解读： 存量 Call 重｜ATM IV 88.1%｜历史 Rank 34%（近端代理）｜IV/RV 0.74×（近似）｜净 delta 敞口 正 8,771 股

📆 01-15 Forward Structure
存量OI: C 267.9k / P 244.1k，今日变化ΔOI: C +3.0k / P +3.5k，平值价格ATM: C $9.65 / P $8.94 ｜ ATM IV 91.5%，净 delta 敞口 84k shares
Top ΔOI: C 160 +1,688
仓位参考: Max Pain 105 ｜ Call Wall 100（+0.6%，弱）（OI 9.1k） ｜ Put Wall 100（+0.6%，弱）（OI 9.3k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 91.5%｜历史 Rank 34%（近端代理）｜IV/RV 0.77×（近似）｜净 delta 敞口 正 83,838 股

📅 事件差分（观察，非因果）: 12-24（3D）ATM IV 95.9% vs 12-31 85.8%（差 +10.2pp）——覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-21/NBIS_evening.json