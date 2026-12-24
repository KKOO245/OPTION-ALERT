# 期权晚报 2026-12-23（快照 21:00 ET）

📊 市场环境

SPY $734.44 ｜ QQQ $677.26
VIX 15.68 ↓9.6%（5D -34.0%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 48.7（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-24 01:04） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-23 08:30　【高】Personal Spending MoM　预测 0.3 ｜ 实际 0.4 ｜ 前值 0.2　✅ 今日已公布
- 周三 12-23 08:30　【高】PCE 物价 Price Index MoM　预测 0.2 ｜ 实际 0.2 ｜ 前值 0.3　✅ 今日已公布
- 周三 12-23 08:30　【高】Personal Income MoM　预测 0.3 ｜ 实际 0.3 ｜ 前值 0.8　✅ 今日已公布
- 周三 12-23 08:30　【高】GDP 增速 Rate QoQ Final　预测 4.3 ｜ 实际 4.3 ｜ 前值 2.2　✅ 今日已公布
- 周三 12-23 08:30　【高】耐用品订单 Orders MoM　预测 -0.6 ｜ 实际 -1.6 ｜ 前值 0.2　✅ 今日已公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-24 727P ΔOI +5,087（距现价 -1.0%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SPY---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SPY: 今开 728.51 → 收盘 734.44（+0.8%） ｜ 今日高 734.81 ｜ 低 726.95 ｜ 昨收 728.70 → 收盘 734.44（+0.8%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.63 | OI比 0.92 | ATM IV 10.5% | Skew 0.9pp | Term 1.19 | ExpMove ±0.4%（近端） | Rank 25%
量化视角： IV 历史低位（Rank 25%，期权偏便宜）｜期限结构正常偏陡（Term 1.19）｜保护溢价薄（Skew 0.9pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.63×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.92×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 81% ｜ P/C OI(近端) 1%
量化视角的组合解读： Gamma 异常偏正（GEX 分位 81%）｜近端持仓极端 Call 重（P/C OI 分位 1%，历史极低区）｜⚠️ 需重点观察：持仓极端 + Gamma 异常侧组合——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-24（1D）±0.4% ｜ 12-28（5D）±0.7% ｜ 12-29（6D）±0.9% ｜ 12-30（7D）±1.1%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 1,281,462,836 | GEX Change vs 上次快照 174,703,267 | Flip: Primary Flip: 725.93（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 96%（带内） ｜ IV 有效性: VALID 2669 / LOW 509 / INVALID 2668
结构观察区: Primary Flip 725.93（全链重定价，覆盖 96%）
Call Wall 750（现价低于该位 2.1%）
最近结构参考: Flip 726（现价高于该位 1.2%）
量化视角： 正 Gamma（12.81亿，历史分位偏正区，比 81% 的交易日更正）｜正 Gamma 增强（+1.75亿）｜现价位于 Flip 上方 1.17%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 722（MaxPain，仅结算参考）；上方 750（Call Wall）。
• Gamma 区域：切换参考 726（全链重定价，覆盖 96%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 693.0P — Vol 31,313 | 最新价 $1.54 | OI 1130→18280 (ΔOI +17150张) | ΔOI/Volume 54.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增17150张（+1517.7% vs前日OI），连续性待观察（方向未知）
01-08 735.0C — Vol 5,406 | 最新价 $7.82 | OI 2482→16905 (ΔOI +14423张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增14423张（+581.1% vs前日OI），连续性待观察（方向未知）
01-15 605.0P — Vol 125 | 最新价 $0.30 | OI 71421→81563 (ΔOI +10142张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增10142张（+14.2% vs前日OI），值得跟踪（方向未知）
01-15 535.0P — Vol 137 | 最新价 $0.16 | OI 71615→81609 (ΔOI +9994张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增9994张（+14.0% vs前日OI），值得跟踪（方向未知）
01-08 736.0C — Vol 1,151 | 最新价 $7.20 | OI 3128→10885 (ΔOI +7757张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7757张（+248.0% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 59,466 张（Put 37,286 / Call 22,180），跨 2 个期限｜有实质成本保护 1 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +57.5k / P +44.8k ｜ Activity HIGH ｜ 1D
12-28  C +13.6k / P +20.9k ｜ Activity HIGH ｜ 5D
12-29  C +10.7k / P +15.6k ｜ Activity HIGH ｜ 6D
12-30  C +11.2k / P +6.4k ｜ Activity HIGH ｜ 7D

📆 12-24 Forward Structure
存量OI: C 381.8k / P 352.1k，今日变化ΔOI: C +57.5k / P +44.8k，平值价格ATM: C $2.09 / P $1.05 ｜ ATM IV 10.5%，净 delta 敞口 2.0M shares
Top ΔOI: P 727 +5,087 ｜ C 728 +4,861 ｜ C 737 +4,343
仓位参考: Max Pain 722 ｜ Call Wall 750（+2.1%，弱）（OI 19.3k） ｜ Put Wall 715（-2.6%，弱）（OI 12.6k）
量化解读： 存量两侧均衡｜ATM IV 10.5%｜历史 Rank 25%（近端代理）｜IV/RV 0.47×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 2,023,441 股

📆 12-28 Forward Structure
存量OI: C 90.1k / P 76.2k，今日变化ΔOI: C +13.6k / P +20.9k，平值价格ATM: C $3.13 / P $1.95 ｜ ATM IV 7.3%，净 delta 敞口 305k shares
Top ΔOI: P 722 +4,515 ｜ P 717 +4,511 ｜ C 780 +1,721
仓位参考: Max Pain 724 ｜ Call Wall 725（-1.3%，弱）（OI 6.0k） ｜ Put Wall 722（-1.7%，弱）（OI 5.4k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 7.3%｜历史 Rank 25%（近端代理）｜IV/RV 0.32×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 304,729 股

📆 12-29 Forward Structure
存量OI: C 51.5k / P 38.7k，今日变化ΔOI: C +10.7k / P +15.6k，平值价格ATM: C $3.91 / P $2.63 ｜ ATM IV 8.5%，净 delta 敞口 290k shares
Top ΔOI: P 708 +3,776 ｜ C 731 +1,435 ｜ C 790 +1,221
仓位参考: Max Pain 720 ｜ Call Wall 725（-1.3%，弱）（OI 3.6k） ｜ Put Wall 727（-1.0%，弱）（OI 1.2k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 8.5%｜历史 Rank 25%（近端代理）｜IV/RV 0.38×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 289,560 股

📆 12-30 Forward Structure
存量OI: C 55.9k / P 29.7k，今日变化ΔOI: C +11.2k / P +6.4k，平值价格ATM: C $4.60 / P $3.25 ｜ ATM IV 9.4%，净 delta 敞口 200k shares
Top ΔOI: C 727 +1,199 ｜ C 774 +967 ｜ C 775 +937
仓位参考: Max Pain 717 ｜ Call Wall 725（-1.3%，弱）（OI 3.9k）
量化解读： 存量 Call 重｜ATM IV 9.4%｜历史 Rank 25%（近端代理）｜IV/RV 0.42×（近似）｜净 delta 敞口 正 200,141 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-23/SPY_evening.json