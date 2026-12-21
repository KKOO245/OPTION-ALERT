# 期权晨报 2026-12-21（快照 10:21 ET）

📊 市场环境

SPY $730.60 ｜ QQQ $675.43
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
🟡 **事件差分**: 12-24 ATM IV 93.1% vs 12-31 81.9%（差 +11.3pp）
   ⇒ 覆盖事件的期限隐含波动相对相邻期限偏高（观察，非因果）
🟡 **近现价集中开仓**: 12-24 87C ΔOI +8,842（距现价 -0.5%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SNDK---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SNDK  昨收 92.32 → 今开 91.82（-0.5%） | 较昨收变动（含盘初走势） ｜ 今日高 92.11 ｜ 低 87.69

Options: P/C成交量 0.47 | OI比 0.55 | ATM IV 93.1% | Skew 1.4pp | Term 0.91 | ExpMove ±6.9%（近端） | Rank 42%
量化视角： IV 中性（Rank 42%）｜期限结构正常（Term 0.91）｜保护溢价薄（Skew 1.4pp）｜存量 Call 偏重（OI比 0.55）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.47×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.55×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-24（3D）±6.9% ｜ 12-31（10D）±11.0% ｜ 01-08（18D）±16.0% ｜ 01-15（25D）±17.9%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 15,577,268 | GEX Change vs 上次快照 471,434 | Flip: Primary Flip: 83.07（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 635 / LOW 465 / INVALID 466
结构观察区: Primary Flip 83.07（全链重定价，覆盖 100%）
最近结构参考: Flip 83（现价高于该位 5.9%）
量化视角： 正 Gamma（1558万，无历史分位）｜正 Gamma 增强（+47万）｜现价位于 Flip 上方 5.87%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 88（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 83（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-24 87.5C — Vol 10,733 | 最新价 $6.58 | OI 242→9084 (ΔOI +8842张) | ΔOI/Volume 82.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8842张（+3653.7% vs前日OI），连续性待观察（方向未知）
12-24 100.0C — Vol 18,181 | 最新价 $1.25 | OI 5077→11392 (ΔOI +6315张) | ΔOI/Volume 34.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6315张（+124.4% vs前日OI），连续性待观察（方向未知）
01-15 80.0P — Vol 9,961 | 最新价 $3.60 | OI 8321→12281 (ΔOI +3960张) | ΔOI/Volume 39.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3960张（+47.6% vs前日OI），连续性待观察（方向未知）
12-24 90.0C — Vol 15,406 | 最新价 $5.00 | OI 2387→5386 (ΔOI +2999张) | ΔOI/Volume 19.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2999张（+125.6% vs前日OI），连续性待观察（方向未知）
12-24 95.0C — Vol 8,715 | 最新价 $2.65 | OI 3332→6012 (ΔOI +2680张) | ΔOI/Volume 30.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2680张（+80.4% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 24,796 张（Put 3,960 / Call 20,836），跨 2 个期限｜有实质成本保护 1 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +30.1k / P +12.2k ｜ Activity HIGH ｜ 3D
12-31  C +11.5k / P +2.2k ｜ Activity MEDIUM △ ｜ 10D
01-08  C +2.1k / P +3.0k ｜ Activity HIGH ｜ 18D
01-15  C +7.6k / P +5.3k ｜ Activity HIGH ｜ 25D

📆 12-24 Forward Structure
存量OI: C 109.6k / P 60.0k，今日变化ΔOI: C +30.1k / P +12.2k，平值价格ATM: C $3.10 / P $2.97 ｜ ATM IV 93.1%，净 delta 敞口 678k shares
Top ΔOI: C 87 +8,842 ｜ C 100 +6,315 ｜ C 90 +2,999
仓位参考: Max Pain 88 ｜ Call Wall 87.5（-0.5%，弱）（OI 9.1k） ｜ Put Wall 87.5（-0.5%，弱）（OI 3.0k）
量化解读： 存量 Call 重｜ATM IV 93.1%｜历史 Rank 42%（近端代理）｜IV/RV 0.83×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 678,419 股

12-31（MEDIUM △）Top ΔOI: 105C +2,216 ｜ 80C +1,847
12-31（MEDIUM △）仓位参考: Max Pain 90 ｜ Call Wall 90（+2.3%，弱）（OI 3.5k） ｜ Put Wall 80（-9.0%，弱）（OI 2.7k）

📆 01-08 Forward Structure
存量OI: C 19.7k / P 13.3k，今日变化ΔOI: C +2.1k / P +3.0k，平值价格ATM: C $7.50 / P $6.56 ｜ ATM IV 84.1%，净 delta 敞口 -11k shares
Top ΔOI: P 70 +1,350 ｜ C 110 +733 ｜ P 75 +719
仓位参考: Max Pain 90 ｜ Call Wall 90（+2.3%，弱）（OI 1.4k） ｜ Put Wall 80（-9.0%，弱）（OI 2.0k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 84.1%｜历史 Rank 42%（近端代理）｜IV/RV 0.75×（近似）｜净 delta 敞口 负 10,784 股

📆 01-15 Forward Structure
存量OI: C 896.5k / P 961.1k，今日变化ΔOI: C +7.6k / P +5.3k，平值价格ATM: C $8.06 / P $7.70 ｜ ATM IV 85.6%，净 delta 敞口 87k shares
Top ΔOI: P 80 +3,960 ｜ P 70 -1,828 ｜ C 100 +1,389
仓位参考: Max Pain 100 ｜ Call Wall 88.75（+0.9%，弱）（OI 23.4k） ｜ Put Wall 87.5（-0.5%，弱）（OI 23.3k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 85.6%｜历史 Rank 42%（近端代理）｜IV/RV 0.77×（近似）｜净 delta 敞口 正 87,154 股

📅 事件差分（观察，非因果）: 12-24（3D）ATM IV 93.1% vs 12-31 81.9%（差 +11.3pp）——覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-21/SNDK_morning.json