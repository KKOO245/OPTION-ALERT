# 期权晨报 2026-12-23（快照 10:21 ET）

📊 市场环境

SPY $735.38 ｜ QQQ $677.26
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
🟡 **近现价集中开仓**: 12-24 157C ΔOI +27,487（距现价 -0.8%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-24 157C ΔOI +27,487 占该期限总 OI 10.4%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## SPCX---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SPCX  昨收 150.35 → 今开 153.99（+2.4%） | 较昨收变动（含盘初走势） ｜ 今日高 159.19 ｜ 低 152.02

Options: P/C成交量 0.28 | OI比 0.71 | ATM IV 77.7% | Skew -5.5pp | Term 0.78 | ExpMove ±0.0%（近端） | Rank 83%
量化视角： IV 历史高位（Rank 83%，期权偏贵）｜期限结构倒挂（Term 0.78，近月 IV 高于远月）｜Put 保护异常便宜（Skew -5.5pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.71）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.28×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.71×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-24（1D）±0.0% ｜ 12-28（5D）±3.4% ｜ 12-30（7D）±4.4% ｜ 12-31（8D）±0.0%
   ⇒ IV–VIX Spread: +61.0pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 285,875,083 | GEX Change vs 上次快照 188,453,650 | Flip: Primary Flip: 146.38（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 96%（带内） ｜ IV 有效性: VALID 528 / LOW 275 / INVALID 1673
结构观察区: Primary Flip 146.38（全链重定价，覆盖 96%）
Call Wall 160（弱结构｜现价低于该位 0.8%）
最近结构参考: Call Wall 160（现价低于该位 0.8%）
量化视角： 正 Gamma（2.86亿，无历史分位）｜正 Gamma 增强（+1.88亿）｜现价位于 Flip 上方 8.45%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 149（MaxPain，仅结算参考）；上方 160（Call Wall，弱结构）。
• Gamma 区域：切换参考 146（全链重定价，覆盖 96%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-24 157.5C — Vol 34,968 | 最新价 $0.25 | OI 7980→35467 (ΔOI +27487张) | ΔOI/Volume 78.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增27487张（+344.4% vs前日OI），连续性待观察（方向未知）
12-24 160.0C — Vol 54,437 | 最新价 $0.12 | OI 22851→45943 (ΔOI +23092张) | ΔOI/Volume 42.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增23092张（+101.0% vs前日OI），连续性待观察（方向未知）
12-28 140.0P — Vol 10,704 | 最新价 $0.18 | OI 462→10516 (ΔOI +10054张) | ΔOI/Volume 93.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增10054张（+2176.2% vs前日OI），连续性待观察（方向未知）
12-28 145.0P — Vol 11,020 | 最新价 $0.75 | OI 434→10277 (ΔOI +9843张) | ΔOI/Volume 89.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9843张（+2268.0% vs前日OI），连续性待观察（方向未知）
01-08 160.0C — Vol 11,055 | 最新价 $2.10 | OI 4344→13621 (ΔOI +9277张) | ΔOI/Volume 83.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9277张（+213.6% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 79,753 张（Put 19,897 / Call 59,856），跨 3 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 74.6k / P 53.1k，今日成交量: C 150.1k / P 41.8k，平值价格ATM: C $0.74 / P $2.17 ｜ ATM IV 77.7%，预期波动 ±1.8%，Max Pain 149
Top ΔOI: C 150 +8,107 ｜ C 155 +7,930 ｜ C 152 +5,909

📆 Forward Expiration Structure

12-24  C +56.3k / P +5.3k ｜ Activity HIGH ｜ 1D
12-28  C +3.8k / P +21.9k ｜ Activity HIGH ｜ 5D
12-30  C +2.8k / P +0.8k ｜ Activity HIGH ｜ 7D
12-31  C +7.9k / P +4.2k ｜ Activity HIGH ｜ 8D

📆 12-24 Forward Structure
存量OI: C 178.8k / P 85.3k，今日变化ΔOI: C +56.3k / P +5.3k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 44.1%，净 delta 敞口 3.0M shares
Top ΔOI: C 157 +27,487 ｜ C 160 +23,092 ｜ C 155 +2,674
仓位参考: Max Pain 146 ｜ Call Wall 160（+0.8%，弱）（OI 45.9k） ｜ Put Wall 150（-5.5%，弱）（OI 6.3k）
量化解读： 存量 Call 重｜ATM IV 44.1%｜历史 Rank 83%（近端代理）｜IV/RV 1.25×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 2,980,323 股

📆 12-28 Forward Structure
存量OI: C 19.4k / P 27.0k，今日变化ΔOI: C +3.8k / P +21.9k，平值价格ATM: C $2.13 / P $3.32 ｜ ATM IV 35.7%，净 delta 敞口 204k shares
Top ΔOI: P 145 +9,843 ｜ C 150 +1,289
仓位参考: Max Pain 145 ｜ Call Wall 160（+0.8%，弱）（OI 3.3k） ｜ Put Wall 145（-8.7%，弱）（OI 10.3k）
量化解读： 存量 Put 重｜ATM IV 35.7%｜历史 Rank 83%（近端代理）｜IV/RV 1.01×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 203,717 股

📆 12-30 Forward Structure
存量OI: C 6.8k / P 2.8k，今日变化ΔOI: C +2.8k / P +0.8k，平值价格ATM: C $2.90 / P $4.10 ｜ ATM IV 39.1%，净 delta 敞口 183k shares
Top ΔOI: C 160 +927 ｜ C 150 +583 ｜ C 152 +534
仓位参考: Max Pain 147 ｜ Call Wall 160（+0.8%）（OI 1.6k） ｜ Put Wall 145（-8.7%，弱）（OI 0.3k）
量化解读： 存量 Call 重｜ATM IV 39.1%｜历史 Rank 83%（近端代理）｜IV/RV 1.11×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 182,925 股

📆 12-31 Forward Structure
存量OI: C 97.0k / P 87.9k，今日变化ΔOI: C +7.9k / P +4.2k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 9.8%，净 delta 敞口 377k shares
Top ΔOI: C 160 +2,207 ｜ P 149 +1,139 ｜ C 157 +946
仓位参考: Max Pain 142 ｜ Call Wall 150（-5.5%）（OI 16.9k） ｜ Put Wall 143（-9.9%，弱）（OI 6.2k）
量化解读： 存量两侧均衡｜ATM IV 9.8%｜历史 Rank 83%（近端代理）｜IV/RV 0.28×（近似）｜净 delta 敞口 正 377,247 股

📅 事件差分（观察，非因果）: 12-24（1D）ATM IV 44.1% vs 12-28 35.7%（差 +8.4pp）——覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location near_call_concentration | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-23/SPCX_morning.json