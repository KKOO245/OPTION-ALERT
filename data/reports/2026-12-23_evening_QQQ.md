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
🟡 **近现价集中开仓**: 12-24 660P ΔOI +6,379（距现价 -2.5%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## QQQ---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
QQQ: 今开 667.98 → 收盘 677.26（+1.4%） ｜ 今日高 677.74 ｜ 低 666.40 ｜ 昨收 669.19 → 收盘 677.26（+1.2%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.76 | OI比 1.29 | ATM IV 13.9% | Skew 1.1pp | Term 1.29 | ExpMove ±0.6%（近端） | Rank 22%
量化视角： IV 历史低位（Rank 22%，期权偏便宜）｜期限结构正常偏陡（Term 1.29）｜保护溢价薄（Skew 1.1pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.76×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 1.29×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Put-dominant
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 90% ｜ P/C OI(近端) 20%
量化视角的组合解读： Gamma 异常偏正（GEX 分位 90%）｜近端持仓结构中性（P/C OI 分位 20%）——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-24（1D）±0.6% ｜ 12-28（5D）±1.0% ｜ 12-29（6D）±1.3% ｜ 12-30（7D）±1.6%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 516,890,940 | GEX Change vs 上次快照 130,571,505 | Flip: Primary Flip: 668.06（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 96%（带内） ｜ IV 有效性: VALID 2388 / LOW 524 / INVALID 2680
结构观察区: Primary Flip 668.06（全链重定价，覆盖 96%）
最近结构参考: Flip 668（现价高于该位 1.4%）
量化视角： 正 Gamma（5.17亿，历史分位偏正区，比 90% 的交易日更正）｜正 Gamma 增强（+1.31亿）｜现价位于 Flip 上方 1.38%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 665（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 668（全链重定价，覆盖 96%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 630.0P — Vol 4,747 | 最新价 $0.34 | OI 55369→77187 (ΔOI +21818张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增21818张（+39.4% vs前日OI），连续性待观察（方向未知）
12-31 595.0P — Vol 295 | 最新价 $0.10 | OI 28108→48097 (ΔOI +19989张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增19989张（+71.1% vs前日OI），连续性待观察（方向未知）
12-24 660.0P — Vol 25,061 | 最新价 $0.03 | OI 6153→12532 (ΔOI +6379张) | ΔOI/Volume 25.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6379张（+103.7% vs前日OI），连续性待观察（方向未知）
01-15 665.0P — Vol 3,216 | 最新价 $7.05 | OI 24535→30755 (ΔOI +6220张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6220张（+25.4% vs前日OI），连续性待观察（方向未知）
01-15 642.0P — Vol 205 | 最新价 $3.30 | OI 8→5115 (ΔOI +5107张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5107张（+63837.5% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 59,513 张（Put 59,513 / Call 0），跨 3 个期限｜近端保护（2 档，距现价 ≤5%，权利金合计约 $6M，买/卖方向不可观测）｜远端彩票/名义（1 档，距现价 >10%，价 ≤$0.05）｜多期限 Put 集中加仓呈尾部对冲特征（买/卖方向不可观测）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +27.0k / P +20.4k ｜ Activity MEDIUM △ ｜ 1D
12-28  C +11.1k / P +11.0k ｜ Activity HIGH ｜ 5D
12-29  C +10.0k / P +14.7k ｜ Activity HIGH ｜ 6D
12-30  C +7.2k / P +10.9k ｜ Activity HIGH ｜ 7D

📆 12-24 Forward Structure
存量OI: C 208.4k / P 268.8k，今日变化ΔOI: C +27.0k / P +20.4k，平值价格ATM: C $2.42 / P $1.37 ｜ ATM IV 13.9%，净 delta 敞口 1.4M shares
Top ΔOI: P 660 +6,379 ｜ C 690 +5,069 ｜ C 680 +3,391
仓位参考: Max Pain 665 ｜ Call Wall 685（+1.1%，弱）（OI 15.8k） ｜ Put Wall 660（-2.5%，弱）（OI 12.5k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 13.9%｜历史 Rank 22%（近端代理）｜IV/RV 0.44×（近似）｜净 delta 敞口 正 1,415,487 股

📆 12-28 Forward Structure
存量OI: C 46.9k / P 72.0k，今日变化ΔOI: C +11.1k / P +11.0k，平值价格ATM: C $4.06 / P $2.89 ｜ ATM IV 10.8%，净 delta 敞口 353k shares
Top ΔOI: P 660 +1,719 ｜ C 684 +1,239 ｜ C 711 +1,015
仓位参考: Max Pain 658 ｜ Call Wall 660（-2.5%，弱）（OI 2.0k） ｜ Put Wall 669（-1.2%，弱）（OI 2.2k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 10.8%｜历史 Rank 22%（近端代理）｜IV/RV 0.34×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 352,845 股

📆 12-29 Forward Structure
存量OI: C 42.9k / P 59.4k，今日变化ΔOI: C +10.0k / P +14.7k，平值价格ATM: C $5.06 / P $3.80 ｜ ATM IV 12.7%，净 delta 敞口 301k shares
Top ΔOI: P 665 +3,910 ｜ P 660 +3,789 ｜ C 690 +2,338
仓位参考: Max Pain 665 ｜ Call Wall 670（-1.1%）（OI 18.3k） ｜ Put Wall 665（-1.8%）（OI 21.2k）
量化解读： 存量 Put 重｜ATM IV 12.7%｜历史 Rank 22%（近端代理）｜IV/RV 0.40×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 300,959 股

📆 12-30 Forward Structure
存量OI: C 25.3k / P 25.6k，今日变化ΔOI: C +7.2k / P +10.9k，平值价格ATM: C $6.06 / P $4.66 ｜ ATM IV 14.1%，净 delta 敞口 221k shares
Top ΔOI: C 695 +1,562 ｜ P 631 +1,351
仓位参考: Max Pain 661 ｜ Call Wall 695（+2.6%）（OI 4.5k） ｜ Put Wall 660（-2.5%，弱）（OI 1.6k）
量化解读： 存量两侧均衡｜ATM IV 14.1%｜历史 Rank 22%（近端代理）｜IV/RV 0.45×（近似）｜净 delta 敞口 正 220,551 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-23/QQQ_evening.json