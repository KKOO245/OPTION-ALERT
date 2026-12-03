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
🔴 **事件差分**: 12-04（1D）ATM IV 84.7% vs 12-07 57.0%（差 +27.6pp），覆盖 ISM 非制造业 PMI、Non Farm Payrolls、失业率、密歇根消费者信心 Consumer Sentiment Prel
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-09 155C ΔOI +1,017（距现价 +2.9%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## NVDA

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
NVDA: 今开 146.12 → 收盘 150.57（+3.0%） ｜ 今日高 152.33 ｜ 低 146.10 ｜ 昨收 151.72 → 收盘 150.57（-0.8%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-10，窗口结束前不做对错判定）

Options: P/C成交量 0.54 | OI比 0.59 | ATM IV 83.8% | Skew -0.6pp | Term 0.72 | ExpMove ±0.0%（近端） | Rank 92%
量化视角： IV 历史高位（Rank 92%，期权偏贵）｜期限结构倒挂（Term 0.72，近月 IV 高于远月）｜Put 保护异常便宜（Skew -0.6pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.59）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.54×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.59×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-04（1D）±0.0% ｜ 12-07（4D）±4.8% ｜ 12-09（6D）±6.3% ｜ 12-11（8D）±0.3%
   ⇒ IV–VIX Spread: +65.3pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 120,589,751 | GEX Change vs 上次快照 39,789,900 | Flip: Primary Flip: 146.06（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 1101 / LOW 280 / INVALID 959
结构观察区: Primary Flip 146.06（全链重定价，覆盖 99%）
最近结构参考: Flip 146（现价高于该位 3.1%）
量化视角： 正 Gamma（1.21亿，无历史分位）｜正 Gamma 增强（+3979万）｜现价位于 Flip 上方 3.09%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 150（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 146（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-04  C +183.8k / P +58.5k ｜ Activity HIGH ｜ 1D
12-07  C +17.9k / P +19.8k ｜ Activity HIGH ｜ 4D
12-09  C +6.6k / P +9.2k ｜ Activity HIGH ｜ 6D
12-11  C +21.8k / P +22.9k ｜ Activity HIGH ｜ 8D

📆 12-04 Forward Structure
存量OI: C 764.7k / P 454.0k，今日变化ΔOI: C +183.8k / P +58.5k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 84.7%，净 delta 敞口 233k shares
Top ΔOI: C 220 +64,630
仓位参考: Max Pain 150 ｜ Call Wall 160（+6.3%，弱）（OI 66.6k） ｜ Put Wall 150（-0.4%，弱）（OI 24.4k）
量化解读： 存量 Call 重｜ATM IV 84.7%｜历史 Rank 92%（近端代理）｜IV/RV 0.69×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 232,861 股

📆 12-07 Forward Structure
存量OI: C 79.1k / P 51.7k，今日变化ΔOI: C +17.9k / P +19.8k，平值价格ATM: C $3.95 / P $3.20 ｜ ATM IV 57.0%，净 delta 敞口 106k shares
Top ΔOI: P 130 +6,354 ｜ C 160 +4,775
仓位参考: Max Pain 150 ｜ Call Wall 160（+6.3%，弱）（OI 11.6k） ｜ Put Wall 140（-7.0%，弱）（OI 4.2k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 57.0%｜历史 Rank 92%（近端代理）｜IV/RV 0.46×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 106,478 股

📆 12-09 Forward Structure
存量OI: C 36.1k / P 20.1k，今日变化ΔOI: C +6.6k / P +9.2k，平值价格ATM: C $5.15 / P $4.34 ｜ ATM IV 61.3%，净 delta 敞口 17k shares
Top ΔOI: P 130 +2,026 ｜ C 160 +1,092 ｜ C 155 +1,017
仓位参考: Max Pain 152 ｜ Call Wall 155（+2.9%）（OI 6.6k） ｜ Put Wall 152.5（+1.3%，弱）（OI 1.5k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 61.3%｜历史 Rank 92%（近端代理）｜IV/RV 0.50×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 17,377 股

📆 12-11 Forward Structure
存量OI: C 209.8k / P 148.8k，今日变化ΔOI: C +21.8k / P +22.9k，平值价格ATM: C $0.00 / P $0.53 ｜ ATM IV 79.8%，净 delta 敞口 233k shares
仓位参考: Max Pain 155 ｜ Call Wall 160（+6.3%，弱）（OI 11.3k） ｜ Put Wall 150（-0.4%，弱）（OI 6.5k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 79.8%｜历史 Rank 92%（近端代理）｜IV/RV 0.65×（近似）｜净 delta 敞口 正 232,537 股

📅 事件差分（观察，非因果）: 12-04（1D）ATM IV 84.7% vs 12-07 57.0%（差 +27.6pp）——覆盖 ISM 非制造业 PMI、Non Farm Payrolls、失业率、密歇根消费者信心 Consumer Sentiment Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-03/NVDA_evening.json