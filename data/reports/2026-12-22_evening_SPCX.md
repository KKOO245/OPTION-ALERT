# 期权晚报 2026-12-22（快照 16:40 ET）

📊 市场环境

SPY $728.70 ｜ QQQ $669.19
VIX 17.35 ↑2.1%（5D -31.7%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 44.1（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-22 21:40） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-23 08:30　【高】Personal Spending MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】PCE 物价 Price Index MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】Personal Income MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.7
- 周三 12-23 08:30　【高】GDP 增速 Rate QoQ Final　预测 4.3 ｜ 实际 待公布 ｜ 前值 2.2
- 周三 12-23 08:30　【高】耐用品订单 Orders MoM　预测 -0.6 ｜ 实际 待公布 ｜ 前值 0.2

🔍 重点速览
🟡 **近现价集中开仓**: 12-23 145P ΔOI +5,463（距现价 -3.6%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-23 160C ΔOI +13,212 占该期限总 OI 17.1%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## SPCX---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SPCX: 今开 151.04 → 收盘 150.35（-0.5%） ｜ 今日高 152.60 ｜ 低 146.95 ｜ 昨收 151.77 → 收盘 150.35（-0.9%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.43 | OI比 0.80 | ATM IV 47.1% | Skew -2.2pp | Term 1.08 | ExpMove ±2.0%（近端） | Rank 17%
量化视角： IV 历史低位（Rank 17%，期权偏便宜）｜期限结构正常（Term 1.08）｜Put 保护异常便宜（Skew -2.2pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.80）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.43×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.80×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-23（1D）±2.0% ｜ 12-24（2D）±0.0% ｜ 12-28（6D）±3.4% ｜ 12-30（8D）±4.4%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 95,606,580 | GEX Change vs 上次快照 20,553,275 | Flip: Primary Flip: 145.59（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 617 / LOW 242 / INVALID 1539
结构观察区: Primary Flip 145.59（全链重定价，覆盖 99%）
Call Wall 160（弱结构｜现价低于该位 6.0%）
最近结构参考: Flip 146（现价高于该位 3.3%）
量化视角： 正 Gamma（9561万，无历史分位）｜正 Gamma 增强（+2055万）｜现价位于 Flip 上方 3.27%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 150（MaxPain，仅结算参考）；上方 160（Call Wall，弱结构）。
• Gamma 区域：切换参考 146（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 125.0P — Vol 4,705 | 最新价 $0.54 | OI 37632→45272 (ΔOI +7640张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7640张（+20.3% vs前日OI），连续性待观察（方向未知）
12-31 130.0P — Vol 3,055 | 最新价 $0.15 | OI 3256→10016 (ΔOI +6760张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6760张（+207.6% vs前日OI），连续性待观察（方向未知）
01-15 165.0P — Vol 447 | 最新价 $14.75 | OI 2151→7643 (ΔOI +5492张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5492张（+255.3% vs前日OI），连续性待观察（方向未知）
12-24 157.5C — Vol 5,414 | 最新价 $0.60 | OI 1121→5748 (ΔOI +4627张) | ΔOI/Volume 85.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4627张（+412.8% vs前日OI），连续性待观察（方向未知）
12-31 155.0C — Vol 3,891 | 最新价 $2.57 | OI 6462→10795 (ΔOI +4333张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4333张（+67.0% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 28,852 张（Put 19,892 / Call 8,960），跨 3 个期限｜有实质成本保护 1 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-23  C +28.3k / P +16.2k ｜ Activity HIGH ｜ 1D
12-24  C +15.5k / P +10.2k ｜ Activity HIGH ｜ 2D
12-28  C +5.2k / P +1.8k ｜ Activity HIGH ｜ 6D
12-30  C +1.7k / P +0.6k ｜ Activity HIGH ｜ 8D

📆 12-23 Forward Structure
存量OI: C 42.9k / P 34.2k，今日变化ΔOI: C +28.3k / P +16.2k，平值价格ATM: C $1.68 / P $1.32 ｜ ATM IV 47.1%，净 delta 敞口 -11k shares
Top ΔOI: C 160 +13,212 ｜ P 145 +5,463 ｜ C 155 +3,846
仓位参考: Max Pain 150 ｜ Call Wall 160（+6.4%）（OI 14.6k） ｜ Put Wall 145（-3.6%）（OI 11.0k）
量化解读： 存量 Call 重｜ATM IV 47.1%｜历史 Rank 17%（近端代理）｜IV/RV 1.30×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 10,787 股

📆 12-24 Forward Structure
存量OI: C 122.5k / P 79.9k，今日变化ΔOI: C +15.5k / P +10.2k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 74.8%，净 delta 敞口 -298k shares
Top ΔOI: C 160 +5,610 ｜ C 155 +3,726 ｜ C 157 +2,232
仓位参考: Max Pain 145 ｜ Call Wall 160（+6.4%，弱）（OI 22.9k） ｜ Put Wall 140（-6.9%）（OI 9.3k）
量化解读： 存量 Call 重｜ATM IV 74.8%｜历史 Rank 17%（近端代理）｜IV/RV 2.06×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 298,022 股

📆 12-28 Forward Structure
存量OI: C 15.6k / P 5.1k，今日变化ΔOI: C +5.2k / P +1.8k，平值价格ATM: C $2.74 / P $2.41 ｜ ATM IV 33.5%，净 delta 敞口 22k shares
Top ΔOI: C 160 +1,535 ｜ C 165 +956 ｜ C 155 +777
仓位参考: Max Pain 143 ｜ Call Wall 140（-6.9%，弱）（OI 3.0k） ｜ Put Wall 147（-2.2%，弱）（OI 0.7k）
量化解读： 存量 Call 重｜ATM IV 33.5%｜历史 Rank 17%（近端代理）｜IV/RV 0.92×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 22,390 股

📆 12-30 Forward Structure
存量OI: C 4.0k / P 2.0k，今日变化ΔOI: C +1.7k / P +0.6k，平值价格ATM: C $3.80 / P $2.86 ｜ ATM IV 39.0%，净 delta 敞口 44k shares
Top ΔOI: C 147 +482 ｜ C 160 +277 ｜ C 155 +229
仓位参考: Max Pain 147 ｜ Call Wall 160（+6.4%，弱）（OI 0.7k） ｜ Put Wall 137（-8.9%，弱）（OI 0.3k）
量化解读： 存量 Call 重｜ATM IV 39.0%｜历史 Rank 17%（近端代理）｜IV/RV 1.08×（近似）｜净 delta 敞口 正 43,637 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-22/SPCX_evening.json