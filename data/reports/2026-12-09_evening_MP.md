# 期权晚报 2026-12-09（快照 16:40 ET）

📊 市场环境

SPY $724.75 ｜ QQQ $653.69
VIX 20.73 ↓5.0%（5D +12.8%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 28.8（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-11-23 17:05） —— 已自动降级 ｜ ΔOI 口径：跨源衔接（LOW，仅作参考，不进 Activity）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-09 10:00　【高】成屋销售　预测 3.65 ｜ 实际 3.49 ｜ 前值 3.72　✅ 今日已公布
- 周三 12-09 14:00　【高】美联储利率决议　预测 4.25 ｜ 实际 4.25 ｜ 前值 4　✅ 今日已公布
- 周四 12-10 08:30　【高】Core Inflation Rate MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周四 12-10 08:30　【高】Core Inflation Rate YoY　预测 2.9 ｜ 实际 待公布 ｜ 前值 2.6
- 周四 12-10 08:30　【高】Inflation Rate MoM　预测 -0.1 ｜ 实际 待公布 ｜ 前值 0.4
- 周四 12-10 08:30　【高】Inflation Rate YoY　预测 3.7 ｜ 实际 待公布 ｜ 前值 3.7

🔍 重点速览
🔴 **事件差分**: 12-11（2D）ATM IV 89.5% vs 12-18 72.1%（差 +17.3pp），覆盖 成屋销售、美联储利率决议、Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-11 40C ΔOI +1,139（距现价 +3.3%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-24 31P ΔOI +2,109 占该期限总 OI 40.4%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## MP---YAHOO

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
MP: 今开 37.26 → 收盘 38.73（+3.9%） ｜ 今日高 40.00 ｜ 低 36.88 ｜ 昨收 36.45 → 收盘 38.73（+6.3%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-16，窗口结束前不做对错判定）

Options: P/C成交量 0.69 | OI比 0.36 | ATM IV 89.5% | Skew 2.3pp | Term 0.75 | ExpMove ±8.3%（近端） | Rank 85%
量化视角： IV 历史高位（Rank 85%，期权偏贵）｜期限结构倒挂（Term 0.75，近月 IV 高于远月）｜保护溢价中性（Skew 2.3pp）｜存量 Call 偏重（OI比 0.36）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.69×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.36×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-11（2D）±8.3% ｜ 12-18（9D）±8.8% ｜ 12-24（15D）±11.9% ｜ 12-31（22D）±13.3%
   ⇒ IV–VIX Spread: +68.7pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 5,082,742 | GEX Change vs 上次快照 4,619,772 | Flip: Primary Flip: 36.74（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 286 / LOW 83 / INVALID 25
结构观察区: Primary Flip 36.74（全链重定价，覆盖 100%）
Put Wall 40（弱结构｜现价低于该位 3.2%）
最近结构参考: Put Wall 40（现价低于该位 3.2%）
量化视角： 正 Gamma（508万，无历史分位）｜正 Gamma 增强（+462万）｜现价位于 Flip 上方 5.43%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 38（MaxPain，仅结算参考）；上方 40（Put Wall，弱结构）。
• Gamma 区域：切换参考 37（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 33.0P — Vol 220 | 最新价 $0.62 | OI 0→3062 (ΔOI +3062张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增3062张（前日OI缺失），值得跟踪（方向未知）
12-24 31.0P — Vol 1 | 最新价 $0.46 | OI 1→2109 (ΔOI +2108张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2108张（+210800.0% vs前日OI），连续性待观察（方向未知）
12-11 43.0C — Vol 29 | 最新价 $0.03 | OI 73→1176 (ΔOI +1103张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1103张（+1511.0% vs前日OI），连续性待观察（方向未知）
12-11 40.0C — Vol 241 | 最新价 $0.13 | OI 100→1171 (ΔOI +1071张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1071张（+1071.0% vs前日OI），连续性待观察（方向未知）
12-18 42.0C — Vol 260 | 最新价 $0.26 | OI 0→969 (ΔOI +969张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增969张（前日OI缺失），值得跟踪（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 8,313 张（Put 5,170 / Call 3,143），跨 3 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-11  C +6.5k / P +2.5k ｜ Activity HIGH ｜ 2D（新行权价 C 1.7k / P 62）
12-18  C +0.4k / P +67 ｜ Activity LOW ｜ 9D
12-24  C +1.2k / P +2.7k ｜ Activity HIGH ｜ 15D（新行权价 C 48 / P 4）
12-31  C +1.4k / P +0.4k ｜ Activity HIGH ｜ 22D（新行权价 C 78 / P 4）
※ ΔOI 口径：跨源衔接（LOW，仅作参考，不进 Activity） —— 跨源衔接（CBOE → YFINANCE，隔 1 个交易日）：口径同源但含少量合约噪声，仅作参考

📆 12-11 Forward Structure
存量OI: C 10.7k / P 3.8k，今日变化ΔOI: C +6.5k / P +2.5k（新行权价 C 1.7k / P 62），平值价格ATM: C $1.23 / P $2.00 ｜ ATM IV 89.5%，净 delta 敞口 175k shares
Top ΔOI: C 40 +1,139 ｜ C 40 +654
仓位参考: Max Pain 38 ｜ Call Wall 40（+3.3%，弱）（OI 1.2k） ｜ Put Wall 35（-9.6%，弱）（OI 0.4k）
量化解读： 存量 Call 重｜ATM IV 89.5%｜历史 Rank 85%（近端代理）｜IV/RV 1.58×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 174,710 股

12-18（Activity LOW）仓位参考: Max Pain 40 ｜ Call Wall 40（+3.3%，弱）（OI 10.4k） ｜ Put Wall 35（-9.6%）（OI 6.9k）

📆 12-24 Forward Structure
存量OI: C 1.9k / P 3.4k，今日变化ΔOI: C +1.2k / P +2.7k（新行权价 C 48 / P 4），平值价格ATM: C $2.03 / P $2.60 ｜ ATM IV 71.5%，净 delta 敞口 -17k shares
Top ΔOI: P 31 +2,109 ｜ P 42 +312
仓位参考: Max Pain 41 ｜ Call Wall 41（+5.9%，弱）（OI 0.2k）
量化解读： 存量 Put 重｜ATM IV 71.5%｜历史 Rank 85%（近端代理）｜IV/RV 1.26×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 16,914 股

📆 12-31 Forward Structure
存量OI: C 1.9k / P 0.6k，今日变化ΔOI: C +1.4k / P +0.4k（新行权价 C 78 / P 4），平值价格ATM: C $2.42 / P $2.75 ｜ ATM IV 66.6%，净 delta 敞口 31k shares
Top ΔOI: C 40 +348
仓位参考: Max Pain 40 ｜ Call Wall 40（+3.3%）（OI 0.5k） ｜ Put Wall 35（-9.6%，弱）（OI 83）
量化解读： 存量 Call 重｜ATM IV 66.6%｜历史 Rank 85%（近端代理）｜IV/RV 1.17×（近似）｜净 delta 敞口 正 31,395 股

📅 事件差分（观察，非因果）: 12-11（2D）ATM IV 89.5% vs 12-18 72.1%（差 +17.3pp）——覆盖 成屋销售、美联储利率决议、Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-09/MP_evening.json