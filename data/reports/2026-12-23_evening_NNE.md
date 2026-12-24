# 期权晚报 2026-12-23（快照 21:00 ET）

📊 市场环境

SPY $734.44 ｜ QQQ $677.26
VIX 15.68 ↓9.6%（5D -34.0%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 48.7（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-11-23 15:59） —— 已自动降级 ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-23 08:30　【高】Personal Spending MoM　预测 0.3 ｜ 实际 0.4 ｜ 前值 0.2　✅ 今日已公布
- 周三 12-23 08:30　【高】PCE 物价 Price Index MoM　预测 0.2 ｜ 实际 0.2 ｜ 前值 0.3　✅ 今日已公布
- 周三 12-23 08:30　【高】Personal Income MoM　预测 0.3 ｜ 实际 0.3 ｜ 前值 0.8　✅ 今日已公布
- 周三 12-23 08:30　【高】GDP 增速 Rate QoQ Final　预测 4.3 ｜ 实际 4.3 ｜ 前值 2.2　✅ 今日已公布
- 周三 12-23 08:30　【高】耐用品订单 Orders MoM　预测 -0.6 ｜ 实际 -1.6 ｜ 前值 0.2　✅ 今日已公布

🔍 重点速览
🔴 **事件差分**: 12-24（1D）ATM IV 121.5% vs 12-31 89.6%（差 +31.8pp），覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）


## NNE---YAHOO

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
NNE: 今开 7.03 → 收盘 7.72（+9.8%） ｜ 今日高 7.84 ｜ 低 7.01 ｜ 昨收 7.10 → 收盘 7.72（+8.7%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.32 | OI比 0.41 | ATM IV 121.5% | Skew 8.0pp | Term 0.70 | ExpMove ±4.3%（近端） | Rank 72%
量化视角： IV 中性（Rank 72%）｜期限结构倒挂（Term 0.70，近月 IV 高于远月）｜保护溢价显著（Skew 8.0pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.41）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.32×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.41×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-24（1D）±4.3% ｜ 12-31（8D）±8.7% ｜ 01-08（16D）±13.3% ｜ 01-15（23D）±18.3%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 578,792 | GEX Change vs 上次快照 138,776 | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 91%（带内） ｜ IV 有效性: VALID 118 / LOW 109 / INVALID 34
结构观察区: NO_CROSS
量化视角： 正 Gamma（58万，无历史分位）｜正 Gamma 增强（+14万）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 8（MaxPain，仅结算参考）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-24 8.0P — Vol 57 | 最新价 $0.32 | OI 30→186 (ΔOI +156张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增156张（+520.0% vs前日OI），值得跟踪（方向未知）
12-31 5.0P — Vol 10 | 最新价 $0.04 | OI 0→10 (ΔOI +10张) | ΔOI/Volume 100.0% | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增10张（前日OI缺失），值得跟踪（方向未知）
01-22 7.0C — Vol 8 | 最新价 $0.87 | OI 2→11 (ΔOI +9张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增9张（+450.0% vs前日OI），值得跟踪（方向未知）
01-08 8.5P — Vol 3 | 最新价 $1.47 | OI 1→6 (ΔOI +5张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增5张（+500.0% vs前日OI），值得跟踪（方向未知）
12-24 16.0P — Vol 12 | 最新价 $7.93 | OI 0→2 (ΔOI +2张) | ΔOI/Volume 16.7% | Magnitude: LOW | 完整度: HIGH
   ⇒ 净增仓仅占量16.7%，以日内换手为主
量化视角： 5 个事件合计 ΔOI ≈ 182 张（Put 173 / Call 9），跨 4 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $0M，买/卖方向不可观测）｜远端彩票/名义（3 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +0 / P +0.2k ｜ Activity HIGH ｜ 1D
12-31  C +0 / P +10 ｜ Activity LOW ｜ 8D
01-08  C +0 / P +7 ｜ Activity MEDIUM △ ｜ 16D
01-15  C +0 / P -40 ｜ Activity LOW ｜ 23D

📆 12-24 Forward Structure
存量OI: C 1.2k / P 0.5k，今日变化ΔOI: C +0 / P +0.2k，平值价格ATM: C $0.28 / P $0.05 ｜ ATM IV 121.5%，净 delta 敞口 -10k shares
Top ΔOI: P 8 +156
仓位参考: Max Pain 8 ｜ Call Wall 8（+3.6%，弱）（OI 0.2k） ｜ Put Wall 8（+3.6%）（OI 0.2k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 121.5%｜历史 Rank 72%（近端代理）｜IV/RV 1.15×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 9,683 股

12-31（Activity LOW）仓位参考: Max Pain 8 ｜ Put Wall 8（+3.6%，弱）（OI 20）

01-08（MEDIUM △）仓位参考: Max Pain 6 ｜ Put Wall 7（-9.3%，弱）（OI 7）

01-15（Activity LOW）仓位参考: Max Pain 13

📅 事件差分（观察，非因果）: 12-24（1D）ATM IV 121.5% vs 12-31 89.6%（差 +31.8pp）——覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-23/NNE_evening.json