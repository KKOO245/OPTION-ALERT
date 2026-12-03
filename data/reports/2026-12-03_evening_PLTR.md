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
🟡 **近现价集中开仓**: 12-04 180P ΔOI +2,700（距现价 -1.0%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## PLTR

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
PLTR: 今开 183.70 → 收盘 181.77（-1.0%） ｜ 今日高 184.89 ｜ 低 180.93 ｜ 昨收 183.84 → 收盘 181.77（-1.1%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.72 | OI比 0.74 | ATM IV 58.6% | Skew 4.1pp | Term 0.82 | ExpMove ±2.5%（近端） | Rank 61%
量化视角： IV 中性（Rank 61%）｜期限结构倒挂（Term 0.82，近月 IV 高于远月）｜保护溢价中性（Skew 4.1pp）｜存量 Call 偏重（OI比 0.74）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.72×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.74×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-04（1D）±2.5% ｜ 12-11（8D）±6.1% ｜ 12-18（15D）±8.1% ｜ 12-24（21D）±9.3%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 72,365,746 | GEX Change vs 上次快照 -221,871 | Flip: Primary Flip: 164.52（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 98%（带内） ｜ IV 有效性: VALID 414 / LOW 207 / INVALID 293
结构观察区: Primary Flip 164.52（全链重定价，覆盖 98%）
Call Wall 190（弱结构｜现价低于该位 4.3%）
最近结构参考: Call Wall 190（现价低于该位 4.3%）
量化视角： 正 Gamma（7237万，无历史分位）｜正 Gamma 减弱（22万）｜现价位于 Flip 上方 10.49%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 170（MaxPain，仅结算参考）；上方 190（Call Wall，弱结构）。
• Gamma 区域：切换参考 165（全链重定价，覆盖 98%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-04  C +4.0k / P +5.3k ｜ Activity HIGH ｜ 1D
12-11  C +8.8k / P +2.6k ｜ Activity HIGH ｜ 8D
12-18  C +2.1k / P +0.5k ｜ Activity MEDIUM △ ｜ 15D
12-24  C +1.3k / P +30 ｜ Activity MEDIUM △ ｜ 21D

📆 12-04 Forward Structure
存量OI: C 115.7k / P 86.1k，今日变化ΔOI: C +4.0k / P +5.3k，平值价格ATM: C $1.90 / P $2.64 ｜ ATM IV 58.6%，净 delta 敞口 -252k shares
Top ΔOI: P 180 +2,700 ｜ C 200 +1,129 ｜ C 190 +972
仓位参考: Max Pain 170 ｜ Call Wall 170（-6.5%，弱）（OI 15.1k） ｜ Put Wall 170（-6.5%，弱）（OI 6.4k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 58.6%｜历史 Rank 61%（近端代理）｜IV/RV 0.96×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 252,149 股

📆 12-11 Forward Structure
存量OI: C 35.0k / P 30.0k，今日变化ΔOI: C +8.8k / P +2.6k，平值价格ATM: C $5.24 / P $5.85 ｜ ATM IV 51.2%，净 delta 敞口 154k shares
Top ΔOI: C 190 +3,337 ｜ C 195 +2,462 ｜ P 172 +936
仓位参考: Max Pain 170 ｜ Call Wall 190（+4.5%，弱）（OI 5.8k） ｜ Put Wall 170（-6.5%，弱）（OI 3.2k）
量化解读： 存量两侧均衡｜ATM IV 51.2%｜历史 Rank 61%（近端代理）｜IV/RV 0.84×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 154,078 股

12-18（MEDIUM △）Top ΔOI: 190C +1,575
12-18（MEDIUM △）仓位参考: Max Pain 140 ｜ Call Wall 185（+1.8%，弱）（OI 16.6k） ｜ Put Wall 170（-6.5%，弱）（OI 6.1k）

12-24（MEDIUM △）Top ΔOI: 185C +233
12-24（MEDIUM △）仓位参考: Max Pain 165 ｜ Call Wall 190（+4.5%，弱）（OI 1.3k） ｜ Put Wall 165（-9.2%，弱）（OI 0.4k）

📅 事件差分（观察，非因果）: 12-04（1D）ATM IV 58.6% vs 12-11 51.2%（差 +7.4pp）——覆盖 ISM 非制造业 PMI、Non Farm Payrolls、失业率、密歇根消费者信心 Consumer Sentiment Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-03/PLTR_evening.json