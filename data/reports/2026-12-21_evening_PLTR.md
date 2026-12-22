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
🟡 **近现价集中开仓**: 12-24 212C ΔOI +5,426（距现价 +2.6%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 01-08 120P ΔOI +4,208 占该期限总 OI 16.2%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## PLTR---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
PLTR: 今开 206.42 → 收盘 207.04（+0.3%） ｜ 今日高 210.97 ｜ 低 204.71 ｜ 昨收 204.26 → 收盘 207.04（+1.4%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.43 | OI比 0.40 | ATM IV 44.1% | Skew 4.1pp | Term 0.97 | ExpMove ±3.2%（近端） | Rank 10%
量化视角： IV 历史低位（Rank 10%，期权偏便宜）｜期限结构正常（Term 0.97）｜保护溢价中性（Skew 4.1pp）｜存量 Call 偏重（OI比 0.40）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.43×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.40×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-24（3D）±3.2% ｜ 12-31（10D）±5.3% ｜ 01-08（18D）±7.7% ｜ 01-15（25D）±8.9%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 93,150,789 | GEX Change vs 上次快照 10,035,451 | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 399 / LOW 114 / INVALID 147
结构观察区: NO_CROSS
Call Wall 200（现价高于该位 3.5%）
最近结构参考: Call Wall 200（现价高于该位 3.5%）
量化视角： 正 Gamma（9315万，无历史分位）｜正 Gamma 增强（+1004万）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 185（MaxPain，仅结算参考） / 200（Call Wall）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-24 212.5C — Vol 12,026 | 最新价 $1.21 | OI 165→5591 (ΔOI +5426张) | ΔOI/Volume 45.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5426张（+3288.5% vs前日OI），连续性待观察（方向未知）
12-24 207.5C — Vol 7,070 | 最新价 $3.10 | OI 384→5772 (ΔOI +5388张) | ΔOI/Volume 76.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5388张（+1403.1% vs前日OI），连续性待观察（方向未知）
12-24 200.0C — Vol 2,323 | 最新价 $8.00 | OI 15394→20173 (ΔOI +4779张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4779张（+31.0% vs前日OI），连续性待观察（方向未知）
01-08 120.0P — Vol 6 | 最新价 $0.02 | OI 172→4380 (ΔOI +4208张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4208张（+2446.5% vs前日OI），连续性待观察（方向未知）
12-31 135.0P — Vol 33 | 最新价 $0.02 | OI 1309→4668 (ΔOI +3359张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3359张（+256.6% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 23,160 张（Put 7,567 / Call 15,593），跨 3 个期限｜远端彩票/名义（2 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +29.5k / P +9.1k ｜ Activity HIGH ｜ 3D
12-31  C +3.1k / P +6.2k ｜ Activity HIGH ｜ 10D
01-08  C +2.2k / P +5.6k ｜ Activity HIGH ｜ 18D
01-15  C +2.9k / P +2.4k ｜ Activity MEDIUM △ ｜ 25D

📆 12-24 Forward Structure
存量OI: C 92.0k / P 36.7k，今日变化ΔOI: C +29.5k / P +9.1k，平值价格ATM: C $3.10 / P $3.45 ｜ ATM IV 44.1%，净 delta 敞口 973k shares
Top ΔOI: C 212 +5,426 ｜ C 207 +5,388 ｜ C 200 +4,779
仓位参考: Max Pain 185 ｜ Call Wall 200（-3.4%）（OI 20.2k） ｜ Put Wall 190（-8.2%，弱）（OI 1.5k）
量化解读： 存量 Call 重｜ATM IV 44.1%｜历史 Rank 10%（近端代理）｜IV/RV 0.87×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 973,234 股

📆 12-31 Forward Structure
存量OI: C 25.3k / P 20.0k，今日变化ΔOI: C +3.1k / P +6.2k，平值价格ATM: C $5.40 / P $5.55 ｜ ATM IV 40.1%，净 delta 敞口 80k shares
Top ΔOI: C 220 +553 ｜ P 200 +452
仓位参考: Max Pain 182 ｜ Call Wall 200（-3.4%，弱）（OI 3.6k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 40.1%｜历史 Rank 10%（近端代理）｜IV/RV 0.79×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 80,378 股

📆 01-08 Forward Structure
存量OI: C 15.8k / P 10.2k，今日变化ΔOI: C +2.2k / P +5.6k，平值价格ATM: C $8.65 / P $7.35 ｜ ATM IV 41.2%，净 delta 敞口 47k shares
Top ΔOI: C 215 +420 ｜ P 200 +409
仓位参考: Max Pain 180 ｜ Call Wall 215（+3.8%，弱）（OI 1.7k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 41.2%｜历史 Rank 10%（近端代理）｜IV/RV 0.81×（近似）｜净 delta 敞口 正 46,978 股

01-15（MEDIUM △）Top ΔOI: 220C +1,547 ｜ 200P +1,183
01-15（MEDIUM △）仓位参考: Max Pain 140 ｜ Call Wall 200（-3.4%，弱）（OI 26.4k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-21/PLTR_evening.json