# 期权晚报 2026-12-21（快照 21:35 ET）

📊 市场环境

SPY $731.48 ｜ QQQ $677.99
VIX 17.00 ↓2.2%（5D -30.9%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 40.1（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-22 01:04） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-23 08:30　【高】Personal Spending MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】PCE 物价 Price Index MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】Personal Income MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.7
- 周三 12-23 08:30　【高】GDP 增速 Rate QoQ Final　预测 4.3 ｜ 实际 待公布 ｜ 前值 2.2
- 周三 12-23 08:30　【高】耐用品订单 Orders MoM　预测 -0.6 ｜ 实际 待公布 ｜ 前值 0.2

🔍 重点速览
🟡 **近现价集中开仓**: 12-22 663P ΔOI +12,880（距现价 -2.2%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## QQQ---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
QQQ: 今开 679.97 → 收盘 677.99（-0.3%） ｜ 今日高 681.60 ｜ 低 672.93 ｜ 昨收 677.90 → 收盘 677.99（+0.0%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 1.03 | OI比 2.43 | ATM IV 18.1% | Skew 4.1pp | Term 1.06 | ExpMove ±0.8%（近端） | Rank 45%
量化视角： IV 中性（Rank 45%）｜期限结构正常（Term 1.06）｜保护溢价中性（Skew 4.1pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 1.03×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 2.43×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Put-dominant
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 88% ｜ P/C OI(近端) 91%
量化视角的组合解读： Gamma 异常偏正（GEX 分位 88%）｜近端 Put 显著偏重（P/C OI 分位 91%，历史高位区）｜⚠️ 需重点观察：持仓极端 + Gamma 异常侧组合——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-22（1D）±0.8% ｜ 12-23（2D）±1.1% ｜ 12-24（3D）±1.3% ｜ 12-28（7D）±1.6%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 467,414,631 | GEX Change vs 上次快照 229,372,664 | Flip: Primary Flip: 666.40（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 96%（带内） ｜ IV 有效性: VALID 2547 / LOW 426 / INVALID 2527
结构观察区: Primary Flip 666.40（全链重定价，覆盖 96%）
Call Wall 680（弱结构｜现价低于该位 0.3%）
最近结构参考: Call Wall 680（现价低于该位 0.3%）
量化视角： 正 Gamma（4.67亿，历史分位偏正区，比 88% 的交易日更正）｜正 Gamma 增强（+2.29亿）｜现价位于 Flip 上方 1.74%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 669（MaxPain，仅结算参考）；上方 680（Call Wall，弱结构）。
• Gamma 区域：切换参考 666（全链重定价，覆盖 96%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 625.0P — Vol 1,907 | 最新价 $2.68 | OI 35918→54842 (ΔOI +18924张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增18924张（+52.7% vs前日OI），连续性待观察（方向未知）
12-29 665.0P — Vol 777 | 最新价 $2.41 | OI 28→17196 (ΔOI +17168张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增17168张（+61314.3% vs前日OI），连续性待观察（方向未知）
12-29 670.0C — Vol 245 | 最新价 $12.21 | OI 201→17141 (ΔOI +16940张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增16940张（+8427.9% vs前日OI），连续性待观察（方向未知）
12-22 663.0P — Vol 19,851 | 最新价 $0.15 | OI 259→13139 (ΔOI +12880张) | ΔOI/Volume 64.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增12880张（+4973.0% vs前日OI），连续性待观察（方向未知）
12-23 550.0P — Vol 9 | 最新价 $0.01 | OI 562→10259 (ΔOI +9697张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9697张（+1725.4% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 75,609 张（Put 58,669 / Call 16,940），跨 4 个期限｜近端保护（2 档，距现价 ≤5%，权利金合计约 $9M，买/卖方向不可观测）｜远端彩票/名义（1 档，距现价 >10%，价 ≤$0.05）｜多期限 Put 集中加仓呈尾部对冲特征（买/卖方向不可观测）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-22  C +6.6k / P +48.9k ｜ Activity HIGH ｜ 1D
12-23  C +0.8k / P +45.7k ｜ Activity HIGH ｜ 2D
12-24  C +1.6k / P +29.5k ｜ Activity HIGH ｜ 3D
12-28  C +3.5k / P +9.3k ｜ Activity HIGH ｜ 7D

📆 12-22 Forward Structure
存量OI: C 44.5k / P 107.9k，今日变化ΔOI: C +6.6k / P +48.9k，平值价格ATM: C $2.43 / P $2.70 ｜ ATM IV 18.1%，净 delta 敞口 -1.4M shares
Top ΔOI: P 663 +12,880 ｜ P 636 +5,989 ｜ C 715 +4,972
仓位参考: Max Pain 669 ｜ Call Wall 685（+1.0%，弱）（OI 3.0k） ｜ Put Wall 663（-2.2%）（OI 13.1k）
量化解读： 存量 Put 重｜ATM IV 18.1%｜历史 Rank 45%（近端代理）｜IV/RV 0.58×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 1,383,560 股

📆 12-23 Forward Structure
存量OI: C 36.0k / P 79.4k，今日变化ΔOI: C +0.8k / P +45.7k，平值价格ATM: C $3.61 / P $3.73 ｜ ATM IV 18.4%，净 delta 敞口 -1.1M shares
Top ΔOI: C 640 -5,641
仓位参考: Max Pain 667 ｜ Call Wall 680（+0.3%，弱）（OI 4.5k） ｜ Put Wall 660（-2.7%，弱）（OI 3.1k）
量化解读： 存量 Put 重｜ATM IV 18.4%｜历史 Rank 45%（近端代理）｜IV/RV 0.59×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 1,109,196 股

📆 12-24 Forward Structure
存量OI: C 153.5k / P 221.0k，今日变化ΔOI: C +1.6k / P +29.5k，平值价格ATM: C $4.34 / P $4.29 ｜ ATM IV 17.9%，净 delta 敞口 -2.2M shares
Top ΔOI: C 640 -9,414 ｜ P 664 +4,343 ｜ P 670 +4,097
仓位参考: Max Pain 664 ｜ Call Wall 685（+1.0%，弱）（OI 13.7k） ｜ Put Wall 664（-2.1%，弱）（OI 5.5k）
量化解读： 存量 Put 重｜ATM IV 17.9%｜历史 Rank 45%（近端代理）｜IV/RV 0.57×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 2,203,295 股

📆 12-28 Forward Structure
存量OI: C 27.6k / P 23.4k，今日变化ΔOI: C +3.5k / P +9.3k，平值价格ATM: C $5.82 / P $5.40 ｜ ATM IV 14.7%，净 delta 敞口 -93k shares
Top ΔOI: P 669 +2,045 ｜ P 670 +491 ｜ P 666 +457
仓位参考: Max Pain 650 ｜ Call Wall 660（-2.7%，弱）（OI 2.1k） ｜ Put Wall 669（-1.3%，弱）（OI 2.1k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 14.7%｜历史 Rank 45%（近端代理）｜IV/RV 0.47×（近似）｜净 delta 敞口 负 92,805 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-21/QQQ_evening.json