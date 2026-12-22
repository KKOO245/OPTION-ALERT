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
🟡 **近现价集中开仓**: 12-23 140C ΔOI +4,682（距现价 -1.0%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## NVDA---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
NVDA: 今开 145.01 → 收盘 141.44（-2.5%） ｜ 今日高 145.93 ｜ 低 140.19 ｜ 昨收 141.22 → 收盘 141.44（+0.2%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.62 | OI比 0.40 | ATM IV 51.6% | Skew -1.2pp | Term 1.16 | ExpMove ±3.1%（近端） | Rank 70%
量化视角： IV 中性（Rank 70%）｜期限结构正常偏陡（Term 1.16）｜Put 保护异常便宜（Skew -1.2pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.40）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.62×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.40×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-23（2D）±3.1% ｜ 12-24（3D）±0.0% ｜ 12-28（7D）±4.3% ｜ 12-30（9D）±5.7%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 299,435,743 | GEX Change vs 上次快照 -27,019,987 | Flip: Primary Flip: 131.09（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 719 / LOW 270 / INVALID 1667
结构观察区: Primary Flip 131.09（全链重定价，覆盖 99%）
最近结构参考: Flip 131（现价高于该位 7.9%）
量化视角： 正 Gamma（2.99亿，无历史分位）｜正 Gamma 减弱（2702万）｜现价位于 Flip 上方 7.89%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 130（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 131（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-24 139.0C — Vol 788 | 最新价 $4.05 | OI 1343→33526 (ΔOI +32183张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增32183张（+2396.3% vs前日OI），连续性待观察（方向未知）
12-24 145.0C — Vol 45,639 | 最新价 $1.26 | OI 13083→44815 (ΔOI +31732张) | ΔOI/Volume 69.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增31732张（+242.5% vs前日OI），连续性待观察（方向未知）
01-08 80.0P — Vol 22 | 最新价 $0.02 | OI 1633→30354 (ΔOI +28721张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增28721张（+1758.8% vs前日OI），连续性待观察（方向未知）
12-24 138.0C — Vol 742 | 最新价 $4.76 | OI 1966→27223 (ΔOI +25257张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增25257张（+1284.7% vs前日OI），连续性待观察（方向未知）
12-24 144.0C — Vol 12,582 | 最新价 $1.58 | OI 7867→32272 (ΔOI +24405张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增24405张（+310.2% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 142,298 张（Put 28,721 / Call 113,577），跨 2 个期限｜远端彩票/名义（1 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-23  C +30.8k / P +13.7k ｜ Activity HIGH ｜ 2D
12-24  C +155.0k / P +31.5k ｜ Activity HIGH ｜ 3D
12-28  C +8.1k / P +5.1k ｜ Activity HIGH ｜ 7D
12-30  C +4.1k / P +5.8k ｜ Activity HIGH ｜ 9D

📆 12-23 Forward Structure
存量OI: C 104.8k / P 41.5k，今日变化ΔOI: C +30.8k / P +13.7k，平值价格ATM: C $2.42 / P $1.92 ｜ ATM IV 51.6%，净 delta 敞口 464k shares
Top ΔOI: C 140 +4,682 ｜ C 155 +2,868
仓位参考: Max Pain 130 ｜ Call Wall 140（-1.0%，弱）（OI 10.7k） ｜ Put Wall 130（-8.1%，弱）（OI 3.5k）
量化解读： 存量 Call 重｜ATM IV 51.6%｜历史 Rank 70%（近端代理）｜IV/RV 0.71×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 464,186 股

📆 12-24 Forward Structure
存量OI: C 483.5k / P 216.0k，今日变化ΔOI: C +155.0k / P +31.5k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 61.8%，净 delta 敞口 6.6M shares
Top ΔOI: C 139 +32,183 ｜ C 145 +31,732 ｜ C 138 +25,257
仓位参考: Max Pain 132 ｜ Call Wall 145（+2.5%，弱）（OI 44.8k） ｜ Put Wall 130（-8.1%，弱）（OI 11.7k）
量化解读： 存量 Call 重｜ATM IV 61.8%｜历史 Rank 70%（近端代理）｜IV/RV 0.85×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 6,607,595 股

📆 12-28 Forward Structure
存量OI: C 22.6k / P 12.3k，今日变化ΔOI: C +8.1k / P +5.1k，平值价格ATM: C $3.34 / P $2.79 ｜ ATM IV 39.3%，净 delta 敞口 214k shares
Top ΔOI: C 141 +1,360 ｜ P 137 +1,156 ｜ C 142 +1,150
仓位参考: Max Pain 131 ｜ Call Wall 150（+6.1%，弱）（OI 2.4k） ｜ Put Wall 137（-3.1%，弱）（OI 1.2k）
量化解读： 存量 Call 重｜ATM IV 39.3%｜历史 Rank 70%（近端代理）｜IV/RV 0.54×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 214,032 股

📆 12-30 Forward Structure
存量OI: C 18.0k / P 12.2k，今日变化ΔOI: C +4.1k / P +5.8k，平值价格ATM: C $4.25 / P $3.80 ｜ ATM IV 44.6%，净 delta 敞口 72k shares
Top ΔOI: P 135 +2,747 ｜ C 141 +798 ｜ C 140 +524
仓位参考: Max Pain 130 ｜ Call Wall 140（-1.0%，弱）（OI 1.9k） ｜ Put Wall 135（-4.6%）（OI 3.1k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 44.6%｜历史 Rank 70%（近端代理）｜IV/RV 0.61×（近似）｜净 delta 敞口 正 71,920 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-21/NVDA_evening.json