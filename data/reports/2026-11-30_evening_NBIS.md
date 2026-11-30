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
🟡 **事件差分**: 12-04 ATM IV 133.3% vs 12-11 119.0%（差 +14.4pp）
   ⇒ 覆盖事件的期限隐含波动相对相邻期限偏高（观察，非因果）
🟡 **近现价集中开仓**: 12-04 93C ΔOI +5,221（距现价 -2.4%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## NBIS

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
NBIS: 今开 89.34 → 收盘 95.33（+6.7%） ｜ 今日高 99.34 ｜ 低 89.08 ｜ 昨收 89.46 → 收盘 95.33（+6.6%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-07，窗口结束前不做对错判定）

Options: P/C成交量 0.59 | OI比 0.55 | ATM IV 133.3% | Skew 6.5pp | Term 0.80 | ExpMove ±11.1%（近端） | Rank 80%
量化视角： IV 历史高位（Rank 80%，期权偏贵）｜期限结构倒挂（Term 0.80，近月 IV 高于远月）｜保护溢价显著（Skew 6.5pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.55）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.59×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.55×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-04（4D）±11.1% ｜ 12-11（11D）±16.7% ｜ 12-18（18D）±20.5% ｜ 12-24（24D）±22.9%
   ⇒ IV–VIX Spread: +111.4pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 2,097,512 | GEX Change vs 上次快照 -329,887 | Flip: Primary Flip: 90.93（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 547 / LOW 102 / INVALID 169
结构观察区: Primary Flip 90.93（全链重定价，覆盖 100%）
最近结构参考: Flip 91（现价高于该位 4.8%）
量化视角： 正 Gamma（210万，无历史分位）｜正 Gamma 减弱（33万）｜现价位于 Flip 上方 4.84%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 90（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 91（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-04 93.0C — Vol 817 | 最新价 $6.55 | OI 356→5577 (ΔOI +5221张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5221张（+1466.6% vs前日OI），连续性待观察（方向未知）
12-04 160.0C — Vol 491 | 最新价 $0.02 | OI 599→2463 (ΔOI +1864张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1864张（+311.2% vs前日OI），连续性待观察（方向未知）
12-04 155.0C — Vol 224 | 最新价 $0.01 | OI 530→1775 (ΔOI +1245张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1245张（+234.9% vs前日OI），连续性待观察（方向未知）
12-04 100.0C — Vol 9,959 | 最新价 $3.40 | OI 3049→4169 (ΔOI +1120张) | ΔOI/Volume 11.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1120张（+36.7% vs前日OI），连续性待观察（方向未知）
12-04 110.0C — Vol 3,378 | 最新价 $1.04 | OI 1469→2572 (ΔOI +1103张) | ΔOI/Volume 32.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1103张（+75.1% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 10,553 张（Put 0 / Call 10,553），跨 1 个期限——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-04  C +16.2k / P +5.6k ｜ Activity HIGH ｜ 4D
12-11  C +0.9k / P +2.2k ｜ Activity HIGH ｜ 11D
12-18  C +0.4k / P +1.0k ｜ Activity MEDIUM △ ｜ 18D
12-24  C +0.5k / P -78 ｜ Activity HIGH ｜ 24D

📆 12-04 Forward Structure
存量OI: C 52.9k / P 29.0k，今日变化ΔOI: C +16.2k / P +5.6k，平值价格ATM: C $5.50 / P $5.10 ｜ ATM IV 133.3%，净 delta 敞口 527k shares
Top ΔOI: C 93 +5,221
仓位参考: Max Pain 90 ｜ Call Wall 93（-2.4%，弱）（OI 5.6k） ｜ Put Wall 90（-5.6%，弱）（OI 1.5k）
量化解读： 存量 Call 重｜ATM IV 133.3%｜历史 Rank 80%（近端代理）｜IV/RV 0.88×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 526,941 股

📆 12-11 Forward Structure
存量OI: C 14.0k / P 16.2k，今日变化ΔOI: C +0.9k / P +2.2k，平值价格ATM: C $8.15 / P $7.75 ｜ ATM IV 119.0%，净 delta 敞口 18k shares
仓位参考: Max Pain 100 ｜ Call Wall 100（+4.9%，弱）（OI 0.8k） ｜ Put Wall 100（+4.9%，弱）（OI 1.2k）
量化解读： 存量两侧均衡｜ATM IV 119.0%｜历史 Rank 80%（近端代理）｜IV/RV 0.78×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 18,376 股

12-18（MEDIUM △）Top ΔOI: 80P +413
12-18（MEDIUM △）仓位参考: Max Pain 135 ｜ Call Wall 100（+4.9%，弱）（OI 4.2k） ｜ Put Wall 90（-5.6%，弱）（OI 4.1k）

📆 12-24 Forward Structure
存量OI: C 8.8k / P 4.9k，今日变化ΔOI: C +0.5k / P -78，平值价格ATM: C $10.85 / P $11.01 ｜ ATM IV 112.5%，净 delta 敞口 14k shares
Top ΔOI: C 110 +128
仓位参考: Max Pain 110 ｜ Call Wall 100（+4.9%，弱）（OI 0.2k） ｜ Put Wall 100（+4.9%，弱）（OI 0.4k）
量化解读： 存量 Call 重｜ATM IV 112.5%｜历史 Rank 80%（近端代理）｜IV/RV 0.74×（近似）｜净 delta 敞口 正 14,419 股

📅 事件差分（观察，非因果）: 12-04（4D）ATM IV 133.3% vs 12-11 119.0%（差 +14.4pp）——覆盖 ISM 制造业 PMI、职位空缺(JOLTS) Job Openings 等
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-11-30/NBIS_evening.json