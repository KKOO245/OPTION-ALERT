# 期权晚报 2026-12-24（快照 21:01 ET）

📊 市场环境

SPY $740.23 ｜ QQQ $680.84
VIX 14.82 ↓5.5%（5D -27.3%） ｜ Vol Regime: LOW
CNN 恐惧贪婪 54.3（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-25 01:04） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-28 137C ΔOI -5,001（距现价 -3.4%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 01-04 140C ΔOI +2,773 占该期限总 OI 10.1%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## NVDA---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
NVDA: 今开 140.03 → 收盘 141.83（+1.3%） ｜ 今日高 143.57 ｜ 低 139.88 ｜ 昨收 140.81 → 收盘 141.83（+0.7%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.42 | OI比 0.60 | ATM IV 24.8% | Skew -0.7pp | Term 2.58 | ExpMove ±2.1%（近端） | Rank 3%
量化视角： IV 历史低位（Rank 3%，期权偏便宜）｜期限结构正常偏陡（Term 2.58）｜Put 保护异常便宜（Skew -0.7pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.60）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.42×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.60×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-28（4D）±2.1% ｜ 12-30（6D）±3.6% ｜ 12-31（7D）±0.0% ｜ 01-04（11D）±5.0%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 207,016,051 | GEX Change vs 上次快照 -216,627,892 | Flip: Primary Flip: 134.18（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 843 / LOW 270 / INVALID 1223
结构观察区: Primary Flip 134.18（全链重定价，覆盖 99%）
最近结构参考: Flip 134（现价高于该位 5.7%）
量化视角： 正 Gamma（2.07亿，无历史分位）｜正 Gamma 减弱（2.17亿）｜现价位于 Flip 上方 5.71%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 135（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 134（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 138.0C — Vol 1,127 | 最新价 $5.40 | OI 3689→19623 (ΔOI +15934张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增15934张（+431.9% vs前日OI），连续性待观察（方向未知）
12-31 144.0C — Vol 6,728 | 最新价 $2.14 | OI 1936→17302 (ΔOI +15366张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增15366张（+793.7% vs前日OI），连续性待观察（方向未知）
01-08 70.0P — Vol 29 | 最新价 $0.01 | OI 1051→10661 (ΔOI +9610张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9610张（+914.4% vs前日OI），连续性待观察（方向未知）
12-31 140.0C — Vol 13,502 | 最新价 $4.15 | OI 26908→34777 (ΔOI +7869张) | ΔOI/Volume 58.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7869张（+29.2% vs前日OI），连续性待观察（方向未知）
12-31 142.0C — Vol 10,260 | 最新价 $3.02 | OI 3824→11412 (ΔOI +7588张) | ΔOI/Volume 74.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7588张（+198.4% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 56,367 张（Put 9,610 / Call 46,757），跨 2 个期限｜远端彩票/名义（1 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-28  C +17.0k / P +14.3k ｜ Activity HIGH ｜ 4D
12-30  C +12.1k / P +9.5k ｜ Activity HIGH ｜ 6D
12-31  C +86.4k / P +45.1k ｜ Activity HIGH ｜ 7D
01-04  C +7.2k / P +2.5k ｜ Activity HIGH ｜ 11D

📆 12-28 Forward Structure
存量OI: C 72.5k / P 43.3k，今日变化ΔOI: C +17.0k / P +14.3k，平值价格ATM: C $1.25 / P $1.70 ｜ ATM IV 24.9%，净 delta 敞口 198k shares
Top ΔOI: C 137 -5,001 ｜ C 145 +4,190 ｜ P 135 +3,169
仓位参考: Max Pain 135 ｜ Call Wall 140（-1.3%，弱）（OI 8.9k） ｜ Put Wall 135（-4.8%，弱）（OI 4.8k）
量化解读： 存量 Call 重｜ATM IV 24.9%｜历史 Rank 3%（近端代理）｜IV/RV 0.33×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 197,736 股

📆 12-30 Forward Structure
存量OI: C 45.4k / P 39.2k，今日变化ΔOI: C +12.1k / P +9.5k，平值价格ATM: C $2.40 / P $2.70 ｜ ATM IV 35.2%，净 delta 敞口 330k shares
Top ΔOI: P 138 +2,040 ｜ P 137 +1,723 ｜ C 150 +1,590
仓位参考: Max Pain 136 ｜ Call Wall 140（-1.3%，弱）（OI 5.7k） ｜ Put Wall 137（-3.4%，弱）（OI 4.1k）
量化解读： 存量两侧均衡｜ATM IV 35.2%｜历史 Rank 3%（近端代理）｜IV/RV 0.46×（近似）｜净 delta 敞口 正 329,779 股

📆 12-31 Forward Structure
存量OI: C 541.2k / P 273.4k，今日变化ΔOI: C +86.4k / P +45.1k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 38.3%，净 delta 敞口 3.7M shares
Top ΔOI: C 138 +15,934 ｜ C 144 +15,366 ｜ C 140 +7,869
仓位参考: Max Pain 135 ｜ Call Wall 150（+5.8%，弱）（OI 37.6k） ｜ Put Wall 130（-8.3%，弱）（OI 17.0k）
量化解读： 存量 Call 重｜ATM IV 38.3%｜历史 Rank 3%（近端代理）｜IV/RV 0.50×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 3,720,951 股

📆 01-04 Forward Structure
存量OI: C 20.2k / P 7.3k，今日变化ΔOI: C +7.2k / P +2.5k，平值价格ATM: C $3.45 / P $3.70 ｜ ATM IV 35.3%，净 delta 敞口 269k shares
Top ΔOI: C 140 +2,773 ｜ C 150 +1,308 ｜ C 145 +625
仓位参考: Max Pain 135 ｜ Call Wall 140（-1.3%，弱）（OI 4.1k） ｜ Put Wall 130（-8.3%）（OI 1.8k）
量化解读： 存量 Call 重｜ATM IV 35.3%｜历史 Rank 3%（近端代理）｜IV/RV 0.46×（近似）｜净 delta 敞口 正 269,285 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-24/NVDA_evening.json