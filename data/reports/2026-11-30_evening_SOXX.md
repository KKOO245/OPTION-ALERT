# 期权晚报 2026-11-30（快照 16:40 ET）

📊 市场环境

SPY $732.92 ｜ QQQ $658.15
VIX 21.96 ↓7.8%（5D -17.5%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 29.1（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据来源：全部更新自 2026-11-30

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周二 12-01 10:00　【高】ISM 制造业 PMI　预测 55 ｜ 实际 待公布 ｜ 前值 55.5
- 周二 12-01 10:00　【高】职位空缺(JOLTS) Job Openings　预测 7.45 ｜ 实际 待公布 ｜ 前值 7.523
- 周四 12-03 10:00　【高】ISM 非制造业 PMI　预测 54.5 ｜ 实际 待公布 ｜ 前值 54.5
- 周五 12-04 08:30　【高】Non Farm Payrolls　预测 90 ｜ 实际 待公布 ｜ 前值 165
- 周五 12-04 08:30　【高】失业率　预测 4.1 ｜ 实际 待公布 ｜ 前值 4.1
- 周五 12-04 10:00　【高】密歇根消费者信心 Consumer Sentiment Prel　预测 53 ｜ 实际 待公布 ｜ 前值 51

🔍 重点速览
🟡 **近现价集中开仓**: 12-04 140C ΔOI +1,209（距现价 +1.5%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SOXX

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SOXX: 今开 137.15 → 收盘 137.91（+0.6%） ｜ 今日高 139.99 ｜ 低 136.26 ｜ 昨收 134.07 → 收盘 137.91（+2.9%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-07，窗口结束前不做对错判定）

Options: P/C成交量 0.64 | OI比 2.23 | ATM IV 71.9% | Skew 9.2pp | Term 0.69 | ExpMove ±5.3%（近端） | Rank 94%
量化视角： IV 历史高位（Rank 94%，期权偏贵）｜期限结构倒挂（Term 0.69，近月 IV 高于远月）｜保护溢价显著（Skew 9.2pp，Put 明显贵于 Call）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.64×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 2.23×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 12-04（4D）±5.3% ｜ 12-11（11D）±9.1% ｜ 12-18（18D）±10.5% ｜ 12-24（24D）±16.0%
   ⇒ IV–VIX Spread: +49.9pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -1,227,086 | GEX Change vs 上次快照 4,594,473 | Flip: Primary Flip: 138.30（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 96%（带内） ｜ IV 有效性: VALID 559 / LOW 252 / INVALID 613
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 138.30（全链重定价，覆盖 96%）
最近结构参考: Flip 138（现价低于该位 0.3%）
量化视角： 负 Gamma（123万，无历史分位）｜负 Gamma 缓解（+459万）｜现价位于 Flip 下方 0.28%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 140（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 138（全链重定价，覆盖 96%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-04 130.0C — Vol 247 | 最新价 $10.24 | OI 585→4555 (ΔOI +3970张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3970张（+678.6% vs前日OI），连续性待观察（方向未知）
12-31 140.0C — Vol 537 | 最新价 $8.15 | OI 158→2642 (ΔOI +2484张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2484张（+1572.2% vs前日OI），连续性待观察（方向未知）
12-04 140.0C — Vol 644 | 最新价 $3.60 | OI 815→2024 (ΔOI +1209张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1209张（+148.3% vs前日OI），连续性待观察（方向未知）
12-18 105.0P — Vol 132 | 最新价 $0.60 | OI 6818→8025 (ΔOI +1207张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增1207张（+17.7% vs前日OI），值得跟踪（方向未知）
12-04 145.0C — Vol 518 | 最新价 $1.25 | OI 1321→2393 (ΔOI +1072张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1072张（+81.2% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 9,942 张（Put 1,207 / Call 8,735），跨 3 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-04  C +6.7k / P +2.8k ｜ Activity HIGH ｜ 4D
12-11  C +0.9k / P +2.0k ｜ Activity HIGH ｜ 11D
12-18  C +98 / P +0.7k ｜ Activity MEDIUM △ ｜ 18D
12-24  C +0.3k / P +77 ｜ Activity MEDIUM △ ｜ 24D

📆 12-04 Forward Structure
存量OI: C 25.2k / P 56.2k，今日变化ΔOI: C +6.7k / P +2.8k，平值价格ATM: C $3.50 / P $3.83 ｜ ATM IV 71.9%，净 delta 敞口 358k shares
Top ΔOI: C 130 +3,970 ｜ C 140 +1,209 ｜ C 145 +1,072
仓位参考: Max Pain 140 ｜ Call Wall 130（-5.7%）（OI 4.6k） ｜ Put Wall 130（-5.7%，弱）（OI 11.5k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 71.9%｜历史 Rank 94%（近端代理）｜IV/RV 0.85×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 357,716 股

📆 12-11 Forward Structure
存量OI: C 10.0k / P 16.8k，今日变化ΔOI: C +0.9k / P +2.0k，平值价格ATM: C $6.60 / P $5.90 ｜ ATM IV 65.0%，净 delta 敞口 138 shares
Top ΔOI: P 124 +946 ｜ P 120 +563 ｜ C 150 +361
仓位参考: Max Pain 135 ｜ Call Wall 135（-2.1%）（OI 2.8k）
量化解读： 存量 Put 重｜ATM IV 65.0%｜历史 Rank 94%（近端代理）｜IV/RV 0.77×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 138 股

12-18（MEDIUM △）Top ΔOI: 125P -1,716 ｜ 105P +1,207
12-18（MEDIUM △）仓位参考: Max Pain 150 ｜ Put Wall 140（+1.5%，弱）（OI 10.9k）

12-24（MEDIUM △）Top ΔOI: 145C +169 ｜ 125P +29
12-24（MEDIUM △）仓位参考: Max Pain 131 ｜ Call Wall 131（-5.0%）（OI 10.0k）

📅 事件差分（观察，非因果）: 12-04（4D）ATM IV 71.9% vs 12-11 65.0%（差 +6.9pp）——覆盖 ISM 制造业 PMI、职位空缺(JOLTS) Job Openings 等
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-11-30/SOXX_evening.json