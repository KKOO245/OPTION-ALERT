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
🟡 **近现价集中开仓**: 12-04 40C ΔOI -1,908（距现价 -0.6%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SLV

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SLV: 今开 39.99 → 收盘 40.25（+0.7%） ｜ 今日高 40.54 ｜ 低 39.71 ｜ 昨收 39.02 → 收盘 40.25（+3.2%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-09，窗口结束前不做对错判定）

Options: P/C成交量 0.41 | OI比 0.59 | ATM IV 70.4% | Skew -22.6pp | Term 0.65 | ExpMove ±0.0%（近端） | Rank 94%
量化视角： IV 历史高位（Rank 94%，期权偏贵）｜期限结构倒挂（Term 0.65，近月 IV 高于远月）｜Put 保护异常便宜（Skew -22.6pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.59）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.41×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.59×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-04（2D）±0.0% ｜ 12-07（5D）±4.2% ｜ 12-09（7D）±5.4% ｜ 12-11（9D）±0.0%
   ⇒ IV–VIX Spread: +52.0pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 55,328,928 | GEX Change vs 上次快照 -5,853,873 | Flip: Primary Flip: 37.93（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 94%（带内） ｜ IV 有效性: VALID 748 / LOW 247 / INVALID 773
结构观察区: Primary Flip 37.93（全链重定价，覆盖 94%）
Put Wall 40（弱结构｜现价高于该位 0.6%）
最近结构参考: Put Wall 40（现价高于该位 0.6%）
量化视角： 正 Gamma（5533万，无历史分位）｜正 Gamma 减弱（585万）｜现价位于 Flip 上方 6.13%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 40（Put Wall，弱结构） / 38（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 38（全链重定价，覆盖 94%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-04  C +37 / P +2.9k ｜ Activity HIGH ｜ 2D
12-07  C +1.1k / P +2.1k ｜ Activity HIGH ｜ 5D
12-09  C +0.7k / P +0.5k ｜ Activity HIGH ｜ 7D
12-11  C +5.0k / P +3.8k ｜ Activity HIGH ｜ 9D

📆 12-04 Forward Structure
存量OI: C 140.4k / P 40.0k，今日变化ΔOI: C +37 / P +2.9k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 0.0%，净 delta 敞口 -41k shares
Top ΔOI: C 40 -1,908 ｜ P 37 +819 ｜ C 41 +750
仓位参考: Max Pain 40 ｜ Call Wall 40（-0.6%，弱）（OI 11.7k） ｜ Put Wall 40（-0.6%，弱）（OI 4.5k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜净 delta 敞口 负 40,821 股

📆 12-07 Forward Structure
存量OI: C 9.3k / P 5.9k，今日变化ΔOI: C +1.1k / P +2.1k，平值价格ATM: C $1.00 / P $0.69 ｜ ATM IV 42.8%，净 delta 敞口 28k shares
Top ΔOI: C 41 +524 ｜ P 37 +391
仓位参考: Max Pain 36 ｜ Call Wall 42（+4.3%，弱）（OI 2.3k） ｜ Put Wall 37.5（-6.8%，弱）（OI 1.0k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 42.8%｜历史 Rank 94%（近端代理）｜IV/RV 0.84×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 28,494 股

📆 12-09 Forward Structure
存量OI: C 4.9k / P 2.6k，今日变化ΔOI: C +0.7k / P +0.5k，平值价格ATM: C $1.23 / P $0.94 ｜ ATM IV 47.9%，净 delta 敞口 18k shares
Top ΔOI: C 41 +536 ｜ C 41 -193 ｜ C 40 +140
仓位参考: Max Pain 37 ｜ Call Wall 44（+9.3%，弱）（OI 0.7k） ｜ Put Wall 36.5（-9.3%，弱）（OI 0.3k）
量化解读： 存量 Call 重｜ATM IV 47.9%｜历史 Rank 94%（近端代理）｜IV/RV 0.94×（近似）｜净 delta 敞口 正 17,579 股

📆 12-11 Forward Structure
存量OI: C 81.7k / P 34.6k，今日变化ΔOI: C +5.0k / P +3.8k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 0.0%，净 delta 敞口 163k shares
Top ΔOI: C 42 +2,281 ｜ C 40 +1,634
仓位参考: Max Pain 40 ｜ Call Wall 42（+4.3%，弱）（OI 8.8k） ｜ Put Wall 40（-0.6%）（OI 10.7k）
量化解读： 存量 Call 重｜净 delta 敞口 正 162,801 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime RANGE | Location near_put_concentration | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-02/SLV_evening.json