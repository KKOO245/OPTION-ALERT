# 期权晚报 2026-12-16（快照 16:40 ET）

📊 市场环境

SPY $696.15 ｜ QQQ $638.94
VIX 23.77 ↓6.4%（5D +14.7%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 22.6（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-16 21:40） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-16 08:30　【高】零售销售 MoM　预测 0 ｜ 实际 0 ｜ 前值 0.3　✅ 今日已公布
- 周四 12-17 08:30　【高】新屋开工　预测 1.254 ｜ 实际 待公布 ｜ 前值 1.309
- 周四 12-17 08:30　【高】建筑许可 Prel　预测 1.31 ｜ 实际 待公布 ｜ 前值 1.295

🔍 重点速览
🔴 **事件差分**: 12-18（2D）ATM IV 115.0% vs 12-24 92.6%（差 +22.4pp），覆盖 零售销售 MoM、新屋开工、建筑许可 Prel
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🔴 **Gamma Regime 切换**: NEGATIVE → POSITIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）
🟡 **近现价集中开仓**: 12-18 200C ΔOI +1,681（距现价 +4.2%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## BE---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
BE: 今开 178.19 → 收盘 192.02（+7.8%） ｜ 今日高 193.84 ｜ 低 182.30 ｜ 昨收 178.16 → 收盘 192.02（+7.8%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 1.08 | OI比 0.88 | ATM IV 115.0% | Skew 7.9pp | Term 0.76 | ExpMove ±6.9%（近端） | Rank 71%
量化视角： IV 中性（Rank 71%）｜期限结构倒挂（Term 0.76，近月 IV 高于远月）｜保护溢价显著（Skew 7.9pp，Put 明显贵于 Call）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 1.08×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.88×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-18（2D）±6.9% ｜ 12-24（8D）±10.6% ｜ 12-31（15D）±13.7% ｜ 01-08（23D）±17.5%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 1,700,368 | GEX Change vs 上次快照 2,178,268 | Flip: Primary Flip: 189.39（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 557 / LOW 163 / INVALID 196
结构观察区: Primary Flip 189.39（全链重定价，覆盖 100%）
Call Wall 200（弱结构｜现价低于该位 4.0%）
最近结构参考: Flip 189（现价高于该位 1.4%）
量化视角： 正 Gamma（170万，无历史分位）｜由负转正（+218万）｜现价位于 Flip 上方 1.39%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 190（MaxPain，仅结算参考）；上方 200（Call Wall，弱结构）。
• Gamma 区域：切换参考 189（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 220.0C — Vol 735 | 最新价 $0.13 | OI 4506→5564 (ΔOI +1058张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1058张（+23.5% vs前日OI），连续性待观察（方向未知）
12-18 205.0C — Vol 1,141 | 最新价 $0.62 | OI 806→1768 (ΔOI +962张) | ΔOI/Volume 84.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增962张（+119.3% vs前日OI），连续性待观察（方向未知）
12-18 237.5C — Vol 4 | 最新价 $0.07 | OI 105→907 (ΔOI +802张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增802张（+763.8% vs前日OI），连续性待观察（方向未知）
12-18 170.0P — Vol 1,781 | 最新价 $3.83 | OI 4084→4766 (ΔOI +682张) | ΔOI/Volume 38.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增682张（+16.7% vs前日OI），连续性待观察（方向未知）
12-18 150.0P — Vol 577 | 最新价 $0.54 | OI 4950→5490 (ΔOI +540张) | ΔOI/Volume 93.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增540张（+10.9% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 4,044 张（Put 1,222 / Call 2,822），跨 1 个期限｜有实质成本保护 1 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-18  C +3.8k / P -2.4k ｜ Activity MEDIUM △ ｜ 2D
12-24  C +0.9k / P +0.5k ｜ Activity HIGH ｜ 8D
12-31  C +0.6k / P -1.1k ｜ Activity HIGH ｜ 15D
01-08  C +0.1k / P +0.3k ｜ Activity HIGH ｜ 23D

📆 12-18 Forward Structure
存量OI: C 100.5k / P 88.3k，今日变化ΔOI: C +3.8k / P -2.4k，平值价格ATM: C $6.35 / P $6.85 ｜ ATM IV 115.0%，净 delta 敞口 365k shares
Top ΔOI: C 200 +1,681 ｜ P 240 -1,134 ｜ C 195 +771
仓位参考: Max Pain 190 ｜ Call Wall 200（+4.2%，弱）（OI 8.4k） ｜ Put Wall 200（+4.2%，弱）（OI 6.8k）
量化解读： 存量两侧均衡｜ATM IV 115.0%｜历史 Rank 71%（近端代理）｜IV/RV 1.08×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 364,608 股

📆 12-24 Forward Structure
存量OI: C 12.4k / P 12.4k，今日变化ΔOI: C +0.9k / P +0.5k，平值价格ATM: C $10.00 / P $10.44 ｜ ATM IV 92.6%，净 delta 敞口 14k shares
Top ΔOI: P 180 +291 ｜ C 180 +109
仓位参考: Max Pain 180 ｜ Call Wall 200（+4.2%，弱）（OI 0.7k） ｜ Put Wall 180（-6.3%，弱）（OI 1.2k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 92.6%｜历史 Rank 71%（近端代理）｜IV/RV 0.87×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 13,950 股

📆 12-31 Forward Structure
存量OI: C 12.3k / P 8.1k，今日变化ΔOI: C +0.6k / P -1.1k，平值价格ATM: C $12.65 / P $13.64 ｜ ATM IV 86.6%，净 delta 敞口 40k shares
Top ΔOI: P 155 -1,268 ｜ C 210 +138 ｜ C 200 +127
仓位参考: Max Pain 190 ｜ Call Wall 200（+4.2%，弱）（OI 1.0k） ｜ Put Wall 175（-8.9%，弱）（OI 0.8k）
量化解读： 存量 Call 重｜ATM IV 86.6%｜历史 Rank 71%（近端代理）｜IV/RV 0.82×（近似）｜净 delta 敞口 正 40,319 股

📆 01-08 Forward Structure
存量OI: C 3.6k / P 3.0k，今日变化ΔOI: C +0.1k / P +0.3k，平值价格ATM: C $18.18 / P $15.45 ｜ ATM IV 88.3%，净 delta 敞口 -744 shares
Top ΔOI: P 165 +111 ｜ P 180 +57
仓位参考: Max Pain 195 ｜ Call Wall 210（+9.4%，弱）（OI 0.5k） ｜ Put Wall 190（-1.1%）（OI 0.4k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 88.3%｜历史 Rank 71%（近端代理）｜IV/RV 0.83×（近似）｜净 delta 敞口 负 744 股

📅 事件差分（观察，非因果）: 12-18（2D）ATM IV 115.0% vs 12-24 92.6%（差 +22.4pp）——覆盖 零售销售 MoM、新屋开工、建筑许可 Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-16/BE_evening.json