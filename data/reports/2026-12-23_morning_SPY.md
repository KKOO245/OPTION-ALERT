# 期权晨报 2026-12-23（快照 10:21 ET）

📊 市场环境

SPY $734.46 ｜ QQQ $677.26
VIX 16.75 ↓1.5%（5D -34.1%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 48.7（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-23 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-23 08:30　【高】Personal Spending MoM　预测 0.3 ｜ 实际 0.4 ｜ 前值 0.2　✅ 今日已公布
- 周三 12-23 08:30　【高】PCE 物价 Price Index MoM　预测 0.2 ｜ 实际 0.2 ｜ 前值 0.3　✅ 今日已公布
- 周三 12-23 08:30　【高】Personal Income MoM　预测 0.3 ｜ 实际 0.3 ｜ 前值 0.8　✅ 今日已公布
- 周三 12-23 08:30　【高】GDP 增速 Rate QoQ Final　预测 4.3 ｜ 实际 4.3 ｜ 前值 2.2　✅ 今日已公布
- 周三 12-23 08:30　【高】耐用品订单 Orders MoM　预测 -0.6 ｜ 实际 -1.6 ｜ 前值 0.2　✅ 今日已公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-24 727P ΔOI +5,087（距现价 -0.5%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SPY---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SPY  昨收 728.70 → 今开 728.51（-0.0%） | 较昨收变动（含盘初走势） ｜ 今日高 731.57 ｜ 低 726.95

