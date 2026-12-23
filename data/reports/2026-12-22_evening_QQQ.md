# 期权晚报 2026-12-22（快照 21:01 ET）

📊 市场环境

SPY $728.70 ｜ QQQ $nan
VIX 17.35 ↑2.1%（5D -31.7%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 44.1（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-23 01:04） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-23 08:30　【高】Personal Spending MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】PCE 物价 Price Index MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】Personal Income MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.7
- 周三 12-23 08:30　【高】GDP 增速 Rate QoQ Final　预测 4.3 ｜ 实际 待公布 ｜ 前值 2.2
- 周三 12-23 08:30　【高】耐用品订单 Orders MoM　预测 -0.6 ｜ 实际 待公布 ｜ 前值 0.2

🔍 重点速览
🔴 **Gamma Regime 切换**: NEGATIVE → POSITIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）
🟡 **近现价集中开仓**: 12-23 660P ΔOI +7,124（距现价 -1.4%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## QQQ---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
QQQ: 今开 670.19 → 收盘 669.19（-0.1%） ｜ 今日高 670.27 ｜ 低 663.36 ｜ 昨收 677.99 → 收盘 669.19（-1.3%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 1.04 | OI比 2.00 | ATM IV 21.7% | Skew 3.5pp | Term 0.93 | ExpMove ±0.9%（近端） | Rank 62%
量化视角： IV 中性（Rank 62%）｜期限结构正常（Term 0.93）｜保护溢价中性（Skew 3.5pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 1.04×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 2.00×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Put-dominant
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 55% ｜ P/C OI(近端) 77%
量化视角的组合解读： Gamma 处于历史中位（GEX 分位 55%）｜近端持仓结构中性（P/C OI 分位 77%）——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-23（1D）±0.9% ｜ 12-24（2D）±1.2% ｜ 12-28（6D）±1.6% ｜ 12-29（7D）±1.9%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 31,109,923 | GEX Change vs 上次快照 111,358,973 | Flip: Primary Flip: 668.45（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 98%（带内） ｜ IV 有效性: VALID 2397 / LOW 442 / INVALID 2833
结构观察区: Primary Flip 668.45（全链重定价，覆盖 98%）
最近结构参考: Flip 668（现价高于该位 0.1%）
量化视角： 正 Gamma（3111万，历史分位 55%，中性区）｜由负转正（+1.11亿）｜现价位于 Flip 上方 0.11%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 670（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 668（全链重定价，覆盖 98%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 630.0P — Vol 40,002 | 最新价 $0.91 | OI 31888→55369 (ΔOI +23481张) | ΔOI/Volume 58.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增23481张（+73.6% vs前日OI），连续性待观察（方向未知）
12-31 595.0P — Vol 20,719 | 最新价 $0.26 | OI 4923→28108 (ΔOI +23185张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增23185张（+470.9% vs前日OI），连续性待观察（方向未知）
01-15 660.0P — Vol 8,042 | 最新价 $9.61 | OI 33204→41896 (ΔOI +8692张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8692张（+26.2% vs前日OI），连续性待观察（方向未知）
12-28 550.0P — Vol 2 | 最新价 $0.04 | OI 65→8705 (ΔOI +8640张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8640张（+13292.3% vs前日OI），连续性待观察（方向未知）
12-31 693.0C — Vol 477 | 最新价 $0.86 | OI 3074→10711 (ΔOI +7637张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7637张（+248.4% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 71,635 张（Put 63,998 / Call 7,637），跨 3 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $8M，买/卖方向不可观测）｜远端彩票/名义（2 档，距现价 >10%，价 ≤$0.05）｜多期限 Put 集中加仓呈尾部对冲特征（买/卖方向不可观测）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-23  C +19.6k / P +31.8k ｜ Activity HIGH ｜ 1D
12-24  C +27.9k / P +27.3k ｜ Activity HIGH ｜ 2D
12-28  C +8.2k / P +37.7k ｜ Activity HIGH ｜ 6D
12-29  C +4.5k / P +12.6k ｜ Activity HIGH ｜ 7D

📆 12-23 Forward Structure
存量OI: C 55.5k / P 111.2k，今日变化ΔOI: C +19.6k / P +31.8k，平值价格ATM: C $3.51 / P $2.65 ｜ ATM IV 21.7%，净 delta 敞口 -591k shares
Top ΔOI: P 660 +7,124 ｜ C 690 +4,235 ｜ C 680 +3,482
仓位参考: Max Pain 670 ｜ Call Wall 680（+1.6%，弱）（OI 8.0k） ｜ Put Wall 660（-1.4%，弱）（OI 10.3k）
量化解读： 存量 Put 重｜ATM IV 21.7%｜历史 Rank 62%（近端代理）｜IV/RV 0.70×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 591,323 股

📆 12-24 Forward Structure
存量OI: C 181.4k / P 248.3k，今日变化ΔOI: C +27.9k / P +27.3k，平值价格ATM: C $4.45 / P $3.32 ｜ ATM IV 19.8%，净 delta 敞口 -767k shares
Top ΔOI: C 700 +6,769 ｜ P 670 +5,556
仓位参考: Max Pain 666 ｜ Call Wall 685（+2.4%，弱）（OI 15.1k） ｜ Put Wall 670（+0.1%，弱）（OI 10.7k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 19.8%｜历史 Rank 62%（近端代理）｜IV/RV 0.63×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 766,595 股

📆 12-28 Forward Structure
存量OI: C 35.8k / P 61.1k，今日变化ΔOI: C +8.2k / P +37.7k，平值价格ATM: C $5.85 / P $4.67 ｜ ATM IV 15.2%，净 delta 敞口 -170k shares
仓位参考: Max Pain 655 ｜ Call Wall 650（-2.9%，弱）（OI 3.2k） ｜ Put Wall 669（-0.0%，弱）（OI 2.1k）
量化解读： 存量 Put 重｜ATM IV 15.2%｜历史 Rank 62%（近端代理）｜IV/RV 0.49×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 169,723 股

📆 12-29 Forward Structure
存量OI: C 32.8k / P 44.7k，今日变化ΔOI: C +4.5k / P +12.6k，平值价格ATM: C $6.93 / P $5.54 ｜ ATM IV 16.8%，净 delta 敞口 -31k shares
Top ΔOI: P 646 +1,379 ｜ C 685 +1,294
仓位参考: Max Pain 665 ｜ Call Wall 670（+0.1%）（OI 17.2k） ｜ Put Wall 665（-0.6%）（OI 17.3k）
量化解读： 存量 Put 重｜ATM IV 16.8%｜历史 Rank 62%（近端代理）｜IV/RV 0.54×（近似）｜净 delta 敞口 负 31,456 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-22/QQQ_evening.json