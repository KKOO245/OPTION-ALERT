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
🟡 **近现价集中开仓**: 12-24 85P ΔOI +1,984（距现价 -2.7%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SNDK---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SNDK: 今开 84.84 → 收盘 87.32（+2.9%） ｜ 今日高 87.91 ｜ 低 84.16 ｜ 昨收 86.34 → 收盘 87.32（+1.1%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.49 | OI比 0.54 | ATM IV 75.2% | Skew 0.6pp | Term 1.05 | ExpMove ±3.0%（近端） | Rank 26%
量化视角： IV 中性（Rank 26%）｜期限结构正常（Term 1.05）｜保护溢价薄（Skew 0.6pp）｜存量 Call 偏重（OI比 0.54）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.49×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.54×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-24（1D）±3.0% ｜ 12-31（8D）±7.8% ｜ 01-08（16D）±12.7% ｜ 01-15（23D）±16.3%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 22,877,694 | GEX Change vs 上次快照 15,970,358 | Flip: Primary Flip: 84.73（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 96%（带内） ｜ IV 有效性: VALID 620 / LOW 536 / INVALID 410
结构观察区: Primary Flip 84.73（全链重定价，覆盖 96%）
最近结构参考: Flip 85（现价高于该位 3.0%）
量化视角： 正 Gamma（2288万，无历史分位）｜正 Gamma 增强（+1597万）｜现价位于 Flip 上方 3.05%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 88（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 85（全链重定价，覆盖 96%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 88.75P — Vol 120 | 最新价 $5.70 | OI 378→8533 (ΔOI +8155张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8155张（+2157.4% vs前日OI），连续性待观察（方向未知）
12-31 92.0C — Vol 1,269 | 最新价 $2.02 | OI 146→8202 (ΔOI +8056张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8056张（+5517.8% vs前日OI），连续性待观察（方向未知）
01-15 82.5P — Vol 317 | 最新价 $5.40 | OI 5870→9171 (ΔOI +3301张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3301张（+56.2% vs前日OI），连续性待观察（方向未知）
12-24 90.0C — Vol 8,450 | 最新价 $0.85 | OI 5386→8532 (ΔOI +3146张) | ΔOI/Volume 37.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3146张（+58.4% vs前日OI），连续性待观察（方向未知）
12-24 80.0P — Vol 3,177 | 最新价 $0.35 | OI 2874→4796 (ΔOI +1922张) | ΔOI/Volume 60.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1922张（+66.9% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 24,580 张（Put 13,378 / Call 11,202），跨 3 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $6M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +8.5k / P +3.8k ｜ Activity HIGH ｜ 1D
12-31  C +7.2k / P +9.2k ｜ Activity HIGH ｜ 8D
01-08  C +1.9k / P +1.2k ｜ Activity HIGH ｜ 16D
01-15  C +5.3k / P -17.9k ｜ Activity HIGH ｜ 23D

📆 12-24 Forward Structure
存量OI: C 137.2k / P 73.4k，今日变化ΔOI: C +8.5k / P +3.8k，平值价格ATM: C $1.25 / P $1.35 ｜ ATM IV 75.2%，净 delta 敞口 612k shares
Top ΔOI: P 85 +1,984 ｜ P 84 +1,685 ｜ C 86 +1,556
仓位参考: Max Pain 88 ｜ Call Wall 90（+3.1%，弱）（OI 9.9k） ｜ Put Wall 85（-2.7%，弱）（OI 5.1k）
量化解读： 存量 Call 重｜ATM IV 75.2%｜历史 Rank 26%（近端代理）｜IV/RV 0.75×（近似）｜净 delta 敞口 正 611,685 股

📆 12-31 Forward Structure
存量OI: C 98.8k / P 61.9k，今日变化ΔOI: C +7.2k / P +9.2k，平值价格ATM: C $3.48 / P $3.36 ｜ ATM IV 66.6%，净 delta 敞口 102k shares
Top ΔOI: P 84 +5,511 ｜ C 85 +1,491
仓位参考: Max Pain 89 ｜ Call Wall 92（+5.4%，弱）（OI 8.8k） ｜ Put Wall 88.75（+1.6%）（OI 8.6k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 66.6%｜历史 Rank 26%（近端代理）｜IV/RV 0.66×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 101,540 股

📆 01-08 Forward Structure
存量OI: C 22.9k / P 14.9k，今日变化ΔOI: C +1.9k / P +1.2k，平值价格ATM: C $5.70 / P $5.39 ｜ ATM IV 75.6%，净 delta 敞口 82k shares
Top ΔOI: C 70 +562 ｜ C 100 +329 ｜ P 85 +265
仓位参考: Max Pain 90 ｜ Call Wall 90（+3.1%，弱）（OI 1.6k） ｜ Put Wall 80（-8.4%，弱）（OI 2.1k）
量化解读： 存量 Call 重｜ATM IV 75.6%｜历史 Rank 26%（近端代理）｜IV/RV 0.75×（近似）｜净 delta 敞口 正 81,507 股

📆 01-15 Forward Structure
存量OI: C 906.9k / P 935.6k，今日变化ΔOI: C +5.3k / P -17.9k，平值价格ATM: C $7.19 / P $7.05 ｜ ATM IV 78.2%，净 delta 敞口 2.3M shares
Top ΔOI: P 150 -10,469 ｜ C 90 +5,528 ｜ P 153 -1,784
仓位参考: Max Pain 95 ｜ Call Wall 88.75（+1.6%，弱）（OI 23.3k） ｜ Put Wall 87.5（+0.2%，弱）（OI 23.2k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 78.2%｜历史 Rank 26%（近端代理）｜IV/RV 0.78×（近似）｜净 delta 敞口 正 2,312,751 股

📅 事件差分（观察，非因果）: 12-24（1D）ATM IV 75.2% vs 12-31 66.6%（差 +8.6pp）——覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-23/SNDK_evening.json