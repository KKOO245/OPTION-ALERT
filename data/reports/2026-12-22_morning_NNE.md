# 期权晨报 2026-12-22（快照 10:20 ET）

📊 市场环境

SPY $728.78 ｜ QQQ $669.19
VIX 17.99 ↑5.8%（5D -29.2%） ｜ Vol Regime: NORMAL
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
🔵 **期限 OI 集中**: 12-24 9C ΔOI +338 占该期限总 OI 21.6%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## NNE---YAHOO

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
NNE  昨收 7.79 → 今开 7.61（-2.3%） | 较昨收变动（含盘初走势） ｜ 今日高 7.75 ｜ 低 7.40

Options: P/C成交量 0.27 | OI比 0.28 | ATM IV 81.3% | Skew -0.8pp | Term 0.93 | ExpMove ±7.1%（近端） | Rank 13%
量化视角： IV 历史低位（Rank 13%，期权偏便宜）｜期限结构正常（Term 0.93）｜Put 保护异常便宜（Skew -0.8pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.28）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.27×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.28×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-24（2D）±7.1% ｜ 12-31（9D）±11.4% ｜ 01-08（17D）±17.1% ｜ 01-15（24D）±24.7%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 556,183 | GEX Change vs 上次快照 61,319 | Flip: Primary Flip: 6.60（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 92%（带内） ｜ IV 有效性: VALID 130 / LOW 95 / INVALID 36
结构观察区: Primary Flip 6.60（全链重定价，覆盖 92%）
最近结构参考: Flip 7（现价高于该位 12.9%）
量化视角： 正 Gamma（56万，无历史分位）｜正 Gamma 增强（+6万）｜现价位于 Flip 上方 12.89%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 8（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 7（全链重定价，覆盖 92%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-24 9.0C — Vol 304 | 最新价 $0.01 | OI 25→363 (ΔOI +338张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增338张（+1352.0% vs前日OI），值得跟踪（方向未知）
01-15 65.0P — Vol 39 | 最新价 $39.50 | OI 0→40 (ΔOI +40张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: LOW | 完整度: HIGH
   ⇒ 净增40张（量数据缺失），以日内换手为主
01-08 7.5C — Vol 3 | 最新价 $0.68 | OI 29→32 (ΔOI +3张) | ΔOI/Volume 100.0% | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增3张（+10.3% vs前日OI），值得跟踪（方向未知）
量化视角： 3 个事件合计 ΔOI ≈ 381 张（Put 40 / Call 341），跨 3 个期限｜有实质成本保护 1 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +0.3k / P +0 ｜ Activity HIGH ｜ 2D
12-31  C -2 / P +0 ｜ Activity LOW ｜ 9D
01-08  C +3 / P +0 ｜ Activity LOW ｜ 17D
01-15  C +0 / P -1 ｜ Activity LOW ｜ 24D

📆 12-24 Forward Structure
存量OI: C 1.2k / P 0.3k，今日变化ΔOI: C +0.3k / P +0，平值价格ATM: C $0.28 / P $0.25 ｜ ATM IV 81.2%，净 delta 敞口 2k shares
仓位参考: Max Pain 8 ｜ Call Wall 8（+7.4%，弱）（OI 0.2k） ｜ Put Wall 7（-6.0%，弱）（OI 35）
量化解读： 存量 Call 重｜ATM IV 81.2%｜历史 Rank 13%（近端代理）｜IV/RV 0.77×（近似）｜净 delta 敞口 正 2,310 股

12-31（Activity LOW）仓位参考: Max Pain 8 ｜ Put Wall 8（+7.4%，弱）（OI 20）

01-08（Activity LOW）仓位参考: Max Pain 6 ｜ Put Wall 7（-6.0%，弱）（OI 7）

01-15（Activity LOW）仓位参考: Max Pain 13

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-22/NNE_morning.json