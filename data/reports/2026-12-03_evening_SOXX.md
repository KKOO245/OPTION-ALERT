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
🔴 **事件差分**: 12-04（1D）ATM IV 78.0% vs 12-11 53.6%（差 +24.4pp），覆盖 ISM 非制造业 PMI、Non Farm Payrolls、失业率、密歇根消费者信心 Consumer Sentiment Prel
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-18 140P ΔOI -3,331（距现价 -5.0%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SOXX

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SOXX: 今开 141.94 → 收盘 147.30（+3.8%） ｜ 今日高 148.45 ｜ 低 141.79 ｜ 昨收 141.16 → 收盘 147.30（+4.3%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-10，窗口结束前不做对错判定）

Options: P/C成交量 0.85 | OI比 2.08 | ATM IV 78.0% | Skew 19.8pp | Term 0.67 | ExpMove ±3.1%（近端） | Rank 96%
量化视角： IV 历史高位（Rank 96%，期权偏贵）｜期限结构倒挂（Term 0.67，近月 IV 高于远月）｜保护溢价显著（Skew 19.8pp，Put 明显贵于 Call）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.85×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 2.08×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 12-04（1D）±3.1% ｜ 12-11（8D）±7.4% ｜ 12-18（15D）±9.3% ｜ 12-24（21D）±11.9%
   ⇒ IV–VIX Spread: +59.5pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 26,735,315 | GEX Change vs 上次快照 7,202,842 | Flip: Primary Flip: 140.11（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 94%（带内） ｜ IV 有效性: VALID 550 / LOW 310 / INVALID 582
结构观察区: Primary Flip 140.11（全链重定价，覆盖 94%）
Call Wall 145（弱结构｜现价高于该位 1.6%）
最近结构参考: Call Wall 145（现价高于该位 1.6%）
量化视角： 正 Gamma（2674万，无历史分位）｜正 Gamma 增强（+720万）｜现价位于 Flip 上方 5.13%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 140（MaxPain，仅结算参考） / 145（Call Wall，弱结构）。
• Gamma 区域：切换参考 140（全链重定价，覆盖 94%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-04  C +35 / P +0.6k ｜ Activity MEDIUM △ ｜ 1D
12-11  C -46 / P +1.1k ｜ Activity HIGH ｜ 8D
12-18  C -5.2k / P -12.0k ｜ Activity HIGH ｜ 15D
12-24  C +0.6k / P +0.9k ｜ Activity HIGH ｜ 21D

📆 12-04 Forward Structure
存量OI: C 27.2k / P 56.5k，今日变化ΔOI: C +35 / P +0.6k，平值价格ATM: C $1.81 / P $2.75 ｜ ATM IV 78.0%，净 delta 敞口 63k shares
Top ΔOI: P 136 +2,995
仓位参考: Max Pain 140 ｜ Call Wall 140（-5.0%，弱）（OI 2.4k） ｜ Put Wall 140（-5.0%，弱）（OI 2.4k）
量化解读： 存量 Put 重｜ATM IV 78.0%｜历史 Rank 96%（近端代理）｜IV/RV 0.95×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 62,724 股

📆 12-11 Forward Structure
存量OI: C 13.6k / P 31.2k，今日变化ΔOI: C -46 / P +1.1k，平值价格ATM: C $4.70 / P $6.15 ｜ ATM IV 53.6%，净 delta 敞口 -29k shares
Top ΔOI: P 137 +507 ｜ P 140 +383 ｜ P 135 +322
仓位参考: Max Pain 137 ｜ Call Wall 155（+5.2%，弱）（OI 1.5k） ｜ Put Wall 140（-5.0%，弱）（OI 2.0k）
量化解读： 存量 Put 重｜ATM IV 53.6%｜历史 Rank 96%（近端代理）｜IV/RV 0.65×（近似）｜净 delta 敞口 负 29,206 股

📆 12-18 Forward Structure
存量OI: C 306.7k / P 200.0k，今日变化ΔOI: C -5.2k / P -12.0k，平值价格ATM: C $6.91 / P $6.80 ｜ ATM IV 56.8%，净 delta 敞口 109k shares
Top ΔOI: C 155 -3,667 ｜ P 120 -3,463 ｜ P 140 -3,331
仓位参考: Max Pain 145 ｜ Call Wall 145（-1.6%，弱）（OI 58.9k） ｜ Put Wall 150（+1.8%，弱）（OI 13.5k）
量化解读： 存量 Call 重｜ATM IV 56.8%｜历史 Rank 96%（近端代理）｜IV/RV 0.69×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 108,658 股

📆 12-24 Forward Structure
存量OI: C 17.1k / P 14.9k，今日变化ΔOI: C +0.6k / P +0.9k，平值价格ATM: C $7.50 / P $10.08 ｜ ATM IV 53.8%，净 delta 敞口 -5k shares
Top ΔOI: C 155 +503 ｜ P 135 +402 ｜ P 142 +250
仓位参考: Max Pain 131
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 53.8%｜历史 Rank 96%（近端代理）｜IV/RV 0.65×（近似）｜净 delta 敞口 负 5,326 股

📅 事件差分（观察，非因果）: 12-04（1D）ATM IV 78.0% vs 12-11 53.6%（差 +24.4pp）——覆盖 ISM 非制造业 PMI、Non Farm Payrolls、失业率、密歇根消费者信心 Consumer Sentiment Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location near_call_concentration | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-03/SOXX_evening.json