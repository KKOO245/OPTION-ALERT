# 期权晚报 2026-12-22（快照 16:40 ET）

📊 市场环境

SPY $728.70 ｜ QQQ $669.19
VIX 17.35 ↑2.1%（5D -31.7%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 44.1（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-22 21:39） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-23 08:30　【高】Personal Spending MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】PCE 物价 Price Index MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】Personal Income MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.7
- 周三 12-23 08:30　【高】GDP 增速 Rate QoQ Final　预测 4.3 ｜ 实际 待公布 ｜ 前值 2.2
- 周三 12-23 08:30　【高】耐用品订单 Orders MoM　预测 -0.6 ｜ 实际 待公布 ｜ 前值 0.2

🔍 重点速览
🟡 **近现价集中开仓**: 12-23 740C ΔOI +10,779（距现价 +1.6%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SPY---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SPY: 今开 728.90 → 收盘 728.70（-0.0%） ｜ 今日高 729.05 ｜ 低 724.55 ｜ 昨收 731.48 → 收盘 728.70（-0.4%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 1.20 | OI比 0.85 | ATM IV 13.6% | Skew 2.1pp | Term 1.02 | ExpMove ±0.6%（近端） | Rank 52%
量化视角： IV 中性（Rank 52%）｜期限结构正常（Term 1.02）｜保护溢价中性（Skew 2.1pp）｜当日成交偏 Put（P/C量 1.20）——观察点，非方向信号
   ⇒ Put/Call Volume: 1.20×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.85×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量接近均衡
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 67% ｜ P/C OI(近端) 1%
量化视角的组合解读： Gamma 处于历史中位（GEX 分位 67%）｜近端持仓极端 Call 重（P/C OI 分位 1%，历史极低区）——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-23（1D）±0.6% ｜ 12-24（2D）±0.7% ｜ 12-28（6D）±1.0% ｜ 12-29（7D）±1.2%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 558,819,762 | GEX Change vs 上次快照 72,382,586 | Flip: Primary Flip: 723.68（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 94%（带内） ｜ IV 有效性: VALID 2629 / LOW 614 / INVALID 2973
结构观察区: Primary Flip 723.68（全链重定价，覆盖 94%）
Call Wall 750（现价低于该位 2.8%）
最近结构参考: Flip 724（现价高于该位 0.7%）
量化视角： 正 Gamma（5.59亿，历史分位 67%，中性区）｜正 Gamma 增强（+7238万）｜现价位于 Flip 上方 0.69%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 726（MaxPain，仅结算参考）；上方 750（Call Wall）。
• Gamma 区域：切换参考 724（全链重定价，覆盖 94%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 705.0P — Vol 33,241 | 最新价 $3.43 | OI 28295→89079 (ΔOI +60784张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增60784张（+214.8% vs前日OI），连续性待观察（方向未知）
01-15 685.0P — Vol 30,157 | 最新价 $1.85 | OI 29888→79870 (ΔOI +49982张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增49982张（+167.2% vs前日OI），连续性待观察（方向未知）
12-31 698.0P — Vol 2,012 | 最新价 $0.71 | OI 8731→23287 (ΔOI +14556张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增14556张（+166.7% vs前日OI），连续性待观察（方向未知）
01-15 692.0P — Vol 15,662 | 最新价 $2.28 | OI 999→15490 (ΔOI +14491张) | ΔOI/Volume 92.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增14491张（+1450.5% vs前日OI），连续性待观察（方向未知）
量化视角： 4 个事件合计 ΔOI ≈ 139,813 张（Put 139,813 / Call 0），跨 2 个期限｜近端保护（2 档，距现价 ≤5%，权利金合计约 $33M，买/卖方向不可观测）｜多期限 Put 集中加仓呈尾部对冲特征（买/卖方向不可观测）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-23  C +65.6k / P +36.6k ｜ Activity HIGH ｜ 1D
12-24  C +39.7k / P +36.8k ｜ Activity HIGH ｜ 2D
12-28  C +10.9k / P +12.1k ｜ Activity HIGH ｜ 6D
12-29  C +8.0k / P +6.4k ｜ Activity HIGH ｜ 7D

📆 12-23 Forward Structure
存量OI: C 161.6k / P 114.6k，今日变化ΔOI: C +65.6k / P +36.6k，平值价格ATM: C $2.08 / P $2.34 ｜ ATM IV 14.4%，净 delta 敞口 -651k shares
Top ΔOI: C 740 +10,779 ｜ C 742 +8,473 ｜ C 750 +6,807
仓位参考: Max Pain 726 ｜ Call Wall 740（+1.6%，弱）（OI 13.3k） ｜ Put Wall 730（+0.2%，弱）（OI 5.5k）
量化解读： 存量 Call 重｜ATM IV 14.4%｜历史 Rank 52%（近端代理）｜IV/RV 0.64×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 651,236 股

📆 12-24 Forward Structure
存量OI: C 324.3k / P 307.3k，今日变化ΔOI: C +39.7k / P +36.8k，平值价格ATM: C $2.71 / P $2.63 ｜ ATM IV 12.6%，净 delta 敞口 -556k shares
Top ΔOI: P 710 +3,870 ｜ P 730 +3,571 ｜ P 667 +3,569
仓位参考: Max Pain 720 ｜ Call Wall 750（+2.9%，弱）（OI 16.7k） ｜ Put Wall 710（-2.6%，弱）（OI 17.1k）
量化解读： 存量两侧均衡｜ATM IV 12.6%｜历史 Rank 52%（近端代理）｜IV/RV 0.56×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 556,071 股

📆 12-28 Forward Structure
存量OI: C 76.5k / P 55.4k，今日变化ΔOI: C +10.9k / P +12.1k，平值价格ATM: C $3.73 / P $3.55 ｜ ATM IV 9.8%，净 delta 敞口 -386k shares
Top ΔOI: P 725 +3,272 ｜ C 725 -2,944 ｜ P 730 +1,719
仓位参考: Max Pain 721 ｜ Call Wall 725（-0.5%）（OI 6.6k） ｜ Put Wall 725（-0.5%，弱）（OI 3.6k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 9.8%｜历史 Rank 52%（近端代理）｜IV/RV 0.43×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 385,963 股

📆 12-29 Forward Structure
存量OI: C 40.8k / P 23.1k，今日变化ΔOI: C +8.0k / P +6.4k，平值价格ATM: C $4.50 / P $4.26 ｜ ATM IV 10.9%，净 delta 敞口 -24k shares
Top ΔOI: C 746 +851 ｜ P 730 +754 ｜ C 780 +695
仓位参考: Max Pain 715 ｜ Call Wall 715（-1.9%，弱）（OI 3.5k） ｜ Put Wall 710（-2.6%，弱）（OI 1.0k）
量化解读： 存量 Call 重｜ATM IV 10.9%｜历史 Rank 52%（近端代理）｜IV/RV 0.48×（近似）｜净 delta 敞口 负 23,571 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-22/SPY_evening.json