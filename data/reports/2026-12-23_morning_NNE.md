# 期权晨报 2026-12-23（快照 10:21 ET）

📊 市场环境

SPY $734.46 ｜ QQQ $677.26
VIX 16.75 ↓1.5%（5D -34.1%） ｜ Vol Regime: NORMAL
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

🔍 重点速览: 今日无重点项（机械检查 highlight_v1）


## NNE---YAHOO

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
NNE  昨收 7.10 → 今开 7.03（-1.0%） | 较昨收变动（含盘初走势） ｜ 今日高 7.54 ｜ 低 7.01

Options: P/C成交量 0.29 | OI比 0.41 | ATM IV 82.8% | Skew -71.2pp | Term 1.33 | ExpMove ±7.5%（近端） | Rank 15%
量化视角： IV 历史低位（Rank 15%，期权偏便宜）｜期限结构正常偏陡（Term 1.33）｜Put 保护异常便宜（Skew -71.2pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.41）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.29×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.41×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-24（1D）±7.5% ｜ 12-31（8D）±12.2% ｜ 01-08（16D）±12.9% ｜ 01-15（23D）±28.4%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 440,016 | GEX Change vs 上次快照 688 | Flip: Primary Flip: 6.40（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 92%（带内） ｜ IV 有效性: VALID 126 / LOW 101 / INVALID 34
结构观察区: Primary Flip 6.40（全链重定价，覆盖 92%）
最近结构参考: Flip 6（现价高于该位 15.2%）
量化视角： 正 Gamma（44万，无历史分位）｜正 Gamma 增强（+0万）｜现价位于 Flip 上方 15.24%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 8（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 6（全链重定价，覆盖 92%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-24 8.0P — Vol 65 | 最新价 $0.78 | OI 30→186 (ΔOI +156张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增156张（+520.0% vs前日OI），值得跟踪（方向未知）
01-15 65.0P — Vol 39 | 最新价 $39.50 | OI 0→40 (ΔOI +40张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: LOW | 完整度: HIGH
   ⇒ 净增40张（量数据缺失），以日内换手为主
12-31 5.0P — Vol 10 | 最新价 $0.04 | OI 0→10 (ΔOI +10张) | ΔOI/Volume 100.0% | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增10张（前日OI缺失），值得跟踪（方向未知）
01-22 7.0C — Vol 8 | 最新价 $0.87 | OI 2→11 (ΔOI +9张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增9张（+450.0% vs前日OI），值得跟踪（方向未知）
01-08 8.5P — Vol 3 | 最新价 $1.47 | OI 1→6 (ΔOI +5张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增5张（+500.0% vs前日OI），值得跟踪（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 220 张（Put 211 / Call 9），跨 5 个期限｜有实质成本保护 2 档（权利金 >$1，买/卖方向不可观测）｜远端彩票/名义（3 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +0 / P +0.2k ｜ Activity HIGH ｜ 1D
12-31  C +0 / P +10 ｜ Activity MEDIUM △ ｜ 8D
01-08  C +0 / P +7 ｜ Activity MEDIUM △ ｜ 16D
01-15  C +0 / P +0 ｜ Activity LOW ｜ 23D

📆 12-24 Forward Structure
存量OI: C 1.2k / P 0.5k，今日变化ΔOI: C +0 / P +0.2k，平值价格ATM: C $0.17 / P $0.38 ｜ ATM IV 82.8%，净 delta 敞口 -16k shares
Top ΔOI: P 8 +156
仓位参考: Max Pain 8 ｜ Call Wall 8（+8.5%，弱）（OI 0.2k） ｜ Put Wall 8（+8.5%）（OI 0.2k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 82.8%｜历史 Rank 15%（近端代理）｜IV/RV 0.78×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 15,783 股

12-31（MEDIUM △）仓位参考: Max Pain 8 ｜ Put Wall 8（+8.5%，弱）（OI 20）

01-08（MEDIUM △）仓位参考: Max Pain 6 ｜ Put Wall 7（-5.0%，弱）（OI 7）

01-15（Activity LOW）仓位参考: Max Pain 13

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-23/NNE_morning.json