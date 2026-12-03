# 期权晚报 2026-12-03（快照 16:40 ET）

📊 市场环境

SPY $739.18 ｜ QQQ $672.16
VIX 18.46 ↑0.4%（5D -31.1%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 47.2（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据来源：全部更新自 2026-12-03

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周四 12-03 10:00　【高】ISM 非制造业 PMI　预测 54.5 ｜ 实际 55.8 ｜ 前值 54.5　✅ 今日已公布
- 周五 12-04 08:30　【高】Non Farm Payrolls　预测 90 ｜ 实际 待公布 ｜ 前值 165
- 周五 12-04 08:30　【高】失业率　预测 4.1 ｜ 实际 待公布 ｜ 前值 4.1
- 周五 12-04 10:00　【高】密歇根消费者信心 Consumer Sentiment Prel　预测 53 ｜ 实际 待公布 ｜ 前值 51

🔍 重点速览
🟡 **近现价集中开仓**: 12-04 275P ΔOI -1,904（距现价 -0.6%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## IWM

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
IWM: 今开 274.80 → 收盘 276.71（+0.7%） ｜ 今日高 276.92 ｜ 低 273.64 ｜ 昨收 276.97 → 收盘 276.71（-0.1%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.78 | OI比 1.17 | ATM IV 18.7% | Skew 11.7pp | Term 0.93 | ExpMove ±0.8%（近端） | Rank 16%
量化视角： IV 历史低位（Rank 16%，期权偏便宜）｜期限结构正常（Term 0.93）｜保护溢价显著（Skew 11.7pp，Put 明显贵于 Call）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.78×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 1.17×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-04（1D）±0.8% ｜ 12-07（4D）±1.1% ｜ 12-08（5D）±1.3% ｜ 12-09（6D）±1.7%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -336,033,951 | GEX Change vs 上次快照 63,584,140 | Flip: Primary Flip: 281.02（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 95%（带内） ｜ IV 有效性: VALID 1128 / LOW 234 / INVALID 1450
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 281.02（全链重定价，覆盖 95%）
Put Wall 250（弱结构｜现价高于该位 10.7%） | Call Wall 300（弱结构｜现价低于该位 7.8%）
最近结构参考: Flip 281（现价低于该位 1.5%）
量化视角： 负 Gamma（3.36亿，无历史分位）｜负 Gamma 缓解（+6358万）｜现价位于 Flip 下方 1.53%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 250（Put Wall，弱结构） / 275（MaxPain，仅结算参考）；上方 300（Call Wall，弱结构）。
• Gamma 区域：切换参考 281（全链重定价，覆盖 95%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-04  C +8.4k / P -0.7k ｜ Activity HIGH ｜ 1D
12-07  C +2.1k / P +0.8k ｜ Activity HIGH ｜ 4D
12-08  C +0.8k / P +2.1k ｜ Activity HIGH ｜ 5D
12-09  C +2.2k / P +2.6k ｜ Activity HIGH ｜ 6D

📆 12-04 Forward Structure
存量OI: C 117.2k / P 195.3k，今日变化ΔOI: C +8.4k / P -0.7k，平值价格ATM: C $1.04 / P $1.23 ｜ ATM IV 19.7%，净 delta 敞口 184k shares
Top ΔOI: P 254 -2,194 ｜ P 252 +2,024 ｜ P 275 -1,904
仓位参考: Max Pain 272 ｜ Call Wall 280（+1.2%，弱）（OI 9.8k） ｜ Put Wall 254（-8.2%）（OI 29.9k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 19.7%｜历史 Rank 16%（近端代理）｜IV/RV 0.86×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 184,270 股

📆 12-07 Forward Structure
存量OI: C 14.3k / P 11.1k，今日变化ΔOI: C +2.1k / P +0.8k，平值价格ATM: C $1.48 / P $1.63 ｜ ATM IV 13.4%，净 delta 敞口 -26k shares
Top ΔOI: C 282 +999 ｜ C 281 +736 ｜ C 283 +455
仓位参考: Max Pain 273 ｜ Call Wall 282（+1.9%，弱）（OI 2.1k） ｜ Put Wall 272（-1.7%，弱）（OI 1.1k）
量化解读： 存量 Call 重｜ATM IV 13.4%｜历史 Rank 16%（近端代理）｜IV/RV 0.59×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 26,078 股

📆 12-08 Forward Structure
存量OI: C 12.0k / P 10.9k，今日变化ΔOI: C +0.8k / P +2.1k，平值价格ATM: C $1.66 / P $1.92 ｜ ATM IV 14.1%，净 delta 敞口 -42k shares
Top ΔOI: P 278 +432 ｜ C 277 +418 ｜ P 268 +409
仓位参考: Max Pain 274 ｜ Call Wall 285（+3.0%）（OI 2.0k） ｜ Put Wall 252.5（-8.7%）（OI 2.3k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 14.1%｜历史 Rank 16%（近端代理）｜IV/RV 0.62×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 42,477 股

📆 12-09 Forward Structure
存量OI: C 9.4k / P 6.1k，今日变化ΔOI: C +2.2k / P +2.6k，平值价格ATM: C $2.27 / P $2.52 ｜ ATM IV 17.3%，净 delta 敞口 -47k shares
Top ΔOI: C 286 +1,018 ｜ P 270 +583 ｜ P 267 +482
仓位参考: Max Pain 274 ｜ Call Wall 286（+3.4%）（OI 2.4k） ｜ Put Wall 270（-2.4%）（OI 1.5k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 17.3%｜历史 Rank 16%（近端代理）｜IV/RV 0.76×（近似）｜净 delta 敞口 负 47,333 股

📅 事件差分（观察，非因果）: 12-04（1D）ATM IV 19.7% vs 12-07 13.4%（差 +6.3pp）——覆盖 ISM 非制造业 PMI、Non Farm Payrolls、失业率、密歇根消费者信心 Consumer Sentiment Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-03/IWM_evening.json