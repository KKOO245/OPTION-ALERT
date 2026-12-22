# 期权晨报 2026-12-22（快照 10:20 ET）

📊 市场环境

SPY $728.78 ｜ QQQ $669.19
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
🟡 **事件差分**: 12-24 ATM IV 80.8% vs 12-31 67.2%（差 +13.6pp）
   ⇒ 覆盖事件的期限隐含波动相对相邻期限偏高（观察，非因果）
🟡 **近现价集中开仓**: 12-24 210P ΔOI +1,021（距现价 +3.9%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## BE---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
BE  昨收 210.72 → 今开 201.42（-4.4%） | 较昨收变动（含盘初走势） ｜ 今日高 204.39 ｜ 低 197.44

Options: P/C成交量 0.50 | OI比 0.91 | ATM IV 80.8% | Skew 1.3pp | Term 0.90 | ExpMove ±5.0%（近端） | Rank 35%
量化视角： IV 中性（Rank 35%）｜期限结构倒挂（Term 0.90，近月 IV 高于远月）｜保护溢价薄（Skew 1.3pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.50×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.91×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-24（2D）±5.0% ｜ 12-31（9D）±9.2% ｜ 01-08（17D）±12.4% ｜ 01-15（24D）±15.4%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 3,644,552 | GEX Change vs 上次快照 -4,255,588 | Flip: Primary Flip: 195.42（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 519 / LOW 162 / INVALID 193
结构观察区: Primary Flip 195.42（全链重定价，覆盖 100%）
Call Wall 220（弱结构｜现价低于该位 8.1%）
最近结构参考: Flip 195（现价高于该位 3.4%）
量化视角： 正 Gamma（364万，无历史分位）｜正 Gamma 减弱（426万）｜现价位于 Flip 上方 3.44%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 200（MaxPain，仅结算参考）；上方 220（Call Wall，弱结构）。
• Gamma 区域：切换参考 195（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-24 210.0P — Vol 1,976 | 最新价 $5.30 | OI 613→1634 (ΔOI +1021张) | ΔOI/Volume 51.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1021张（+166.6% vs前日OI），连续性待观察（方向未知）
12-31 345.0C — Vol 880 | 最新价 $0.02 | OI 3585→4461 (ΔOI +876张) | ΔOI/Volume 99.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增876张（+24.4% vs前日OI），连续性待观察（方向未知）
12-24 200.0P — Vol 1,570 | 最新价 $1.85 | OI 996→1627 (ΔOI +631张) | ΔOI/Volume 40.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增631张（+63.4% vs前日OI），连续性待观察（方向未知）
12-24 205.0P — Vol 1,033 | 最新价 $3.27 | OI 299→804 (ΔOI +505张) | ΔOI/Volume 48.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增505张（+168.9% vs前日OI），连续性待观察（方向未知）
12-24 225.0C — Vol 1,252 | 最新价 $1.35 | OI 880→1274 (ΔOI +394张) | ΔOI/Volume 31.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增394张（+44.8% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 3,427 张（Put 2,157 / Call 1,270），跨 2 个期限｜近端保护（3 档，距现价 ≤5%，权利金合计约 $1M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +2.4k / P +3.5k ｜ Activity HIGH ｜ 2D
12-31  C +2.0k / P +0.9k ｜ Activity HIGH ｜ 9D
01-08  C +0.2k / P +0.4k ｜ Activity MEDIUM △ ｜ 17D
01-15  C +0.2k / P -2.1k ｜ Activity MEDIUM △ ｜ 24D

📆 12-24 Forward Structure
存量OI: C 25.7k / P 23.4k，今日变化ΔOI: C +2.4k / P +3.5k，平值价格ATM: C $4.90 / P $5.10 ｜ ATM IV 80.8%，净 delta 敞口 -167k shares
Top ΔOI: P 210 +1,021 ｜ P 200 +631
仓位参考: Max Pain 200 ｜ Call Wall 220（+8.8%，弱）（OI 2.8k） ｜ Put Wall 210（+3.9%，弱）（OI 1.6k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 80.8%｜历史 Rank 35%（近端代理）｜IV/RV 0.69×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 166,594 股

📆 12-31 Forward Structure
存量OI: C 19.6k / P 9.4k，今日变化ΔOI: C +2.0k / P +0.9k，平值价格ATM: C $9.50 / P $9.15 ｜ ATM IV 67.2%，净 delta 敞口 -7k shares
Top ΔOI: C 220 +310 ｜ P 210 +174
仓位参考: Max Pain 195 ｜ Call Wall 220（+8.8%，弱）（OI 1.5k） ｜ Put Wall 190（-6.0%，弱）（OI 0.5k）
量化解读： 存量 Call 重｜ATM IV 67.2%｜历史 Rank 35%（近端代理）｜IV/RV 0.58×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 6,654 股

01-08（MEDIUM △）Top ΔOI: 207P +57 ｜ 225P +50
01-08（MEDIUM △）仓位参考: Max Pain 200 ｜ Call Wall 210（+3.9%，弱）（OI 0.6k） ｜ Put Wall 190（-6.0%，弱）（OI 0.4k）

01-15（MEDIUM △）Top ΔOI: 260P -2,274
01-15（MEDIUM △）仓位参考: Max Pain 165 ｜ Call Wall 200（-1.1%，弱）（OI 8.6k） ｜ Put Wall 220（+8.8%，弱）（OI 4.3k）

📅 事件差分（观察，非因果）: 12-24（2D）ATM IV 80.8% vs 12-31 67.2%（差 +13.6pp）——覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-22/BE_morning.json