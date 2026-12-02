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
🟡 **事件差分**: 12-04 ATM IV 107.5% vs 12-11 94.7%（差 +12.8pp）
   ⇒ 覆盖事件的期限隐含波动相对相邻期限偏高（观察，非因果）
🟡 **近现价集中开仓**: 12-11 86C ΔOI +3,674（距现价 +2.4%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## MSTR

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
MSTR: 今开 83.63 → 收盘 83.97（+0.4%） ｜ 今日高 86.36 ｜ 低 82.76 ｜ 昨收 85.39 → 收盘 83.97（-1.7%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-09，窗口结束前不做对错判定）

Options: P/C成交量 0.60 | OI比 0.60 | ATM IV 107.5% | Skew 8.7pp | Term 0.79 | ExpMove ±6.3%（近端） | Rank 84%
量化视角： IV 历史高位（Rank 84%，期权偏贵）｜期限结构倒挂（Term 0.79，近月 IV 高于远月）｜保护溢价显著（Skew 8.7pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.60）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.60×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.60×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-04（2D）±6.3% ｜ 12-11（9D）±11.7% ｜ 12-18（16D）±15.5% ｜ 12-24（22D）±17.2%
   ⇒ IV–VIX Spread: +89.1pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 65,777,355 | GEX Change vs 上次快照 -8,312,426 | Flip: Primary Flip: 77.36（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 474 / LOW 210 / INVALID 260
结构观察区: Primary Flip 77.36（全链重定价，覆盖 100%）
Call Wall 85（弱结构｜现价低于该位 1.2%）
最近结构参考: Call Wall 85（现价低于该位 1.2%）
量化视角： 正 Gamma（6578万，无历史分位）｜正 Gamma 减弱（831万）｜现价位于 Flip 上方 8.54%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 82（MaxPain，仅结算参考）；上方 85（Call Wall，弱结构）。
• Gamma 区域：切换参考 77（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-04  C +16.5k / P +17.4k ｜ Activity HIGH ｜ 2D
12-11  C +9.2k / P +13.4k ｜ Activity HIGH ｜ 9D
12-18  C +10.5k / P +1.5k ｜ Activity MEDIUM △ ｜ 16D
12-24  C +0.2k / P +2.3k ｜ Activity HIGH ｜ 22D

📆 12-04 Forward Structure
存量OI: C 300.0k / P 178.6k，今日变化ΔOI: C +16.5k / P +17.4k，平值价格ATM: C $2.69 / P $2.64 ｜ ATM IV 107.5%，净 delta 敞口 -8k shares
Top ΔOI: P 70 +4,627 ｜ C 75 +3,708 ｜ P 77 +3,517
仓位参考: Max Pain 82 ｜ Call Wall 90（+7.2%，弱）（OI 41.3k） ｜ Put Wall 77（-8.3%，弱）（OI 12.5k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 107.5%｜历史 Rank 84%（近端代理）｜IV/RV 1.35×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 8,109 股

📆 12-11 Forward Structure
存量OI: C 32.4k / P 75.1k，今日变化ΔOI: C +9.2k / P +13.4k，平值价格ATM: C $5.05 / P $4.81 ｜ ATM IV 94.7%，净 delta 敞口 128k shares
Top ΔOI: C 86 +3,674 ｜ P 85 +1,730
仓位参考: Max Pain 85 ｜ Call Wall 86（+2.4%，弱）（OI 3.9k） ｜ Put Wall 80（-4.7%，弱）（OI 4.0k）
量化解读： 存量 Put 重｜ATM IV 94.7%｜历史 Rank 84%（近端代理）｜IV/RV 1.19×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 127,667 股

12-18（MEDIUM △）Top ΔOI: 88C +8,061
12-18（MEDIUM △）仓位参考: Max Pain 100 ｜ Call Wall 85（+1.2%，弱）（OI 9.8k） ｜ Put Wall 77（-8.3%，弱）（OI 13.4k）

📆 12-24 Forward Structure
存量OI: C 9.6k / P 22.3k，今日变化ΔOI: C +0.2k / P +2.3k，平值价格ATM: C $6.90 / P $7.55 ｜ ATM IV 86.8%，净 delta 敞口 -23k shares
Top ΔOI: P 65 +520
仓位参考: Max Pain 105 ｜ Call Wall 90（+7.2%，弱）（OI 0.5k） ｜ Put Wall 90（+7.2%，弱）（OI 1.4k）
量化解读： 存量 Put 重｜ATM IV 86.8%｜历史 Rank 84%（近端代理）｜IV/RV 1.09×（近似）｜净 delta 敞口 负 23,297 股

📅 事件差分（观察，非因果）: 12-04（2D）ATM IV 107.5% vs 12-11 94.7%（差 +12.8pp）——覆盖 ISM 非制造业 PMI、Non Farm Payrolls、失业率、密歇根消费者信心 Consumer Sentiment Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime RANGE | Location near_call_concentration | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 3 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-02/MSTR_evening.json