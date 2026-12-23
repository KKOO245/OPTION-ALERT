# 期权晚报 2026-12-23（快照 16:40 ET）

📊 市场环境

SPY $734.44 ｜ QQQ $677.26
VIX 15.68 ↓7.8%（5D -38.3%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 48.7（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-23 21:40） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-23 08:30　【高】Personal Spending MoM　预测 0.3 ｜ 实际 0.4 ｜ 前值 0.2　✅ 今日已公布
- 周三 12-23 08:30　【高】PCE 物价 Price Index MoM　预测 0.2 ｜ 实际 0.2 ｜ 前值 0.3　✅ 今日已公布
- 周三 12-23 08:30　【高】Personal Income MoM　预测 0.3 ｜ 实际 0.3 ｜ 前值 0.8　✅ 今日已公布
- 周三 12-23 08:30　【高】GDP 增速 Rate QoQ Final　预测 4.3 ｜ 实际 4.3 ｜ 前值 2.2　✅ 今日已公布
- 周三 12-23 08:30　【高】耐用品订单 Orders MoM　预测 -0.6 ｜ 实际 -1.6 ｜ 前值 0.2　✅ 今日已公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-31 61C ΔOI +10,114（距现价 -0.7%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## MSTR---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
MSTR: 今开 60.99 → 收盘 61.41（+0.7%） ｜ 今日高 61.71 ｜ 低 58.44 ｜ 昨收 61.51 → 收盘 61.41（-0.2%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.52 | OI比 0.63 | ATM IV 86.6% | Skew -1.7pp | Term 0.99 | ExpMove ±3.5%（近端） | Rank 56%
量化视角： IV 中性（Rank 56%）｜期限结构正常（Term 0.99）｜Put 保护异常便宜（Skew -1.7pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.63）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.52×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.63×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-24（1D）±3.5% ｜ 12-31（8D）±10.1% ｜ 01-08（16D）±14.3% ｜ 01-15（23D）±18.6%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 82,342,244 | GEX Change vs 上次快照 18,108,953 | Flip: Primary Flip: 56.73（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 521 / LOW 228 / INVALID 243
结构观察区: Primary Flip 56.73（全链重定价，覆盖 100%）
Call Wall 60（弱结构｜现价高于该位 2.3%）
最近结构参考: Call Wall 60（现价高于该位 2.3%）
量化视角： 正 Gamma（8234万，无历史分位）｜正 Gamma 增强（+1811万）｜现价位于 Flip 上方 8.25%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 57（MaxPain，仅结算参考） / 60（Call Wall，弱结构）。
• Gamma 区域：切换参考 57（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 53.0P — Vol 222 | 最新价 $0.90 | OI 183→11344 (ΔOI +11161张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增11161张（+6098.9% vs前日OI），连续性待观察（方向未知）
12-31 58.0P — Vol 434 | 最新价 $1.99 | OI 652→9398 (ΔOI +8746张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8746张（+1341.4% vs前日OI），连续性待观察（方向未知）
12-31 65.0C — Vol 7,775 | 最新价 $2.22 | OI 4510→10408 (ΔOI +5898张) | ΔOI/Volume 75.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5898张（+130.8% vs前日OI），连续性待观察（方向未知）
12-31 215.0C — Vol 4,000（Yahoo补） | 最新价 $0.01 | OI 178→4160 (ΔOI +3982张) | ΔOI/Volume 99.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3982张（+2237.1% vs前日OI），连续性待观察（方向未知）
01-15 35.0P — Vol 818 | 最新价 $0.37 | OI 5749→8177 (ΔOI +2428张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2428张（+42.2% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 32,215 张（Put 22,335 / Call 9,880），跨 2 个期限｜有实质成本保护 1 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C -5.1k / P -2.8k ｜ Activity MEDIUM △ ｜ 1D
12-31  C +28.7k / P +19.9k ｜ Activity HIGH ｜ 8D
01-08  C +2.8k / P +10.8k ｜ Activity HIGH ｜ 16D
01-15  C +10.5k / P +9.1k ｜ Activity HIGH ｜ 23D

📆 12-24 Forward Structure
存量OI: C 218.9k / P 138.1k，今日变化ΔOI: C -5.1k / P -2.8k，平值价格ATM: C $1.04 / P $1.11 ｜ ATM IV 86.6%，净 delta 敞口 -963k shares
Top ΔOI: C 54 -8,107
仓位参考: Max Pain 57 ｜ Call Wall 60（-2.3%，弱）（OI 32.5k） ｜ Put Wall 57（-7.2%，弱）（OI 7.9k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 86.6%｜历史 Rank 56%（近端代理）｜IV/RV 0.92×（近似）｜净 delta 敞口 负 963,115 股

📆 12-31 Forward Structure
存量OI: C 77.1k / P 138.6k，今日变化ΔOI: C +28.7k / P +19.9k，平值价格ATM: C $3.00 / P $3.20 ｜ ATM IV 79.8%，净 delta 敞口 955k shares
Top ΔOI: C 61 +10,114 ｜ P 54 +6,145 ｜ C 64 +4,938
仓位参考: Max Pain 61 ｜ Call Wall 65（+5.8%，弱）（OI 14.9k） ｜ Put Wall 58（-5.6%，弱）（OI 9.4k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 79.8%｜历史 Rank 56%（近端代理）｜IV/RV 0.85×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 954,945 股

📆 01-08 Forward Structure
存量OI: C 22.3k / P 50.1k，今日变化ΔOI: C +2.8k / P +10.8k，平值价格ATM: C $4.39 / P $4.39 ｜ ATM IV 85.3%，净 delta 敞口 -70k shares
Top ΔOI: P 54 +2,305 ｜ P 56 +1,500 ｜ P 55 +1,260
仓位参考: Max Pain 65 ｜ Call Wall 65（+5.8%）（OI 6.2k） ｜ Put Wall 60（-2.3%，弱）（OI 2.1k）
量化解读： 存量 Put 重｜ATM IV 85.3%｜历史 Rank 56%（近端代理）｜IV/RV 0.91×（近似）｜净 delta 敞口 负 70,326 股

📆 01-15 Forward Structure
存量OI: C 462.3k / P 249.2k，今日变化ΔOI: C +10.5k / P +9.1k，平值价格ATM: C $5.50 / P $5.95 ｜ ATM IV 87.9%，净 delta 敞口 211k shares
Top ΔOI: C 70 +5,682 ｜ P 45 +4,807 ｜ P 57 +1,817
仓位参考: Max Pain 75 ｜ Call Wall 60（-2.3%，弱）（OI 8.8k） ｜ Put Wall 60（-2.3%，弱）（OI 10.9k）
量化解读： 存量 Call 重｜ATM IV 87.9%｜历史 Rank 56%（近端代理）｜IV/RV 0.94×（近似）｜净 delta 敞口 正 211,425 股

📅 事件差分（观察，非因果）: 12-24（1D）ATM IV 86.6% vs 12-31 79.8%（差 +6.8pp）——覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-23/MSTR_evening.json