# 期权晚报 2026-12-23（快照 21:00 ET）

📊 市场环境

SPY $734.44 ｜ QQQ $677.26
VIX 15.68 ↓9.6%（5D -34.0%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 48.7（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-24 01:04） ｜ ΔOI 口径：跨源衔接（LOW，仅作参考，不进 Activity）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-23 08:30　【高】Personal Spending MoM　预测 0.3 ｜ 实际 0.4 ｜ 前值 0.2　✅ 今日已公布
- 周三 12-23 08:30　【高】PCE 物价 Price Index MoM　预测 0.2 ｜ 实际 0.2 ｜ 前值 0.3　✅ 今日已公布
- 周三 12-23 08:30　【高】Personal Income MoM　预测 0.3 ｜ 实际 0.3 ｜ 前值 0.8　✅ 今日已公布
- 周三 12-23 08:30　【高】GDP 增速 Rate QoQ Final　预测 4.3 ｜ 实际 4.3 ｜ 前值 2.2　✅ 今日已公布
- 周三 12-23 08:30　【高】耐用品订单 Orders MoM　预测 -0.6 ｜ 实际 -1.6 ｜ 前值 0.2　✅ 今日已公布

🔍 重点速览
🔴 **事件差分**: 12-24（1D）ATM IV 130.4% vs 12-31 83.0%（差 +47.4pp），覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-24 40C ΔOI +1,190（距现价 -0.2%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 01-08 50C ΔOI +1,681 占该期限总 OI 24.2%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## MP---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
MP: 今开 43.01 → 收盘 40.08（-6.8%） ｜ 今日高 45.39 ｜ 低 38.79 ｜ 昨收 40.83 → 收盘 40.08（-1.8%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-30，窗口结束前不做对错判定）

Options: P/C成交量 0.56 | OI比 0.60 | ATM IV 130.4% | Skew -8.6pp | Term 0.57 | ExpMove ±4.9%（近端） | Rank 98%
量化视角： IV 历史高位（Rank 98%，期权偏贵）｜期限结构倒挂（Term 0.57，近月 IV 高于远月）｜Put 保护异常便宜（Skew -8.6pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.60）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.56×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.60×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-24（1D）±4.9% ｜ 12-31（8D）±10.1% ｜ 01-08（16D）±9.5% ｜ 01-15（23D）±15.5%
   ⇒ IV–VIX Spread: +114.7pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 5,848,165 | GEX Change vs 上次快照 -1,969,939 | Flip: Primary Flip: 35.95（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 97%（带内） ｜ IV 有效性: VALID 261 / LOW 104 / INVALID 195
