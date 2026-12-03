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
🟡 **事件差分**: 12-04 ATM IV 107.9% vs 12-11 93.6%（差 +14.2pp）
   ⇒ 覆盖事件的期限隐含波动相对相邻期限偏高（观察，非因果）
🟡 **近现价集中开仓**: 12-04 225C ΔOI +642（距现价 -1.0%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## BE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
BE: 今开 231.74 → 收盘 227.18（-2.0%） ｜ 今日高 234.14 ｜ 低 224.21 ｜ 昨收 225.79 → 收盘 227.18（+0.6%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.50 | OI比 0.97 | ATM IV 107.9% | Skew 1.8pp | Term 0.81 | ExpMove ±4.6%（近端） | Rank 65%
量化视角： IV 中性（Rank 65%）｜期限结构倒挂（Term 0.81，近月 IV 高于远月）｜保护溢价薄（Skew 1.8pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.50×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.97×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-04（1D）±4.6% ｜ 12-11（8D）±11.2% ｜ 12-18（15D）±15.0% ｜ 12-24（21D）±17.2%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 8,540,400 | GEX Change vs 上次快照 688,078 | Flip: Primary Flip: 209.62（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 582 / LOW 174 / INVALID 266
结构观察区: Primary Flip 209.62（全链重定价，覆盖 99%）
最近结构参考: Flip 210（现价高于该位 8.4%）
量化视角： 正 Gamma（854万，无历史分位）｜正 Gamma 增强（+69万）｜现价位于 Flip 上方 8.38%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 200（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 210（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-04  C +2.7k / P +3.2k ｜ Activity HIGH ｜ 1D
12-11  C +1.0k / P +1.0k ｜ Activity HIGH ｜ 8D
12-18  C +0.6k / P +4.1k ｜ Activity HIGH ｜ 15D
12-24  C +89 / P +0.2k ｜ Activity MEDIUM △ ｜ 21D

📆 12-04 Forward Structure
存量OI: C 52.7k / P 51.3k，今日变化ΔOI: C +2.7k / P +3.2k，平值价格ATM: C $5.15 / P $5.30 ｜ ATM IV 107.9%，净 delta 敞口 -34k shares
Top ΔOI: C 250 +872 ｜ P 210 +763 ｜ C 225 +642
仓位参考: Max Pain 200 ｜ Call Wall 230（+1.2%，弱）（OI 2.9k） ｜ Put Wall 210（-7.6%，弱）（OI 1.8k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 107.9%｜历史 Rank 65%（近端代理）｜IV/RV 0.77×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 34,150 股

📆 12-11 Forward Structure
存量OI: C 16.1k / P 13.7k，今日变化ΔOI: C +1.0k / P +1.0k，平值价格ATM: C $12.68 / P $12.85 ｜ ATM IV 93.6%，净 delta 敞口 -8k shares
Top ΔOI: C 250 +131 ｜ C 240 +124
仓位参考: Max Pain 195 ｜ Call Wall 230（+1.2%，弱）（OI 0.9k） ｜ Put Wall 225（-1.0%，弱）（OI 0.7k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 93.6%｜历史 Rank 65%（近端代理）｜IV/RV 0.67×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 8,265 股

📆 12-18 Forward Structure
存量OI: C 74.3k / P 88.7k，今日变化ΔOI: C +0.6k / P +4.1k，平值价格ATM: C $17.05 / P $16.95 ｜ ATM IV 92.2%，净 delta 敞口 -62k shares
Top ΔOI: P 175 +2,995 ｜ P 200 +878 ｜ P 270 +206
仓位参考: Max Pain 200 ｜ Call Wall 230（+1.2%，弱）（OI 4.5k） ｜ Put Wall 210（-7.6%，弱）（OI 4.4k）
量化解读： 存量 Put 重｜ATM IV 92.2%｜历史 Rank 65%（近端代理）｜IV/RV 0.66×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 61,556 股

12-24（MEDIUM △）Top ΔOI: 210P +72 ｜ 235C +53
12-24（MEDIUM △）仓位参考: Max Pain 180 ｜ Call Wall 220（-3.2%，弱）（OI 0.4k）

📅 事件差分（观察，非因果）: 12-04（1D）ATM IV 107.9% vs 12-11 93.6%（差 +14.2pp）——覆盖 ISM 非制造业 PMI、Non Farm Payrolls、失业率、密歇根消费者信心 Consumer Sentiment Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-03/BE_evening.json