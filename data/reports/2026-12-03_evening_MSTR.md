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
🔴 **事件差分**: 12-04（1D）ATM IV 169.2% vs 12-11 131.2%（差 +38.0pp），覆盖 ISM 非制造业 PMI、Non Farm Payrolls、失业率、密歇根消费者信心 Consumer Sentiment Prel
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-11 74P ΔOI +978（距现价 +4.3%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## MSTR

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
MSTR: 今开 73.14 → 收盘 70.96（-3.0%） ｜ 今日高 75.40 ｜ 低 69.32 ｜ 昨收 83.97 → 收盘 70.96（-15.5%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-10，窗口结束前不做对错判定）

Options: P/C成交量 0.56 | OI比 0.59 | ATM IV 169.2% | Skew 22.6pp | Term 0.66 | ExpMove ±7.1%（近端） | Rank 98%
量化视角： IV 历史高位（Rank 98%，期权偏贵）｜期限结构倒挂（Term 0.66，近月 IV 高于远月）｜保护溢价显著（Skew 22.6pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.59）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.56×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.59×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-04（1D）±7.1% ｜ 12-11（8D）±15.4% ｜ 12-18（15D）±19.7% ｜ 12-24（21D）±22.1%
   ⇒ IV–VIX Spread: +150.7pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -36,004,826 | GEX Change vs 上次快照 -5,733,780 | Flip: Primary Flip: 76.27（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 479 / LOW 192 / INVALID 273
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 76.27（全链重定价，覆盖 99%）
最近结构参考: Flip 76（现价低于该位 7.0%）
量化视角： 负 Gamma（3600万，无历史分位）｜负 Gamma 加深（573万）｜现价位于 Flip 下方 6.97%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 82（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 76（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-04  C +4.6k / P +0.7k ｜ Activity MEDIUM △ ｜ 1D
12-11  C +4.6k / P +8.3k ｜ Activity HIGH ｜ 8D
12-18  C -0.2k / P +21.9k ｜ Activity HIGH ｜ 15D
12-24  C +0.1k / P +3.1k ｜ Activity HIGH ｜ 21D

📆 12-04 Forward Structure
存量OI: C 304.6k / P 179.3k，今日变化ΔOI: C +4.6k / P +0.7k，平值价格ATM: C $2.50 / P $2.54 ｜ ATM IV 169.2%，净 delta 敞口 -77k shares
Top ΔOI: P 75 -1,101
仓位参考: Max Pain 82 ｜ Put Wall 70（-1.4%，弱）（OI 16.9k）
量化解读： 存量 Call 重｜ATM IV 169.2%｜历史 Rank 98%（近端代理）｜IV/RV 2.14×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 77,418 股

📆 12-11 Forward Structure
存量OI: C 37.0k / P 83.5k，今日变化ΔOI: C +4.6k / P +8.3k，平值价格ATM: C $5.55 / P $5.35 ｜ ATM IV 131.2%，净 delta 敞口 -315k shares
Top ΔOI: P 75 +1,968 ｜ P 79 +1,005 ｜ P 74 +978
仓位参考: Max Pain 85 ｜ Put Wall 65（-8.4%，弱）（OI 9.5k）
量化解读： 存量 Put 重｜ATM IV 131.2%｜历史 Rank 98%（近端代理）｜IV/RV 1.66×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 315,230 股

📆 12-18 Forward Structure
存量OI: C 277.2k / P 231.9k，今日变化ΔOI: C -0.2k / P +21.9k，平值价格ATM: C $7.00 / P $6.95 ｜ ATM IV 121.7%，净 delta 敞口 -383k shares
Top ΔOI: P 45 +13,049 ｜ P 65 +2,302 ｜ P 80 +1,375
仓位参考: Max Pain 100 ｜ Put Wall 70（-1.4%，弱）（OI 17.3k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 121.7%｜历史 Rank 98%（近端代理）｜IV/RV 1.54×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 382,925 股

📆 12-24 Forward Structure
存量OI: C 9.7k / P 25.4k，今日变化ΔOI: C +0.1k / P +3.1k，平值价格ATM: C $8.20 / P $7.45 ｜ ATM IV 118.9%，净 delta 敞口 -82k shares
Top ΔOI: P 60 +843 ｜ P 55 +679 ｜ P 65 +646
仓位参考: Max Pain 105 ｜ Put Wall 75（+5.7%，弱）（OI 1.4k）
量化解读： 存量 Put 重｜ATM IV 118.9%｜历史 Rank 98%（近端代理）｜IV/RV 1.50×（近似）｜净 delta 敞口 负 81,670 股

📅 事件差分（观察，非因果）: 12-04（1D）ATM IV 169.2% vs 12-11 131.2%（差 +38.0pp）——覆盖 ISM 非制造业 PMI、Non Farm Payrolls、失业率、密歇根消费者信心 Consumer Sentiment Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime RANGE | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-03/MSTR_evening.json