结构观察区: Primary Flip 35.95（全链重定价，覆盖 97%）
Put Wall 40（弱结构｜现价高于该位 0.2%） | Call Wall 40（弱结构｜现价高于该位 0.2%）
最近结构参考: Put Wall 40（现价高于该位 0.2%）
量化视角： 正 Gamma（585万，无历史分位）｜正 Gamma 减弱（197万）｜现价位于 Flip 上方 11.50%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 40（Put Wall，弱结构） / 36（MaxPain，仅结算参考） / 40（Call Wall，弱结构）。
• Gamma 区域：切换参考 36（全链重定价，覆盖 97%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 39.0P — Vol 114 | 最新价 $2.70 | OI 0→1989 (ΔOI +1989张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增1989张（前日OI缺失），值得跟踪（方向未知）
01-15 39.5C — Vol 51 | 最新价 $3.21 | OI 0→1791 (ΔOI +1791张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增1791张（前日OI缺失），值得跟踪（方向未知）
01-08 50.0C — Vol 6,906 | 最新价 $0.41 | OI 95→1776 (ΔOI +1681张) | ΔOI/Volume 24.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1681张（+1769.5% vs前日OI），连续性待观察（方向未知）
12-31 45.0C — Vol 2,334 | 最新价 $0.51 | OI 312→1575 (ΔOI +1263张) | ΔOI/Volume 54.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1263张（+404.8% vs前日OI），连续性待观察（方向未知）
12-24 40.0C — Vol 960 | 最新价 $1.06 | OI 339→1529 (ΔOI +1190张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1190张（+351.0% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 7,914 张（Put 1,989 / Call 5,925），跨 4 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $1M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +7.8k / P +3.6k ｜ Activity HIGH ｜ 1D（新行权价 C 0.2k / P 41）
12-31  C +7.1k / P +1.3k ｜ Activity HIGH ｜ 8D（新行权价 C 25 / P 89）
01-08  C +2.9k / P +0.8k ｜ Activity HIGH ｜ 16D（新行权价 C 0.1k / P 54）
01-15  C -2.2k / P -1.4k ｜ Activity MEDIUM △ ｜ 23D（新行权价 C 2.9k / P 2.3k）
※ ΔOI 口径：跨源衔接（LOW，仅作参考，不进 Activity） —— 跨源衔接（YFINANCE → CBOE，隔 1 个交易日）：口径同源但含少量合约噪声，仅作参考

📆 12-24 Forward Structure
存量OI: C 12.6k / P 7.6k，今日变化ΔOI: C +7.8k / P +3.6k（新行权价 C 0.2k / P 41），平值价格ATM: C $1.06 / P $0.89 ｜ ATM IV 130.4%，净 delta 敞口 291k shares
Top ΔOI: C 40 +1,190 ｜ P 39 +652 ｜ C 42 +625
仓位参考: Max Pain 36 ｜ Call Wall 40（-0.2%）（OI 1.5k） ｜ Put Wall 39（-2.7%，弱）（OI 0.7k）
量化解读： 存量 Call 重｜ATM IV 130.4%｜历史 Rank 98%（近端代理）｜IV/RV 1.74×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 291,255 股

📆 12-31 Forward Structure
存量OI: C 10.4k / P 3.2k，今日变化ΔOI: C +7.1k / P +1.3k（新行权价 C 25 / P 89），平值价格ATM: C $2.03 / P $2.00 ｜ ATM IV 83.0%，净 delta 敞口 190k shares
Top ΔOI: C 45 +1,263 ｜ C 43 +1,160 ｜ C 40 +1,013
仓位参考: Max Pain 37 ｜ Call Wall 40（-0.2%，弱）（OI 1.4k） ｜ Put Wall 37（-7.7%，弱）（OI 0.3k）
量化解读： 存量 Call 重｜ATM IV 83.0%｜历史 Rank 98%（近端代理）｜IV/RV 1.11×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 190,148 股

📆 01-08 Forward Structure
存量OI: C 4.6k / P 2.4k，今日变化ΔOI: C +2.9k / P +0.8k（新行权价 C 0.1k / P 54），平值价格ATM: C $2.08 / P $1.72 ｜ ATM IV 80.8%，净 delta 敞口 57k shares
Top ΔOI: C 50 +1,681 ｜ C 43 +216
仓位参考: Max Pain 39 ｜ Call Wall 40（-0.2%，弱）（OI 0.4k） ｜ Put Wall 42（+4.8%，弱）（OI 0.3k）
量化解读： 存量 Call 重｜ATM IV 80.8%｜历史 Rank 98%（近端代理）｜IV/RV 1.08×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 57,473 股

01-15（MEDIUM △）Top ΔOI: 35C -2,076 ｜ 30C -1,859
01-15（MEDIUM △）仓位参考: Max Pain 40 ｜ Call Wall 40（-0.2%，弱）（OI 9.5k） ｜ Put Wall 40（-0.2%，弱）（OI 9.6k）

📅 事件差分（观察，非因果）: 12-24（1D）ATM IV 130.4% vs 12-31 83.0%（差 +47.4pp）——覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime DOWN | Location near_put_concentration | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-23/MP_evening.json