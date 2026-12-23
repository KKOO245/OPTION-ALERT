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
🔴 **Gamma Regime 切换**: NEGATIVE → POSITIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）
🟡 **事件差分**: 12-24 ATM IV 86.7% vs 12-31 75.9%（差 +10.8pp）
   ⇒ 覆盖事件的期限隐含波动相对相邻期限偏高（观察，非因果）
🟡 **近现价集中开仓**: 12-24 100P ΔOI -1,529（距现价 +4.9%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## NBIS---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
NBIS: 今开 91.80 → 收盘 95.31（+3.8%） ｜ 今日高 95.58 ｜ 低 90.71 ｜ 昨收 93.03 → 收盘 95.31（+2.5%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.42 | OI比 0.63 | ATM IV 86.7% | Skew 0.4pp | Term 1.01 | ExpMove ±3.4%（近端） | Rank 18%
量化视角： IV 历史低位（Rank 18%，期权偏便宜）｜期限结构正常（Term 1.01）｜保护溢价薄（Skew 0.4pp）｜存量 Call 偏重（OI比 0.63）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.42×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.63×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-24（1D）±3.4% ｜ 12-31（8D）±9.0% ｜ 01-08（16D）±14.1% ｜ 01-15（23D）±17.9%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 2,642,880 | GEX Change vs 上次快照 3,222,981 | Flip: Primary Flip: 94.26（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 97%（带内） ｜ IV 有效性: VALID 455 / LOW 143 / INVALID 198
结构观察区: Primary Flip 94.26（全链重定价，覆盖 97%）
最近结构参考: Flip 94（现价高于该位 1.1%）
量化视角： 正 Gamma（264万，无历史分位）｜由负转正（+322万）｜现价位于 Flip 上方 1.12%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 100（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 94（全链重定价，覆盖 97%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 80.0P — Vol 3,602 | 最新价 $0.92 | OI 942→5218 (ΔOI +4276张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4276张（+453.9% vs前日OI），连续性待观察（方向未知）
12-24 118.0C — Vol 56 | 最新价 $0.02 | OI 424→4351 (ΔOI +3927张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3927张（+926.2% vs前日OI），连续性待观察（方向未知）
12-24 112.0C — Vol 102 | 最新价 $0.05 | OI 224→2222 (ΔOI +1998张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1998张（+892.0% vs前日OI），连续性待观察（方向未知）
01-08 135.0C — Vol 52 | 最新价 $0.31 | OI 160→1624 (ΔOI +1464张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1464张（+915.0% vs前日OI），连续性待观察（方向未知）
12-31 100.0C — Vol 2,648 | 最新价 $2.50 | OI 2948→4402 (ΔOI +1454张) | ΔOI/Volume 54.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1454张（+49.3% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 13,119 张（Put 4,276 / Call 8,843），跨 3 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +4.1k / P +2.7k ｜ Activity HIGH ｜ 1D
12-31  C +8.1k / P +2.3k ｜ Activity HIGH ｜ 8D
01-08  C +0.6k / P +0.9k ｜ Activity HIGH ｜ 16D
01-15  C +2.5k / P -1.6k ｜ Activity MEDIUM △ ｜ 23D

📆 12-24 Forward Structure
存量OI: C 49.9k / P 31.4k，今日变化ΔOI: C +4.1k / P +2.7k，平值价格ATM: C $1.77 / P $1.43 ｜ ATM IV 86.7%，净 delta 敞口 260k shares
Top ΔOI: P 100 -1,529 ｜ C 100 +1,407 ｜ P 92 +983
仓位参考: Max Pain 100 ｜ Call Wall 100（+4.9%，弱）（OI 4.0k） ｜ Put Wall 100（+4.9%）（OI 5.8k）
量化解读： 存量 Call 重｜ATM IV 86.7%｜历史 Rank 18%（近端代理）｜IV/RV 0.73×（近似）｜净 delta 敞口 正 260,275 股

📆 12-31 Forward Structure
存量OI: C 37.6k / P 22.9k，今日变化ΔOI: C +8.1k / P +2.3k，平值价格ATM: C $4.51 / P $4.05 ｜ ATM IV 75.9%，净 delta 敞口 239k shares
Top ΔOI: C 105 +3,417 ｜ C 95 +1,389 ｜ C 100 +767
仓位参考: Max Pain 95 ｜ Call Wall 100（+4.9%，弱）（OI 5.2k） ｜ Put Wall 95（-0.3%，弱）（OI 2.2k）
量化解读： 存量 Call 重｜ATM IV 75.9%｜历史 Rank 18%（近端代理）｜IV/RV 0.64×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 239,394 股

📆 01-08 Forward Structure
存量OI: C 12.1k / P 5.9k，今日变化ΔOI: C +0.6k / P +0.9k，平值价格ATM: C $6.93 / P $6.47 ｜ ATM IV 79.2%，净 delta 敞口 4k shares
Top ΔOI: P 80 +582
仓位参考: Max Pain 96 ｜ Put Wall 90（-5.6%，弱）（OI 1.1k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 79.2%｜历史 Rank 18%（近端代理）｜IV/RV 0.67×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 4,427 股

01-15（MEDIUM △）Top ΔOI: 170P -1,197 ｜ 175P -950
01-15（MEDIUM △）仓位参考: Max Pain 100 ｜ Call Wall 100（+4.9%，弱）（OI 10.3k） ｜ Put Wall 100（+4.9%，弱）（OI 9.8k）

📅 事件差分（观察，非因果）: 12-24（1D）ATM IV 86.7% vs 12-31 75.9%（差 +10.8pp）——覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-23/NBIS_evening.json