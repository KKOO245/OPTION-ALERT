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
🔴 **事件差分**: 12-04（4D）ATM IV 122.6% vs 12-11 106.9%（差 +15.7pp），覆盖 ISM 制造业 PMI、职位空缺(JOLTS) Job Openings 等
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-18 77P ΔOI +12,873（距现价 -3.2%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## MSTR

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
MSTR: 今开 77.74 → 收盘 79.55（+2.3%） ｜ 今日高 82.18 ｜ 低 77.26 ｜ 昨收 81.62 → 收盘 79.55（-2.5%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-07，窗口结束前不做对错判定）

Options: P/C成交量 1.25 | OI比 0.57 | ATM IV 122.6% | Skew 13.1pp | Term 0.78 | ExpMove ±10.3%（近端） | Rank 91%
量化视角： IV 历史高位（Rank 91%，期权偏贵）｜期限结构倒挂（Term 0.78，近月 IV 高于远月）｜保护溢价显著（Skew 13.1pp，Put 明显贵于 Call）｜⚠️ 重点观察：存量 Call 重（OI比 0.57）+ 当日成交偏 Put（P/C量 1.25）——结构背离，买/卖方向不可观测——观察点，非方向信号
   ⇒ Put/Call Volume: 1.25×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 0.57×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-04（4D）±10.3% ｜ 12-11（11D）±14.6% ｜ 12-18（18D）±18.0% ｜ 12-24（24D）±20.3%
   ⇒ IV–VIX Spread: +100.7pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 22,977,165 | GEX Change vs 上次快照 -4,917,044 | Flip: Primary Flip: 74.61（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 495 / LOW 190 / INVALID 259
结构观察区: Primary Flip 74.61（全链重定价，覆盖 100%）
Call Wall 85（弱结构｜现价低于该位 6.4%）
最近结构参考: Call Wall 85（现价低于该位 6.4%）
量化视角： 正 Gamma（2298万，无历史分位）｜正 Gamma 减弱（492万）｜现价位于 Flip 上方 6.62%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 82（MaxPain，仅结算参考） / 85（Call Wall，弱结构）。
• Gamma 区域：切换参考 75（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-04 90.0C — Vol 6,612 | 最新价 $0.89 | OI 12296→37570 (ΔOI +25274张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增25274张（+205.6% vs前日OI），连续性待观察（方向未知）
12-04 85.0C — Vol 5,952 | 最新价 $1.92 | OI 12120→36530 (ΔOI +24410张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增24410张（+201.4% vs前日OI），连续性待观察（方向未知）
12-04 86.0C — Vol 1,798 | 最新价 $1.67 | OI 1736→18967 (ΔOI +17231张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增17231张（+992.6% vs前日OI），连续性待观察（方向未知）
12-04 91.0C — Vol 5,779 | 最新价 $0.73 | OI 391→17334 (ΔOI +16943张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增16943张（+4333.2% vs前日OI），连续性待观察（方向未知）
12-18 77.0P — Vol 330 | 最新价 $5.85 | OI 197→13070 (ΔOI +12873张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增12873张（+6534.5% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 96,731 张（Put 12,873 / Call 83,858），跨 2 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $8M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-04  C +121.7k / P +24.3k ｜ Activity HIGH ｜ 4D
12-11  C +2.4k / P +5.3k ｜ Activity HIGH ｜ 11D
12-18  C +4.9k / P +25.1k ｜ Activity HIGH ｜ 18D
12-24  C +0.4k / P +1.9k ｜ Activity HIGH ｜ 24D

📆 12-04 Forward Structure
存量OI: C 261.7k / P 148.7k，今日变化ΔOI: C +121.7k / P +24.3k，平值价格ATM: C $3.91 / P $4.30 ｜ ATM IV 122.6%，净 delta 敞口 3.0M shares
Top ΔOI: C 90 +25,274 ｜ C 85 +24,410 ｜ C 86 +17,231
仓位参考: Max Pain 82 ｜ Call Wall 85（+6.9%，弱）（OI 36.5k） ｜ Put Wall 80（+0.6%，弱）（OI 8.8k）
量化解读： 存量 Call 重｜ATM IV 122.6%｜历史 Rank 91%（近端代理）｜IV/RV 1.71×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 3,023,395 股

📆 12-11 Forward Structure
存量OI: C 20.3k / P 53.1k，今日变化ΔOI: C +2.4k / P +5.3k，平值价格ATM: C $5.75 / P $5.90 ｜ ATM IV 106.9%，净 delta 敞口 21k shares
Top ΔOI: P 55 +783
仓位参考: Max Pain 90 ｜ Call Wall 80（+0.6%，弱）（OI 0.6k） ｜ Put Wall 80（+0.6%，弱）（OI 3.7k）
量化解读： 存量 Put 重｜ATM IV 106.9%｜历史 Rank 91%（近端代理）｜IV/RV 1.49×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 21,128 股

📆 12-18 Forward Structure
存量OI: C 264.3k / P 204.6k，今日变化ΔOI: C +4.9k / P +25.1k，平值价格ATM: C $7.10 / P $7.20 ｜ ATM IV 101.2%，净 delta 敞口 -572k shares
Top ΔOI: P 77 +12,873 ｜ P 70 +12,144 ｜ C 100 +6,152
仓位参考: Max Pain 100 ｜ Call Wall 85（+6.9%，弱）（OI 9.7k） ｜ Put Wall 77（-3.2%，弱）（OI 13.1k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 101.2%｜历史 Rank 91%（近端代理）｜IV/RV 1.41×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 572,000 股

📆 12-24 Forward Structure
存量OI: C 8.8k / P 15.2k，今日变化ΔOI: C +0.4k / P +1.9k，平值价格ATM: C $7.85 / P $8.30 ｜ ATM IV 98.4%，净 delta 敞口 -27k shares
Top ΔOI: P 50 +672 ｜ P 55 +464 ｜ C 95 +378
仓位参考: Max Pain 110 ｜ Call Wall 85（+6.9%，弱）（OI 0.4k） ｜ Put Wall 80（+0.6%，弱）（OI 1.2k）
量化解读： 存量 Put 重｜ATM IV 98.4%｜历史 Rank 91%（近端代理）｜IV/RV 1.37×（近似）｜净 delta 敞口 负 27,072 股

📅 事件差分（观察，非因果）: 12-04（4D）ATM IV 122.6% vs 12-11 106.9%（差 +15.7pp）——覆盖 ISM 制造业 PMI、职位空缺(JOLTS) Job Openings 等
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime RANGE | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-11-30/MSTR_evening.json