# 期权晚报 2026-12-22（快照 21:01 ET）

📊 市场环境

SPY $728.70 ｜ QQQ $nan
VIX 17.35 ↑2.1%（5D -31.7%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 44.1（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-11-23 15:59） —— 已自动降级 ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-23 08:30　【高】Personal Spending MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】PCE 物价 Price Index MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】Personal Income MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.7
- 周三 12-23 08:30　【高】GDP 增速 Rate QoQ Final　预测 4.3 ｜ 实际 待公布 ｜ 前值 2.2
- 周三 12-23 08:30　【高】耐用品订单 Orders MoM　预测 -0.6 ｜ 实际 待公布 ｜ 前值 0.2

🔍 重点速览
🔴 **事件差分**: 12-24（2D）ATM IV 118.8% vs 12-31 84.4%（差 +34.4pp），覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🔵 **期限 OI 集中**: 12-24 9C ΔOI +338 占该期限总 OI 21.6%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## NNE---YAHOO

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
NNE: 今开 7.61 → 收盘 7.10（-6.7%） ｜ 今日高 7.75 ｜ 低 7.07 ｜ 昨收 7.79 → 收盘 7.10（-8.9%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.35 | OI比 0.28 | ATM IV 118.8% | Skew 51.3pp | Term 0.77 | ExpMove ±6.6%（近端） | Rank 69%
量化视角： IV 中性（Rank 69%）｜期限结构倒挂（Term 0.77，近月 IV 高于远月）｜保护溢价显著（Skew 51.3pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.28）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.35×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.28×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-24（2D）±6.6% ｜ 12-31（9D）±10.6% ｜ 01-08（17D）±14.1% ｜ 01-15（24D）±29.4%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 439,328 | GEX Change vs 上次快照 -116,855 | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 94%（带内） ｜ IV 有效性: VALID 124 / LOW 102 / INVALID 35
结构观察区: NO_CROSS
量化视角： 正 Gamma（44万，无历史分位）｜正 Gamma 减弱（12万）｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 8（MaxPain，仅结算参考）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-24 9.0C — Vol 304 | 最新价 $0.01 | OI 25→363 (ΔOI +338张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增338张（+1352.0% vs前日OI），值得跟踪（方向未知）
01-15 65.0P — Vol 39 | 最新价 $39.50 | OI 0→40 (ΔOI +40张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: LOW | 完整度: HIGH
   ⇒ 净增40张（量数据缺失），以日内换手为主
01-08 7.5C — Vol 10 | 最新价 $0.87 | OI 29→32 (ΔOI +3张) | ΔOI/Volume 30.0% | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增3张（+10.3% vs前日OI），值得跟踪（方向未知）
量化视角： 3 个事件合计 ΔOI ≈ 381 张（Put 40 / Call 341），跨 3 个期限｜有实质成本保护 1 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +0.3k / P +0 ｜ Activity HIGH ｜ 2D
12-31  C -2 / P +0 ｜ Activity LOW ｜ 9D
01-08  C +3 / P +0 ｜ Activity LOW ｜ 17D
01-15  C +0 / P +39 ｜ Activity LOW ｜ 24D

📆 12-24 Forward Structure
存量OI: C 1.2k / P 0.3k，今日变化ΔOI: C +0.3k / P +0，平值价格ATM: C $0.30 / P $0.17 ｜ ATM IV 118.8%，净 delta 敞口 637 shares
仓位参考: Max Pain 8 ｜ Call Wall 7.5（+5.6%，弱）（OI 0.2k） ｜ Put Wall 7（-1.4%，弱）（OI 35）
量化解读： 存量 Call 重｜ATM IV 118.8%｜历史 Rank 69%（近端代理）｜IV/RV 1.12×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 637 股

12-31（Activity LOW）仓位参考: Max Pain 8 ｜ Put Wall 6.5（-8.5%）（OI 77）

01-08（Activity LOW）仓位参考: Max Pain 6 ｜ Call Wall 6.5（-8.5%，弱）（OI 48） ｜ Put Wall 7（-1.4%，弱）（OI 7）

01-15（Activity LOW）仓位参考: Max Pain 13

📅 事件差分（观察，非因果）: 12-24（2D）ATM IV 118.8% vs 12-31 84.4%（差 +34.4pp）——覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-22/NNE_evening.json