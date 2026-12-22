# 期权晨报 2026-12-21（快照 10:21 ET）

📊 市场环境

SPY $731.32 ｜ QQQ $677.99
VIX 17.79 ↑2.3%（5D -27.7%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 40.1（fear）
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
🔴 **事件差分**: 12-23（2D）ATM IV 51.2% vs 12-24 0.0%（差 +51.2pp），覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🔵 **期限 OI 集中**: 12-23 46C ΔOI +2,193 占该期限总 OI 11.6%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## SLV---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SLV  昨收 38.51 → 今开 38.16（-0.9%） | 较昨收变动（含盘初走势） ｜ 今日高 38.20 ｜ 低 37.81

Options: P/C成交量 0.51 | OI比 0.58 | ATM IV 44.4% | Skew 0.6pp | Term 0.85 | ExpMove ±3.3%（近端） | Rank 70%
量化视角： IV 中性（Rank 70%）｜期限结构倒挂（Term 0.85，近月 IV 高于远月）｜保护溢价薄（Skew 0.6pp）｜存量 Call 偏重（OI比 0.58）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.51×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.58×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-23（2D）±3.3% ｜ 12-24（3D）±0.0% ｜ 12-28（7D）±4.4% ｜ 12-30（9D）±5.6%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 33,553,773 | GEX Change vs 上次快照 -2,546,482 | Flip: Primary Flip: 36.57（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 98%（带内） ｜ IV 有效性: VALID 756 / LOW 290 / INVALID 836
结构观察区: Primary Flip 36.57（全链重定价，覆盖 98%）
Put Wall 35（弱结构｜现价高于该位 8.1%）
最近结构参考: Flip 37（现价高于该位 3.4%）
量化视角： 正 Gamma（3355万，无历史分位）｜正 Gamma 减弱（255万）｜现价位于 Flip 上方 3.45%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 35（Put Wall，弱结构）；上方 39（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 37（全链重定价，覆盖 98%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 40.0C — Vol 23,252 | 最新价 $1.31 | OI 39865→56437 (ΔOI +16572张) | ΔOI/Volume 71.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增16572张（+41.6% vs前日OI），连续性待观察（方向未知）
01-15 40.0P — Vol 21,209 | 最新价 $2.66 | OI 17679→32442 (ΔOI +14763张) | ΔOI/Volume 69.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增14763张（+83.5% vs前日OI），连续性待观察（方向未知）
12-31 67.0C — Vol 7,002 | 最新价 $0.01 | OI 4755→10311 (ΔOI +5556张) | ΔOI/Volume 79.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5556张（+116.8% vs前日OI），连续性待观察（方向未知）
12-24 40.0C — Vol 7,528 | 最新价 $0.31 | OI 2532→7587 (ΔOI +5055张) | ΔOI/Volume 67.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5055张（+199.6% vs前日OI），连续性待观察（方向未知）
01-08 21.0P — Vol 3,713 | 最新价 $0.02 | OI 10→3700 (ΔOI +3690张) | ΔOI/Volume 99.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3690张（+36900.0% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 45,636 张（Put 18,453 / Call 27,183），跨 4 个期限｜有实质成本保护 1 档（权利金 >$1，买/卖方向不可观测）｜远端彩票/名义（1 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 19.9k / P 11.6k，今日成交量: C 7.7k / P 3.9k，平值价格ATM: C $0.12 / P $0.25 ｜ ATM IV 44.4%，预期波动 ±1.0%，Max Pain 39
Top ΔOI: C 39 +1,538 ｜ P 36 +894 ｜ C 39 +808

📆 Forward Expiration Structure

12-23  C +6.7k / P +1.5k ｜ Activity HIGH ｜ 2D
12-24  C +9.9k / P +2.4k ｜ Activity HIGH ｜ 3D
12-28  C +3.3k / P +1.2k ｜ Activity HIGH ｜ 7D
12-30  C +0.9k / P +0.3k ｜ Activity HIGH ｜ 9D

📆 12-23 Forward Structure
存量OI: C 12.6k / P 6.4k，今日变化ΔOI: C +6.7k / P +1.5k，平值价格ATM: C $0.57 / P $0.67 ｜ ATM IV 51.2%，净 delta 敞口 -31k shares
Top ΔOI: C 40 +1,479
仓位参考: Max Pain 39 ｜ Call Wall 40（+5.7%）（OI 4.0k） ｜ Put Wall 36.5（-3.5%，弱）（OI 1.0k）
量化解读： 存量 Call 重｜ATM IV 51.2%｜历史 Rank 70%（近端代理）｜IV/RV 1.09×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 31,480 股

📆 12-24 Forward Structure
存量OI: C 56.5k / P 25.7k，今日变化ΔOI: C +9.9k / P +2.4k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 0.0%，净 delta 敞口 77k shares
Top ΔOI: C 40 +5,055
仓位参考: Max Pain 40 ｜ Call Wall 40（+5.7%，弱）（OI 7.6k） ｜ Put Wall 35（-7.5%）（OI 7.8k）
量化解读： 存量 Call 重｜净 delta 敞口 正 77,295 股

📆 12-28 Forward Structure
存量OI: C 5.3k / P 2.5k，今日变化ΔOI: C +3.3k / P +1.2k，平值价格ATM: C $0.82 / P $0.86 ｜ ATM IV 40.1%，净 delta 敞口 9k shares
仓位参考: Max Pain 38 ｜ Call Wall 41（+8.4%，弱）（OI 0.6k） ｜ Put Wall 38（+0.4%，弱）（OI 0.3k）
量化解读： 存量 Call 重｜ATM IV 40.1%｜历史 Rank 70%（近端代理）｜IV/RV 0.85×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 9,383 股

📆 12-30 Forward Structure
存量OI: C 1.8k / P 1.0k，今日变化ΔOI: C +0.9k / P +0.3k，平值价格ATM: C $1.09 / P $1.03 ｜ ATM IV 43.5%，净 delta 敞口 5k shares
Top ΔOI: C 40 +238
仓位参考: Max Pain 38 ｜ Call Wall 40（+5.7%）（OI 0.4k） ｜ Put Wall 36.5（-3.5%，弱）（OI 0.1k）
量化解读： 存量 Call 重｜ATM IV 43.5%｜历史 Rank 70%（近端代理）｜IV/RV 0.92×（近似）｜净 delta 敞口 正 4,548 股

📅 事件差分（观察，非因果）: 12-23（2D）ATM IV 51.2% vs 12-24 0.0%（差 +51.2pp）——覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-21/SLV_morning.json