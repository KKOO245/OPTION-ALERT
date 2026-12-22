# 期权晚报 2026-12-21（快照 21:35 ET）

📊 市场环境

SPY $731.48 ｜ QQQ $677.99
VIX 17.00 ↓2.2%（5D -30.9%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 40.1（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-12-17 01:04） —— 已自动降级 ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-23 08:30　【高】Personal Spending MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】PCE 物价 Price Index MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】Personal Income MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.7
- 周三 12-23 08:30　【高】GDP 增速 Rate QoQ Final　预测 4.3 ｜ 实际 待公布 ｜ 前值 2.2
- 周三 12-23 08:30　【高】耐用品订单 Orders MoM　预测 -0.6 ｜ 实际 待公布 ｜ 前值 0.2

🔍 重点速览
🟡 **近现价集中开仓**: 12-24 5C ΔOI +1,012（距现价 -3.8%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 01-08 6C ΔOI +950 占该期限总 OI 18.2%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## USAR---YAHOO

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
USAR: 今开 5.24 → 收盘 5.20（-0.8%） ｜ 今日高 5.52 ｜ 低 5.07 ｜ 昨收 5.09 → 收盘 5.20（+2.2%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.27 | OI比 0.34 | ATM IV 100.4% | Skew 6.5pp | Term 0.92 | ExpMove ±8.5%（近端） | Rank 30%
量化视角： IV 中性（Rank 30%）｜期限结构正常（Term 0.92）｜保护溢价显著（Skew 6.5pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.34）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.27×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.34×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-24（3D）±8.5% ｜ 12-31（10D）±12.7% ｜ 01-08（18D）±17.3% ｜ 01-15（25D）±21.4%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 1,502,431 | GEX Change vs 上次快照 -1,000,321 | Flip: Primary Flip: 4.64（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 182 / LOW 100 / INVALID 26
结构观察区: Primary Flip 4.64（全链重定价，覆盖 100%）
最近结构参考: Flip 5（现价高于该位 12.0%）
量化视角： 正 Gamma（150万，无历史分位）｜正 Gamma 减弱（100万）｜现价位于 Flip 上方 12.04%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 5（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 5（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 8.0C — Vol 502 | 最新价 $0.08 | OI 18795→48491 (ΔOI +29696张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增29696张（+158.0% vs前日OI），连续性待观察（方向未知）
01-15 8.0P — Vol 3 | 最新价 $2.89 | OI 28806→32028 (ΔOI +3222张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增3222张（+11.2% vs前日OI），值得跟踪（方向未知）
01-15 5.0C — Vol 1,082 | 最新价 $0.66 | OI 172→2847 (ΔOI +2675张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2675张（+1555.2% vs前日OI），连续性待观察（方向未知）
01-15 5.0P — Vol 365 | 最新价 $0.45 | OI 1156→3162 (ΔOI +2006张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2006张（+173.5% vs前日OI），连续性待观察（方向未知）
01-15 6.0C — Vol 241 | 最新价 $0.26 | OI 1357→2968 (ΔOI +1611张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1611张（+118.7% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 39,210 张（Put 5,228 / Call 33,982），跨 1 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $1M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +2.2k / P +0.2k ｜ Activity HIGH ｜ 3D
12-31  C +1.0k / P +1.1k ｜ Activity HIGH ｜ 10D（新行权价 C 76 / P 0.2k）
01-08  C +1.7k / P +0.3k ｜ Activity HIGH ｜ 18D（新行权价 C 0.4k / P 0.1k）
01-15  C +34.1k / P +4.0k ｜ Activity MEDIUM △ ｜ 25D

📆 12-24 Forward Structure
存量OI: C 8.8k / P 3.0k，今日变化ΔOI: C +2.2k / P +0.2k，平值价格ATM: C $0.34 / P $0.10 ｜ ATM IV 100.4%，净 delta 敞口 100k shares
Top ΔOI: C 5 +1,012
仓位参考: Max Pain 5 ｜ Call Wall 5（-3.8%，弱）（OI 1.0k） ｜ Put Wall 5（-3.8%）（OI 0.9k）
量化解读： 存量 Call 重｜ATM IV 100.4%｜历史 Rank 30%（近端代理）｜IV/RV 0.84×（近似）｜净 delta 敞口 正 100,244 股

📆 12-31 Forward Structure
存量OI: C 11.2k / P 2.4k，今日变化ΔOI: C +1.0k / P +1.1k（新行权价 C 76 / P 0.2k），平值价格ATM: C $0.44 / P $0.22 ｜ ATM IV 99.0%，净 delta 敞口 -23k shares
Top ΔOI: P 5 +324
仓位参考: Max Pain 6 ｜ Put Wall 5（-3.8%，弱）（OI 0.3k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 99.0%｜历史 Rank 30%（近端代理）｜IV/RV 0.83×（近似）｜净 delta 敞口 负 22,726 股

📆 01-08 Forward Structure
存量OI: C 3.8k / P 1.4k，今日变化ΔOI: C +1.7k / P +0.3k（新行权价 C 0.4k / P 0.1k），平值价格ATM: C $0.54 / P $0.36 ｜ ATM IV 92.0%，净 delta 敞口 30k shares
Top ΔOI: C 5 +218
仓位参考: Max Pain 6 ｜ Call Wall 5.5（+5.8%，弱）（OI 0.3k） ｜ Put Wall 5（-3.8%，弱）（OI 0.3k）
量化解读： 存量 Call 重｜ATM IV 92.0%｜历史 Rank 30%（近端代理）｜IV/RV 0.77×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 29,707 股

01-15（MEDIUM △）Top ΔOI: 8C +29,696 ｜ 8P +3,222
01-15（MEDIUM △）仓位参考: Max Pain 10

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-21/USAR_evening.json