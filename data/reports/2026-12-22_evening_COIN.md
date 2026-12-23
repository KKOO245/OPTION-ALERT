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
🔴 **事件差分**: 12-24（2D）ATM IV 84.6% vs 12-31 68.5%（差 +16.1pp），覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-24 101P ΔOI +485（距现价 +4.0%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## COIN---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
COIN: 今开 96.36 → 收盘 97.08（+0.7%） ｜ 今日高 97.31 ｜ 低 92.70 ｜ 昨收 96.83 → 收盘 97.08（+0.3%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.58 | OI比 0.55 | ATM IV 84.6% | Skew 0.2pp | Term 0.86 | ExpMove ±4.9%（近端） | Rank 69%
量化视角： IV 中性（Rank 69%）｜期限结构倒挂（Term 0.86，近月 IV 高于远月）｜保护溢价薄（Skew 0.2pp）｜存量 Call 偏重（OI比 0.55）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.58×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.55×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-24（2D）±4.9% ｜ 12-31（9D）±9.8% ｜ 01-08（17D）±13.7% ｜ 01-15（24D）±6.3%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 30,361,996 | GEX Change vs 上次快照 7,905,031 | Flip: Primary Flip: 89.73（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 373 / LOW 223 / INVALID 324
结构观察区: Primary Flip 89.73（全链重定价，覆盖 99%）
Call Wall 100（弱结构｜现价低于该位 2.9%）
最近结构参考: Call Wall 100（现价低于该位 2.9%）
量化视角： 正 Gamma（3036万，无历史分位）｜正 Gamma 增强（+791万）｜现价位于 Flip 上方 8.19%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 92（MaxPain，仅结算参考）；上方 100（Call Wall，弱结构）。
• Gamma 区域：切换参考 90（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 100.0C — Vol 867 | 最新价 $3.20 | OI 845→1675 (ΔOI +830张) | ΔOI/Volume 95.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增830张（+98.2% vs前日OI），连续性待观察（方向未知）
12-31 120.0C — Vol 182 | 最新价 $0.19 | OI 1532→2261 (ΔOI +729张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增729张（+47.6% vs前日OI），连续性待观察（方向未知）
12-24 85.0P — Vol 643 | 最新价 $0.08 | OI 1952→2550 (ΔOI +598张) | ΔOI/Volume 93.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增598张（+30.6% vs前日OI），连续性待观察（方向未知）
12-24 101.0P — Vol 503 | 最新价 $8.07 | OI 21→506 (ΔOI +485张) | ΔOI/Volume 96.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增485张（+2309.5% vs前日OI），连续性待观察（方向未知）
01-15 130.0C — Vol 70 | 最新价 $0.49 | OI 3494→3928 (ΔOI +434张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增434张（+12.4% vs前日OI），值得跟踪（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 3,076 张（Put 1,083 / Call 1,993），跨 3 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $0M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +1.7k / P +2.2k ｜ Activity HIGH ｜ 2D
12-31  C +3.2k / P +1.1k ｜ Activity HIGH ｜ 9D
01-08  C +0.4k / P +0.2k ｜ Activity HIGH ｜ 17D
01-15  C +1.3k / P -1.0k ｜ Activity HIGH ｜ 24D

📆 12-24 Forward Structure
存量OI: C 66.0k / P 36.0k，今日变化ΔOI: C +1.7k / P +2.2k，平值价格ATM: C $2.48 / P $2.29 ｜ ATM IV 84.6%，净 delta 敞口 -47k shares
Top ΔOI: P 101 +485 ｜ C 100 -425
仓位参考: Max Pain 92 ｜ Call Wall 95（-2.1%，弱）（OI 8.7k） ｜ Put Wall 90（-7.3%，弱）（OI 3.7k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 84.6%｜历史 Rank 69%（近端代理）｜IV/RV 1.11×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 46,506 股

📆 12-31 Forward Structure
存量OI: C 18.9k / P 12.1k，今日变化ΔOI: C +3.2k / P +1.1k，平值价格ATM: C $4.40 / P $5.09 ｜ ATM IV 68.5%，净 delta 敞口 41k shares
Top ΔOI: C 100 +830
仓位参考: Max Pain 95 ｜ Call Wall 92（-5.2%，弱）（OI 2.3k） ｜ Put Wall 90（-7.3%，弱）（OI 1.1k）
量化解读： 存量 Call 重｜ATM IV 68.5%｜历史 Rank 69%（近端代理）｜IV/RV 0.90×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 40,584 股

📆 01-08 Forward Structure
存量OI: C 6.3k / P 7.6k，今日变化ΔOI: C +0.4k / P +0.2k，平值价格ATM: C $6.35 / P $6.99 ｜ ATM IV 74.4%，净 delta 敞口 3k shares
Top ΔOI: C 95 +55
仓位参考: Max Pain 95 ｜ Call Wall 95（-2.1%）（OI 1.5k） ｜ Put Wall 90（-7.3%，弱）（OI 0.6k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 74.4%｜历史 Rank 69%（近端代理）｜IV/RV 0.98×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 2,872 股

📆 01-15 Forward Structure
存量OI: C 183.6k / P 76.9k，今日变化ΔOI: C +1.3k / P -1.0k，平值价格ATM: C $6.10 / P $0.00 ｜ ATM IV 72.9%，净 delta 敞口 149k shares
Top ΔOI: P 230 -1,200 ｜ P 85 -342
仓位参考: Max Pain 115 ｜ Call Wall 100（+3.0%，弱）（OI 4.3k） ｜ Put Wall 90（-7.3%，弱）（OI 4.6k）
量化解读： 存量 Call 重｜ATM IV 72.9%｜历史 Rank 69%（近端代理）｜IV/RV 0.96×（近似）｜净 delta 敞口 正 149,472 股

📅 事件差分（观察，非因果）: 12-24（2D）ATM IV 84.6% vs 12-31 68.5%（差 +16.1pp）——覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-22/COIN_evening.json