Options: P/C成交量 0.58 | OI比 0.91 | ATM IV 17.2% | Skew 1.8pp | Term 0.78 | ExpMove ±0.6%（近端） | Rank 71%
量化视角： IV 中性（Rank 71%）｜期限结构倒挂（Term 0.78，近月 IV 高于远月）｜保护溢价薄（Skew 1.8pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.58×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.91×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 78% ｜ P/C OI(近端) 1%
量化视角的组合解读： Gamma 异常偏正（GEX 分位 78%）｜近端持仓极端 Call 重（P/C OI 分位 1%，历史极低区）｜⚠️ 需重点观察：持仓极端 + Gamma 异常侧组合——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-24（1D）±0.6% ｜ 12-28（5D）±0.8% ｜ 12-29（6D）±1.0% ｜ 12-30（7D）±1.2%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 1,106,759,569 | GEX Change vs 上次快照 571,861,383 | Flip: Primary Flip: 724.62（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 95%（带内） ｜ IV 有效性: VALID 2775 / LOW 608 / INVALID 2809
结构观察区: Primary Flip 724.62（全链重定价，覆盖 95%）
Call Wall 750（现价低于该位 2.6%）
最近结构参考: Flip 725（现价高于该位 0.8%）
量化视角： 正 Gamma（11.07亿，历史分位偏正区，比 78% 的交易日更正）｜正 Gamma 增强（+5.72亿）｜现价位于 Flip 上方 0.84%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 727（MaxPain，仅结算参考）；上方 750（Call Wall）。
• Gamma 区域：切换参考 725（全链重定价，覆盖 95%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 693.0P — Vol 17,677 | 最新价 $2.60 | OI 1130→18280 (ΔOI +17150张) | ΔOI/Volume 97.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增17150张（+1517.7% vs前日OI），连续性待观察（方向未知）
01-08 735.0C — Vol 15,444 | 最新价 $5.82 | OI 2482→16905 (ΔOI +14423张) | ΔOI/Volume 93.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增14423张（+581.1% vs前日OI），连续性待观察（方向未知）
12-23 695.0P — Vol 15,717 | 最新价 $0.02 | OI 2818→15410 (ΔOI +12592张) | ΔOI/Volume 80.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增12592张（+446.8% vs前日OI），连续性待观察（方向未知）
12-23 735.0C — Vol 37,836 | 最新价 $0.28 | OI 4749→16537 (ΔOI +11788张) | ΔOI/Volume 31.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增11788张（+248.2% vs前日OI），连续性待观察（方向未知）
01-15 605.0P — Vol 218 | 最新价 $0.43 | OI 71421→81563 (ΔOI +10142张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增10142张（+14.2% vs前日OI），值得跟踪（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 66,095 张（Put 39,884 / Call 26,211），跨 3 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $4M，买/卖方向不可观测）｜远端彩票/名义（1 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 260.8k / P 237.4k，今日成交量: C 810.9k / P 474.6k，平值价格ATM: C $1.12 / P $1.58 ｜ ATM IV 17.2%，预期波动 ±0.4%，Max Pain 727
Top ΔOI: P 695 +12,592 ｜ C 735 +11,788 ｜ C 728 +9,829

📆 Forward Expiration Structure

12-24  C +57.5k / P +44.8k ｜ Activity HIGH ｜ 1D
12-28  C +13.6k / P +20.9k ｜ Activity HIGH ｜ 5D
12-29  C +10.7k / P +15.6k ｜ Activity HIGH ｜ 6D
12-30  C +11.2k / P +6.4k ｜ Activity HIGH ｜ 7D

📆 12-24 Forward Structure
存量OI: C 381.8k / P 352.1k，今日变化ΔOI: C +57.5k / P +44.8k，平值价格ATM: C $2.01 / P $2.13 ｜ ATM IV 12.6%，净 delta 敞口 767k shares
Top ΔOI: P 727 +5,087 ｜ C 728 +4,861 ｜ C 737 +4,343
仓位参考: Max Pain 722 ｜ Call Wall 750（+2.6%，弱）（OI 19.3k） ｜ Put Wall 710（-2.8%，弱）（OI 18.5k）
量化解读： 存量两侧均衡｜ATM IV 12.6%｜历史 Rank 71%（近端代理）｜IV/RV 0.56×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 767,284 股

📆 12-28 Forward Structure
存量OI: C 90.1k / P 76.2k，今日变化ΔOI: C +13.6k / P +20.9k，平值价格ATM: C $3.04 / P $3.13 ｜ ATM IV 8.7%，净 delta 敞口 -29k shares
Top ΔOI: P 722 +4,515 ｜ P 717 +4,511 ｜ C 780 +1,721
仓位参考: Max Pain 724 ｜ Call Wall 725（-0.8%，弱）（OI 6.0k） ｜ Put Wall 722（-1.2%，弱）（OI 5.4k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 8.7%｜历史 Rank 71%（近端代理）｜IV/RV 0.39×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 29,137 股

📆 12-29 Forward Structure
存量OI: C 51.5k / P 38.7k，今日变化ΔOI: C +10.7k / P +15.6k，平值价格ATM: C $3.92 / P $3.70 ｜ ATM IV 9.9%，净 delta 敞口 80k shares
Top ΔOI: P 708 +3,776 ｜ C 731 +1,435 ｜ C 790 +1,221
仓位参考: Max Pain 720 ｜ Call Wall 725（-0.8%，弱）（OI 3.6k） ｜ Put Wall 727（-0.5%，弱）（OI 1.2k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 9.9%｜历史 Rank 71%（近端代理）｜IV/RV 0.44×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 80,282 股

📆 12-30 Forward Structure
存量OI: C 55.9k / P 29.7k，今日变化ΔOI: C +11.2k / P +6.4k，平值价格ATM: C $4.68 / P $4.41 ｜ ATM IV 10.9%，净 delta 敞口 106k shares
Top ΔOI: C 727 +1,199 ｜ C 774 +967 ｜ C 775 +937
仓位参考: Max Pain 717 ｜ Call Wall 725（-0.8%，弱）（OI 3.9k）
量化解读： 存量 Call 重｜ATM IV 10.9%｜历史 Rank 71%（近端代理）｜IV/RV 0.49×（近似）｜净 delta 敞口 正 106,005 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-23/SPY_morning.json