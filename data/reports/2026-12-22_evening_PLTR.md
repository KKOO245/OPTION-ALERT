# 期权晚报 2026-12-22（快照 21:01 ET）

📊 市场环境

SPY $728.70 ｜ QQQ $nan
VIX 17.35 ↑2.1%（5D -31.7%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 44.1（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-23 01:04） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-23 08:30　【高】Personal Spending MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】PCE 物价 Price Index MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】Personal Income MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.7
- 周三 12-23 08:30　【高】GDP 增速 Rate QoQ Final　预测 4.3 ｜ 实际 待公布 ｜ 前值 2.2
- 周三 12-23 08:30　【高】耐用品订单 Orders MoM　预测 -0.6 ｜ 实际 待公布 ｜ 前值 0.2

🔍 重点速览
🟡 **近现价集中开仓**: 12-24 215C ΔOI +2,392（距现价 +4.5%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## PLTR---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
PLTR: 今开 203.96 → 收盘 205.75（+0.9%） ｜ 今日高 206.24 ｜ 低 202.00 ｜ 昨收 207.04 → 收盘 205.75（-0.6%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.65 | OI比 0.38 | ATM IV 45.5% | Skew 3.7pp | Term 0.97 | ExpMove ±2.6%（近端） | Rank 15%
量化视角： IV 历史低位（Rank 15%，期权偏便宜）｜期限结构正常（Term 0.97）｜保护溢价中性（Skew 3.7pp）｜存量 Call 偏重（OI比 0.38）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.65×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.38×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-24（2D）±2.6% ｜ 12-31（9D）±5.0% ｜ 01-08（17D）±7.5% ｜ 01-15（24D）±9.1%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 96,735,353 | GEX Change vs 上次快照 5,992,020 | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 401 / LOW 120 / INVALID 139
结构观察区: NO_CROSS
Call Wall 200（弱结构｜现价高于该位 2.9%）
最近结构参考: Call Wall 200（现价高于该位 2.9%）
量化视角： 正 Gamma（9674万，无历史分位）｜正 Gamma 增强（+599万）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 188（MaxPain，仅结算参考） / 200（Call Wall，弱结构）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-24 217.5C — Vol 1,580 | 最新价 $0.13 | OI 932→9346 (ΔOI +8414张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8414张（+902.8% vs前日OI），连续性待观察（方向未知）
12-24 220.0C — Vol 3,312 | 最新价 $0.05 | OI 2047→10385 (ΔOI +8338张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8338张（+407.3% vs前日OI），连续性待观察（方向未知）
01-15 200.0P — Vol 5,004 | 最新价 $6.51 | OI 4345→7689 (ΔOI +3344张) | ΔOI/Volume 66.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3344张（+77.0% vs前日OI），连续性待观察（方向未知）
12-24 215.0C — Vol 7,745 | 最新价 $0.26 | OI 2370→4762 (ΔOI +2392张) | ΔOI/Volume 30.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2392张（+100.9% vs前日OI），连续性待观察（方向未知）
12-24 210.0C — Vol 10,198 | 最新价 $1.04 | OI 3998→6197 (ΔOI +2199张) | ΔOI/Volume 21.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2199张（+55.0% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 24,687 张（Put 3,344 / Call 21,343），跨 2 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $2M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +23.9k / P +7.3k ｜ Activity HIGH ｜ 2D
12-31  C +4.2k / P +5.0k ｜ Activity HIGH ｜ 9D
01-08  C +1.1k / P +1.3k ｜ Activity HIGH ｜ 17D
01-15  C +34 / P +3.4k ｜ Activity MEDIUM △ ｜ 24D

📆 12-24 Forward Structure
存量OI: C 115.8k / P 44.0k，今日变化ΔOI: C +23.9k / P +7.3k，平值价格ATM: C $3.06 / P $2.23 ｜ ATM IV 45.5%，净 delta 敞口 -271k shares
Top ΔOI: C 217 +8,414 ｜ C 220 +8,338 ｜ C 215 +2,392
仓位参考: Max Pain 188 ｜ Call Wall 200（-2.8%）（OI 18.9k） ｜ Put Wall 200（-2.8%，弱）（OI 2.8k）
量化解读： 存量 Call 重｜ATM IV 45.5%｜历史 Rank 15%（近端代理）｜IV/RV 0.90×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 271,440 股

📆 12-31 Forward Structure
存量OI: C 29.5k / P 25.0k，今日变化ΔOI: C +4.2k / P +5.0k，平值价格ATM: C $5.69 / P $4.70 ｜ ATM IV 40.2%，净 delta 敞口 -43k shares
Top ΔOI: P 200 +977 ｜ C 220 +918 ｜ C 215 +768
仓位参考: Max Pain 190 ｜ Call Wall 200（-2.8%，弱）（OI 3.7k） ｜ Put Wall 200（-2.8%，弱）（OI 1.5k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 40.2%｜历史 Rank 15%（近端代理）｜IV/RV 0.79×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 42,612 股

📆 01-08 Forward Structure
存量OI: C 17.0k / P 11.5k，今日变化ΔOI: C +1.1k / P +1.3k，平值价格ATM: C $8.16 / P $7.32 ｜ ATM IV 42.5%，净 delta 敞口 -12k shares
Top ΔOI: C 225 +211 ｜ C 210 +201
仓位参考: Max Pain 180 ｜ Call Wall 215（+4.5%，弱）（OI 1.7k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 42.5%｜历史 Rank 15%（近端代理）｜IV/RV 0.84×（近似）｜净 delta 敞口 负 12,264 股

01-15（MEDIUM △）Top ΔOI: 200P +3,344 ｜ 170P -1,973
01-15（MEDIUM △）仓位参考: Max Pain 140 ｜ Call Wall 200（-2.8%，弱）（OI 25.7k）

📅 事件差分（观察，非因果）: 12-24（2D）ATM IV 45.5% vs 12-31 40.2%（差 +5.3pp）——覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-22/PLTR_evening.json