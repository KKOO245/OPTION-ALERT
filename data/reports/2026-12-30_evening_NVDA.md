# 期权晚报 2026-12-30（快照 18:03 ET）

📊 市场环境

SPY $729.61 ｜ QQQ $669.63
VIX 16.82 ↑8.2%（5D -3.0%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 44.4（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-30 23:03） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🔴 **Gamma Regime 切换**: POSITIVE → NEGATIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）
🟡 **近现价集中开仓**: 12-31 138P ΔOI +4,459（距现价 +1.0%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## NVDA---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
NVDA: 今开 140.39 → 收盘 136.67（-2.6%） ｜ 今日高 140.48 ｜ 低 135.24 ｜ 昨收 140.11 → 收盘 136.67（-2.5%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.82 | OI比 0.74 | ATM IV 29.8% | Skew -0.9pp | Term 2.33 | ExpMove ±0.0%（近端） | Rank 8%
量化视角： IV 历史低位（Rank 8%，期权偏便宜）｜期限结构正常偏陡（Term 2.33）｜Put 保护异常便宜（Skew -0.9pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.74）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.82×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.74×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-31（1D）±0.0% ｜ 01-04（5D）±3.2% ｜ 01-06（7D）±5.1% ｜ 01-08（9D）±0.0%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) 105,674,398 | GEX Change vs 上次快照 -90,571,680 | Flip: Primary Flip: 134.52（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 91%（带内） ｜ IV 有效性: VALID 760 / LOW 303 / INVALID 1657
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 134.52（全链重定价，覆盖 91%）
最近结构参考: Flip 135（现价高于该位 1.6%）
量化视角： 正 Gamma（1.06亿，无历史分位）｜正 Gamma 减弱（9057万）｜现价位于 Flip 上方 1.60%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 140（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 135（全链重定价，覆盖 91%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 152.5C — Vol 3,909 | 最新价 $0.05 | OI 9205→19604 (ΔOI +10399张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增10399张（+113.0% vs前日OI），连续性待观察（方向未知）
12-31 145.0C — Vol 34,155 | 最新价 $0.41 | OI 54168→63085 (ΔOI +8917张) | ΔOI/Volume 26.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8917张（+16.5% vs前日OI），连续性待观察（方向未知）
量化视角： 2 个事件合计 ΔOI ≈ 19,316 张（Put 0 / Call 19,316），跨 1 个期限——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-31  C +16.1k / P +18.7k ｜ Activity HIGH ｜ 1D
01-04  C +15.0k / P +3.9k ｜ Activity HIGH ｜ 5D
01-06  C +6.7k / P +3.7k ｜ Activity HIGH ｜ 7D
01-08  C +11.5k / P +8.1k ｜ Activity HIGH ｜ 9D

📆 12-31 Forward Structure
存量OI: C 681.5k / P 340.6k，今日变化ΔOI: C +16.1k / P +18.7k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 42.2%，净 delta 敞口 -520k shares
Top ΔOI: P 138 +4,459 ｜ C 142 +3,814 ｜ P 160 -2,815
仓位参考: Max Pain 136 ｜ Call Wall 145（+6.1%，弱）（OI 65.4k） ｜ Put Wall 125（-8.5%，弱）（OI 26.3k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 42.2%｜历史 Rank 8%（近端代理）｜IV/RV 0.64×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 519,533 股

📆 01-04 Forward Structure
存量OI: C 53.5k / P 27.2k，今日变化ΔOI: C +15.0k / P +3.9k，平值价格ATM: C $2.11 / P $2.23 ｜ ATM IV 34.3%，净 delta 敞口 25k shares
Top ΔOI: C 149 +5,546 ｜ C 140 +2,556 ｜ C 150 +1,222
仓位参考: Max Pain 137 ｜ Call Wall 140（+2.4%，弱）（OI 7.1k） ｜ Put Wall 130（-4.9%，弱）（OI 3.0k）
量化解读： 存量 Call 重｜ATM IV 34.3%｜历史 Rank 8%（近端代理）｜IV/RV 0.52×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 25,321 股

📆 01-06 Forward Structure
存量OI: C 20.0k / P 10.0k，今日变化ΔOI: C +6.7k / P +3.7k，平值价格ATM: C $3.43 / P $3.50 ｜ ATM IV 45.9%，净 delta 敞口 -13k shares
Top ΔOI: C 145 +1,854 ｜ C 150 +910 ｜ C 142 +636
仓位参考: Max Pain 140 ｜ Call Wall 150（+9.8%，弱）（OI 2.7k） ｜ Put Wall 135（-1.2%）（OI 2.2k）
量化解读： 存量 Call 重｜ATM IV 45.9%｜历史 Rank 8%（近端代理）｜IV/RV 0.70×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 12,939 股

📆 01-08 Forward Structure
存量OI: C 186.0k / P 138.2k，今日变化ΔOI: C +11.5k / P +8.1k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 66.1%，净 delta 敞口 81k shares
Top ΔOI: C 150 +2,588 ｜ C 155 +1,621
仓位参考: Max Pain 135 ｜ Call Wall 150（+9.8%，弱）（OI 17.1k）
量化解读： 存量 Call 重｜ATM IV 66.1%｜历史 Rank 8%（近端代理）｜IV/RV 1.00×（近似）｜净 delta 敞口 正 80,990 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-30/NVDA_evening.json