# 期权晚报 2026-12-02（快照 16:40 ET）

📊 市场环境

SPY $738.86 ｜ QQQ $666.26
VIX 18.38 ↓4.6%（5D -35.0%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 32.4（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据来源：全部更新自 2026-12-02

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周四 12-03 10:00　【高】ISM 非制造业 PMI　预测 54.5 ｜ 实际 待公布 ｜ 前值 54.5
- 周五 12-04 08:30　【高】Non Farm Payrolls　预测 90 ｜ 实际 待公布 ｜ 前值 165
- 周五 12-04 08:30　【高】失业率　预测 4.1 ｜ 实际 待公布 ｜ 前值 4.1
- 周五 12-04 10:00　【高】密歇根消费者信心 Consumer Sentiment Prel　预测 53 ｜ 实际 待公布 ｜ 前值 51

🔍 重点速览
🔴 **事件差分**: 12-04（2D）ATM IV 125.4% vs 12-11 107.7%（差 +17.7pp），覆盖 ISM 非制造业 PMI、Non Farm Payrolls、失业率、密歇根消费者信心 Consumer Sentiment Prel
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-04 90C ΔOI +2,813（距现价 -0.1%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SNDK

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SNDK: 今开 89.00 → 收盘 90.07（+1.2%） ｜ 今日高 92.77 ｜ 低 86.01 ｜ 昨收 93.87 → 收盘 90.07（-4.0%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-09，窗口结束前不做对错判定）

Options: P/C成交量 0.37 | OI比 0.52 | ATM IV 125.4% | Skew 0.3pp | Term 0.76 | ExpMove ±7.4%（近端） | Rank 78%
量化视角： IV 历史高位（Rank 78%，期权偏贵）｜期限结构倒挂（Term 0.76，近月 IV 高于远月）｜保护溢价薄（Skew 0.3pp）｜存量 Call 偏重（OI比 0.52）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.37×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.52×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-04（2D）±7.4% ｜ 12-11（9D）±13.6% ｜ 12-18（16D）±17.5% ｜ 12-24（22D）±19.2%
   ⇒ IV–VIX Spread: +107.1pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 10,073,070 | GEX Change vs 上次快照 2,815,556 | Flip: Primary Flip: 87.39（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 973 / LOW 728 / INVALID 769
结构观察区: Primary Flip 87.39（全链重定价，覆盖 99%）
最近结构参考: Flip 87（现价高于该位 3.1%）
量化视角： 正 Gamma（1007万，无历史分位）｜正 Gamma 增强（+282万）｜现价位于 Flip 上方 3.06%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 90（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 87（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-04  C +22.7k / P +10.0k ｜ Activity HIGH ｜ 2D
12-11  C +14.8k / P +3.6k ｜ Activity HIGH ｜ 9D
12-18  C +2.9k / P -3.3k ｜ Activity MEDIUM △ ｜ 16D
12-24  C +2.1k / P +0.8k ｜ Activity HIGH ｜ 22D

📆 12-04 Forward Structure
存量OI: C 229.0k / P 119.5k，今日变化ΔOI: C +22.7k / P +10.0k，平值价格ATM: C $3.33 / P $3.34 ｜ ATM IV 125.4%，净 delta 敞口 183k shares
Top ΔOI: C 100 +7,494 ｜ C 90 +2,813 ｜ C 95 +2,229
仓位参考: Max Pain 90 ｜ Call Wall 90（-0.1%，弱）（OI 10.6k） ｜ Put Wall 90（-0.1%，弱）（OI 6.2k）
量化解读： 存量 Call 重｜ATM IV 125.4%｜历史 Rank 78%（近端代理）｜IV/RV 0.16×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 183,046 股

📆 12-11 Forward Structure
存量OI: C 97.1k / P 54.9k，今日变化ΔOI: C +14.8k / P +3.6k，平值价格ATM: C $6.17 / P $6.05 ｜ ATM IV 107.7%，净 delta 敞口 336k shares
Top ΔOI: C 110 +5,400 ｜ C 100 +2,942 ｜ C 90 +1,414
仓位参考: Max Pain 95 ｜ Call Wall 90（-0.1%，弱）（OI 2.9k）
量化解读： 存量 Call 重｜ATM IV 107.7%｜历史 Rank 78%（近端代理）｜IV/RV 0.13×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 335,661 股

12-18（MEDIUM △）Top ΔOI: 110C +3,662 ｜ 87P -1,436
12-18（MEDIUM △）仓位参考: Max Pain 102 ｜ Call Wall 90（-0.1%，弱）（OI 6.3k） ｜ Put Wall 87.5（-2.9%，弱）（OI 23.1k）

📆 12-24 Forward Structure
存量OI: C 36.7k / P 29.8k，今日变化ΔOI: C +2.1k / P +0.8k，平值价格ATM: C $9.00 / P $8.30 ｜ ATM IV 98.3%，净 delta 敞口 21k shares
Top ΔOI: C 135 +770 ｜ C 110 +290 ｜ P 103 +251
仓位参考: Max Pain 104 ｜ Put Wall 87.5（-2.9%，弱）（OI 1.7k）
量化解读： 存量 Call 重｜ATM IV 98.3%｜历史 Rank 78%（近端代理）｜IV/RV 0.12×（近似）｜净 delta 敞口 正 20,672 股

📅 事件差分（观察，非因果）: 12-04（2D）ATM IV 125.4% vs 12-11 107.7%（差 +17.7pp）——覆盖 ISM 非制造业 PMI、Non Farm Payrolls、失业率、密歇根消费者信心 Consumer Sentiment Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 3 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-02/SNDK_evening.json