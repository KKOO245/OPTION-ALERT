# 期权晚报 2026-12-10（快照 16:40 ET）

📊 市场环境

SPY $703.50 ｜ QQQ $632.60
VIX 26.23 ↑26.5%（5D +42.1%） ｜ Vol Regime: STRESS
CNN 恐惧贪婪 24.1（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-12-10 01:04） —— 已自动降级 ｜ ΔOI 口径：跨源衔接（LOW，仅作参考，不进 Activity）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周四 12-10 08:30　【高】Core Inflation Rate MoM　预测 0.2 ｜ 实际 0.2 ｜ 前值 0.3　✅ 今日已公布
- 周四 12-10 08:30　【高】Core Inflation Rate YoY　预测 2.9 ｜ 实际 2.9 ｜ 前值 2.6　✅ 今日已公布
- 周四 12-10 08:30　【高】Inflation Rate MoM　预测 -0.1 ｜ 实际 -0.1 ｜ 前值 0.4　✅ 今日已公布
- 周四 12-10 08:30　【高】Inflation Rate YoY　预测 3.7 ｜ 实际 3.7 ｜ 前值 3.7　✅ 今日已公布

🔍 重点速览
🔴 **Vol Regime 升档**: ELEVATED → STRESS（vol_regime_v1）
   ⇒ 波动环境升档仅作环境标签，不判方向、不参与 Gate
🟡 **事件差分**: 12-11 ATM IV 92.2% vs 12-18 78.5%（差 +13.7pp）
   ⇒ 覆盖事件的期限隐含波动相对相邻期限偏高（观察，非因果）
🟡 **近现价集中开仓**: 12-11 6P ΔOI -588（距现价 -0.2%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## USAR---YAHOO

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
USAR: 今开 6.94 → 收盘 6.51（-6.2%） ｜ 今日高 7.13 ｜ 低 6.47 ｜ 昨收 7.07 → 收盘 6.51（-7.9%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.38 | OI比 0.18 | ATM IV 92.2% | Skew -15.9pp | Term 1.44 | ExpMove ±4.3%（近端） | Rank 23%
量化视角： IV 历史低位（Rank 23%，期权偏便宜）｜期限结构正常偏陡（Term 1.44）｜Put 保护异常便宜（Skew -15.9pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.18）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.38×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.18×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-11（1D）±4.3% ｜ 12-18（8D）±9.8% ｜ 12-24（14D）±13.1% ｜ 12-31（21D）±16.1%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 1,930,906 | GEX Change vs 上次快照 -608,322 | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 217 / LOW 108 / INVALID 41
结构观察区: NO_CROSS
量化视角： 正 Gamma（193万，无历史分位）｜正 Gamma 减弱（61万）｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 7（MaxPain，仅结算参考）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 6.0P — Vol 763 | 最新价 $0.03 | OI 435→1955 (ΔOI +1520张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1520张（+349.4% vs前日OI），连续性待观察（方向未知）
12-11 7.0C — Vol 5,328 | 最新价 $0.34 | OI 1625→2984 (ΔOI +1359张) | ΔOI/Volume 25.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1359张（+83.6% vs前日OI），连续性待观察（方向未知）
12-18 5.0P — Vol 1,010 | 最新价 $0.04 | OI 489→1400 (ΔOI +911张) | ΔOI/Volume 90.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增911张（+186.3% vs前日OI），连续性待观察（方向未知）
12-11 7.0P — Vol 402 | 最新价 $0.27 | OI 916→1741 (ΔOI +825张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增825张（+90.1% vs前日OI），连续性待观察（方向未知）
12-11 6.0C — Vol 906 | 最新价 $0.81 | OI 103→857 (ΔOI +754张) | ΔOI/Volume 83.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增754张（+732.0% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 5,369 张（Put 3,256 / Call 2,113），跨 2 个期限｜远端彩票/名义（1 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-11  C +50 / P -3.3k ｜ Activity HIGH ｜ 1D
12-18  C -0.1k / P +14.2k ｜ Activity HIGH ｜ 8D
12-24  C +53 / P -0.1k ｜ Activity HIGH ｜ 14D
12-31  C -22 / P -0.5k ｜ Activity HIGH ｜ 21D
※ ΔOI 口径：跨源衔接（LOW，仅作参考，不进 Activity） —— 跨源衔接（CBOE → YFINANCE，隔 1 个交易日）：口径同源但含少量合约噪声，仅作参考

📆 12-11 Forward Structure
存量OI: C 20.1k / P 3.7k，今日变化ΔOI: C +50 / P -3.3k，平值价格ATM: C $0.18 / P $0.10 ｜ ATM IV 92.2%，净 delta 敞口 142k shares
Top ΔOI: P 6 -1,520 ｜ P 7 -825 ｜ P 6 -588
仓位参考: Max Pain 7 ｜ Call Wall 7（+7.5%，弱）（OI 3.0k） ｜ Put Wall 7（+7.5%，弱）（OI 0.9k）
量化解读： 存量 Call 重｜ATM IV 92.2%｜历史 Rank 23%（近端代理）｜IV/RV 0.89×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 142,420 股

📆 12-18 Forward Structure
存量OI: C 98.6k / P 74.4k，今日变化ΔOI: C -0.1k / P +14.2k，平值价格ATM: C $0.44 / P $0.20 ｜ ATM IV 78.5%，净 delta 敞口 -1.6M shares
Top ΔOI: P 10 +10,519 ｜ P 9 +6,276
仓位参考: Max Pain 10 ｜ Call Wall 7（+7.5%，弱）（OI 2.4k） ｜ Put Wall 7（+7.5%，弱）（OI 4.3k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 78.5%｜历史 Rank 23%（近端代理）｜IV/RV 0.76×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 1,597,504 股

📆 12-24 Forward Structure
存量OI: C 4.8k / P 1.0k，今日变化ΔOI: C +53 / P -0.1k，平值价格ATM: C $0.58 / P $0.27 ｜ ATM IV 87.1%，净 delta 敞口 4k shares
仓位参考: Max Pain 7 ｜ Call Wall 6.5（-0.2%，弱）（OI 0.4k） ｜ Put Wall 7（+7.5%）（OI 0.2k）
量化解读： 存量 Call 重｜ATM IV 87.1%｜历史 Rank 23%（近端代理）｜IV/RV 0.84×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 4,434 股

📆 12-31 Forward Structure
存量OI: C 5.7k / P 1.1k，今日变化ΔOI: C -22 / P -0.5k，平值价格ATM: C $0.70 / P $0.35 ｜ ATM IV 83.8%，净 delta 敞口 32k shares
Top ΔOI: P 6 -138 ｜ P 6 -94
仓位参考: Max Pain 7 ｜ Put Wall 6（-7.8%，弱）（OI 0.1k）
量化解读： 存量 Call 重｜ATM IV 83.8%｜历史 Rank 23%（近端代理）｜IV/RV 0.81×（近似）｜净 delta 敞口 正 31,720 股

📅 事件差分（观察，非因果）: 12-11（1D）ATM IV 92.2% vs 12-18 78.5%（差 +13.7pp）——覆盖 Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-10/USAR_evening.json