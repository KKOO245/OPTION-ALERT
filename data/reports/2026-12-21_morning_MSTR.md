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
🟡 **事件差分**: 12-24 ATM IV 103.9% vs 12-31 91.9%（差 +11.9pp）
   ⇒ 覆盖事件的期限隐含波动相对相邻期限偏高（观察，非因果）
🟡 **近现价集中开仓**: 12-24 60C ΔOI +10,289（距现价 +1.9%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## MSTR---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
MSTR  昨收 59.15 → 今开 58.53（-1.0%） | 较昨收变动（含盘初走势） ｜ 今日高 60.25 ｜ 低 57.51

Options: P/C成交量 0.77 | OI比 0.65 | ATM IV 103.9% | Skew 5.1pp | Term 0.87 | ExpMove ±7.7%（近端） | Rank 80%
量化视角： IV 历史高位（Rank 80%，期权偏贵）｜期限结构倒挂（Term 0.87，近月 IV 高于远月）｜保护溢价中性（Skew 5.1pp）｜存量 Call 偏重（OI比 0.65）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.77×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.65×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-24（3D）±7.7% ｜ 12-31（10D）±12.4% ｜ 01-08（18D）±0.0% ｜ 01-15（25D）±20.0%
   ⇒ IV–VIX Spread: +86.1pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 28,945,652 | GEX Change vs 上次快照 13,668,302 | Flip: Primary Flip: 54.95（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 444 / LOW 184 / INVALID 364
结构观察区: Primary Flip 54.95（全链重定价，覆盖 100%）
Call Wall 60（弱结构｜现价低于该位 1.9%）
最近结构参考: Call Wall 60（现价低于该位 1.9%）
量化视角： 正 Gamma（2895万，无历史分位）｜正 Gamma 增强（+1367万）｜现价位于 Flip 上方 7.16%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 56（MaxPain，仅结算参考）；上方 60（Call Wall，弱结构）。
• Gamma 区域：切换参考 55（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-24 63.5C — Vol 11,089 | 最新价 $1.19 | OI 13629→24018 (ΔOI +10389张) | ΔOI/Volume 93.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增10389张（+76.2% vs前日OI），连续性待观察（方向未知）
12-24 60.0C — Vol 15,337 | 最新价 $2.40 | OI 19659→29948 (ΔOI +10289张) | ΔOI/Volume 67.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增10289张（+52.3% vs前日OI），连续性待观察（方向未知）
12-31 30.0P — Vol 10,009 | 最新价 $0.10 | OI 30→8536 (ΔOI +8506张) | ΔOI/Volume 85.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8506张（+28353.3% vs前日OI），连续性待观察（方向未知）
12-24 61.5C — Vol 6,500 | 最新价 $1.78 | OI 234→6389 (ΔOI +6155张) | ΔOI/Volume 94.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6155张（+2630.3% vs前日OI），连续性待观察（方向未知）
12-24 50.0P — Vol 10,940 | 最新价 $0.49 | OI 11507→17626 (ΔOI +6119张) | ΔOI/Volume 55.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6119张（+53.2% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 41,458 张（Put 14,625 / Call 26,833），跨 2 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +61.9k / P +36.4k ｜ Activity HIGH ｜ 3D
12-31  C +3.3k / P +15.9k ｜ Activity HIGH ｜ 10D
01-08  C +1.2k / P +2.6k ｜ Activity HIGH ｜ 18D
01-15  C +9.8k / P +5.7k ｜ Activity MEDIUM △ ｜ 25D

📆 12-24 Forward Structure
存量OI: C 208.0k / P 134.5k，今日变化ΔOI: C +61.9k / P +36.4k，平值价格ATM: C $2.25 / P $2.30 ｜ ATM IV 103.9%，净 delta 敞口 1.8M shares
Top ΔOI: C 63 +10,389 ｜ C 60 +10,289 ｜ C 61 +6,155
仓位参考: Max Pain 56 ｜ Call Wall 60（+1.9%，弱）（OI 29.9k） ｜ Put Wall 55（-6.6%，弱）（OI 12.7k）
量化解读： 存量 Call 重｜ATM IV 103.9%｜历史 Rank 80%（近端代理）｜IV/RV 1.14×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 1,849,412 股

📆 12-31 Forward Structure
存量OI: C 36.6k / P 89.4k，今日变化ΔOI: C +3.3k / P +15.9k，平值价格ATM: C $3.70 / P $3.60 ｜ ATM IV 91.9%，净 delta 敞口 84k shares
仓位参考: Max Pain 65 ｜ Call Wall 60（+1.9%，弱）（OI 1.3k） ｜ Put Wall 55（-6.6%，弱）（OI 5.5k）
量化解读： 存量 Put 重｜ATM IV 91.9%｜历史 Rank 80%（近端代理）｜IV/RV 1.01×（近似）｜净 delta 敞口 正 83,847 股

📆 01-08 Forward Structure
存量OI: C 18.1k / P 36.7k，今日变化ΔOI: C +1.2k / P +2.6k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 90.4%，净 delta 敞口 -650 shares
Top ΔOI: P 45 +718 ｜ C 70 +604
仓位参考: Max Pain 65 ｜ Call Wall 60（+1.9%，弱）（OI 1.7k） ｜ Put Wall 55（-6.6%，弱）（OI 2.3k）
量化解读： 存量 Put 重｜ATM IV 90.4%｜历史 Rank 80%（近端代理）｜IV/RV 1.00×（近似）｜净 delta 敞口 负 650 股

01-15（MEDIUM △）Top ΔOI: 60C +4,420 ｜ 70C +3,488
01-15（MEDIUM △）仓位参考: Max Pain 80 ｜ Call Wall 60（+1.9%，弱）（OI 9.1k） ｜ Put Wall 60（+1.9%，弱）（OI 10.6k）

📅 事件差分（观察，非因果）: 12-24（3D）ATM IV 103.9% vs 12-31 91.9%（差 +11.9pp）——覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime RANGE | Location near_call_concentration | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-21/MSTR_morning.json