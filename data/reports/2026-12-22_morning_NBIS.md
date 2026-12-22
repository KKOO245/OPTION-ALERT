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
🔴 **事件差分**: 12-24（2D）ATM IV 100.9% vs 12-31 85.3%（差 +15.6pp），覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🔴 **Gamma Regime 切换**: POSITIVE → NEGATIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）
🟡 **近现价集中开仓**: 12-24 90P ΔOI +876（距现价 -5.0%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## NBIS---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
NBIS  昨收 99.37 → 今开 95.63（-3.8%） | 较昨收变动（含盘初走势） ｜ 今日高 96.74 ｜ 低 92.88

Options: P/C成交量 0.67 | OI比 0.63 | ATM IV 100.9% | Skew 0.7pp | Term 0.92 | ExpMove ±6.3%（近端） | Rank 41%
量化视角： IV 中性（Rank 41%）｜期限结构正常（Term 0.92）｜保护溢价薄（Skew 0.7pp）｜存量 Call 偏重（OI比 0.63）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.67×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.63×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-24（2D）±6.3% ｜ 12-31（9D）±10.9% ｜ 01-08（17D）±15.1% ｜ 01-15（24D）±18.9%
   ⇒ IV–VIX Spread: +83.0pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -785,714 | GEX Change vs 上次快照 -3,062,677 | Flip: Primary Flip: 95.45（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 499 / LOW 106 / INVALID 191
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 95.45（全链重定价，覆盖 100%）
最近结构参考: Flip 95（现价低于该位 0.8%）
量化视角： 负 Gamma（79万，无历史分位）｜由正转负（306万）｜现价位于 Flip 下方 0.75%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 100（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 95（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 80.0P — Vol 4,645 | 最新价 $0.50 | OI 942→5218 (ΔOI +4276张) | ΔOI/Volume 92.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4276张（+453.9% vs前日OI），连续性待观察（方向未知）
12-24 118.0C — Vol 4,554 | 最新价 $0.13 | OI 424→4351 (ΔOI +3927张) | ΔOI/Volume 86.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3927张（+926.2% vs前日OI），连续性待观察（方向未知）
12-24 112.0C — Vol 2,559 | 最新价 $0.41 | OI 224→2222 (ΔOI +1998张) | ΔOI/Volume 78.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1998张（+892.0% vs前日OI），连续性待观察（方向未知）
01-08 135.0C — Vol 1,842 | 最新价 $0.69 | OI 160→1624 (ΔOI +1464张) | ΔOI/Volume 79.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1464张（+915.0% vs前日OI），连续性待观察（方向未知）
12-31 100.0C — Vol 2,280 | 最新价 $5.00 | OI 2948→4402 (ΔOI +1454张) | ΔOI/Volume 63.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1454张（+49.3% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 13,119 张（Put 4,276 / Call 8,843），跨 3 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +9.7k / P +4.6k ｜ Activity HIGH ｜ 2D
12-31  C +4.1k / P +7.4k ｜ Activity HIGH ｜ 9D
01-08  C +2.9k / P +0.5k ｜ Activity HIGH ｜ 17D
01-15  C +3.1k / P -3.1k ｜ Activity HIGH ｜ 24D

📆 12-24 Forward Structure
存量OI: C 45.8k / P 28.7k，今日变化ΔOI: C +9.7k / P +4.6k，平值价格ATM: C $2.78 / P $3.20 ｜ ATM IV 100.9%，净 delta 敞口 -110k shares
Top ΔOI: P 90 +876
仓位参考: Max Pain 100 ｜ Call Wall 100（+5.6%，弱）（OI 2.6k） ｜ Put Wall 100（+5.6%）（OI 7.3k）
量化解读： 存量 Call 重｜ATM IV 100.9%｜历史 Rank 41%（近端代理）｜IV/RV 0.85×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 110,237 股

📆 12-31 Forward Structure
存量OI: C 29.5k / P 20.6k，今日变化ΔOI: C +4.1k / P +7.4k，平值价格ATM: C $5.12 / P $5.20 ｜ ATM IV 85.3%，净 delta 敞口 -92k shares
Top ΔOI: P 80 +4,276 ｜ C 100 +1,454 ｜ P 95 +1,368
仓位参考: Max Pain 100 ｜ Call Wall 100（+5.6%）（OI 4.4k） ｜ Put Wall 95（+0.3%，弱）（OI 1.7k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 85.3%｜历史 Rank 41%（近端代理）｜IV/RV 0.72×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 91,855 股

📆 01-08 Forward Structure
存量OI: C 11.6k / P 4.9k，今日变化ΔOI: C +2.9k / P +0.5k，平值价格ATM: C $7.04 / P $7.30 ｜ ATM IV 90.6%，净 delta 敞口 8k shares
Top ΔOI: C 135 +1,464
仓位参考: Max Pain 100 ｜ Put Wall 90（-5.0%）（OI 1.1k）
量化解读： 存量 Call 重｜ATM IV 90.6%｜历史 Rank 41%（近端代理）｜IV/RV 0.77×（近似）｜净 delta 敞口 正 8,007 股

📆 01-15 Forward Structure
存量OI: C 271.0k / P 240.9k，今日变化ΔOI: C +3.1k / P -3.1k，平值价格ATM: C $8.90 / P $9.00 ｜ ATM IV 92.0%，净 delta 敞口 254k shares
Top ΔOI: P 85 -1,516 ｜ P 180 -985 ｜ C 110 -865
仓位参考: Max Pain 105 ｜ Call Wall 100（+5.6%，弱）（OI 9.9k） ｜ Put Wall 100（+5.6%，弱）（OI 9.4k）
量化解读： 存量两侧均衡｜ATM IV 92.0%｜历史 Rank 41%（近端代理）｜IV/RV 0.78×（近似）｜净 delta 敞口 正 254,310 股

📅 事件差分（观察，非因果）: 12-24（2D）ATM IV 100.9% vs 12-31 85.3%（差 +15.6pp）——覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 3 ｜ ? 1（? put_buy_confirmation）
验证状态: N=125 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=125）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-22/NBIS_morning.json