# 期权晨报 2026-12-03（快照 11:10 ET）

📊 市场环境

SPY $739.34 ｜ QQQ $672.16
VIX 19.11 ↑4.0%（5D -28.7%） ｜ Vol Regime: NORMAL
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
🔴 **事件差分**: 12-04（1D）ATM IV 144.1% vs 12-11 110.8%（差 +33.2pp），覆盖 ISM 非制造业 PMI、Non Farm Payrolls、失业率、密歇根消费者信心 Consumer Sentiment Prel
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🔴 **Gamma Regime 切换**: NEGATIVE → POSITIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）
🟡 **近现价集中开仓**: 12-04 8C ΔOI +6,093（距现价 -2.3%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## USAR

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
USAR  昨收 8.14 → 今开 8.13（-0.1%） | 较昨收变动（含盘初走势） ｜ 今日高 8.25 ｜ 低 7.61

Options: P/C成交量 0.53 | OI比 0.25 | ATM IV 144.1% | Skew 23.7pp | Term 0.69 | ExpMove ±6.8%（近端） | Rank 79%
量化视角： IV 历史高位（Rank 79%，期权偏贵）｜期限结构倒挂（Term 0.69，近月 IV 高于远月）｜保护溢价显著（Skew 23.7pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.25）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.53×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.25×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-04（1D）±6.8% ｜ 12-11（8D）±13.3% ｜ 12-18（15D）±17.0% ｜ 12-24（21D）±19.2%
   ⇒ IV–VIX Spread: +124.9pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 8,477,337 | GEX Change vs 上次快照 8,538,714 | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 98%（带内） ｜ IV 有效性: VALID 204 / LOW 72 / INVALID 112
结构观察区: NO_CROSS
Call Wall 9（弱结构｜现价低于该位 9.0%）
最近结构参考: Call Wall 9（现价低于该位 9.0%）
量化视角： 正 Gamma（848万，无历史分位）｜由负转正（+854万）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 8（MaxPain，仅结算参考）；上方 9（Call Wall，弱结构）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-04 8.0C — Vol 10,099 | 最新价 $0.38 | OI 271→6364 (ΔOI +6093张) | ΔOI/Volume 60.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6093张（+2248.3% vs前日OI），连续性待观察（方向未知）
12-04 7.5C — Vol 2,432 | 最新价 $0.73 | OI 268→4832 (ΔOI +4564张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4564张（+1703.0% vs前日OI），连续性待观察（方向未知）
12-31 9.0C — Vol 215 | 最新价 $0.64 | OI 17→2725 (ΔOI +2708张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2708张（+15929.4% vs前日OI），连续性待观察（方向未知）
12-11 8.5C — Vol 6,822 | 最新价 $0.43 | OI 2053→4569 (ΔOI +2516张) | ΔOI/Volume 36.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2516张（+122.5% vs前日OI），连续性待观察（方向未知）
12-18 9.0C — Vol 2,607 | 最新价 $0.42 | OI 14973→17045 (ΔOI +2072张) | ΔOI/Volume 79.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2072张（+13.8% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 17,953 张（Put 0 / Call 17,953），跨 4 个期限——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-04  C +17.3k / P +3.0k ｜ Activity HIGH ｜ 1D
12-11  C +8.6k / P +1.1k ｜ Activity HIGH ｜ 8D
12-18  C +6.8k / P -2.8k ｜ Activity MEDIUM △ ｜ 15D
12-24  C +2.2k / P +0.4k ｜ Activity HIGH ｜ 21D

📆 12-04 Forward Structure
存量OI: C 21.4k / P 5.2k，今日变化ΔOI: C +17.3k / P +3.0k，平值价格ATM: C $0.36 / P $0.20 ｜ ATM IV 144.1%，净 delta 敞口 991k shares
Top ΔOI: C 8 +6,093 ｜ C 7 +4,564 ｜ C 8 +1,990
仓位参考: Max Pain 8 ｜ Call Wall 8（-2.3%，弱）（OI 6.4k） ｜ Put Wall 8（-2.3%，弱）（OI 1.0k）
量化解读： 存量 Call 重｜ATM IV 144.1%｜历史 Rank 79%（近端代理）｜IV/RV 1.40×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 991,230 股

📆 12-11 Forward Structure
存量OI: C 14.0k / P 2.4k，今日变化ΔOI: C +8.6k / P +1.1k，平值价格ATM: C $0.59 / P $0.50 ｜ ATM IV 110.8%，净 delta 敞口 391k shares
Top ΔOI: C 8 +2,516 ｜ C 7 +1,117
仓位参考: Max Pain 7 ｜ Call Wall 8.5（+3.8%）（OI 4.6k） ｜ Put Wall 8（-2.3%，弱）（OI 0.2k）
量化解读： 存量 Call 重｜ATM IV 110.8%｜历史 Rank 79%（近端代理）｜IV/RV 1.07×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 390,852 股

12-18（MEDIUM △）Top ΔOI: 16P -3,245 ｜ 9C +2,072
12-18（MEDIUM △）仓位参考: Max Pain 10 ｜ Call Wall 9（+9.9%，弱）（OI 17.0k） ｜ Put Wall 9（+9.9%，弱）（OI 14.4k）

📆 12-24 Forward Structure
存量OI: C 4.2k / P 1.0k，今日变化ΔOI: C +2.2k / P +0.4k，平值价格ATM: C $0.85 / P $0.72 ｜ ATM IV 105.1%，净 delta 敞口 82k shares
Top ΔOI: C 8 +637 ｜ C 9 +608
仓位参考: Max Pain 8 ｜ Call Wall 8（-2.3%，弱）（OI 0.9k） ｜ Put Wall 8（-2.3%，弱）（OI 0.1k）
量化解读： 存量 Call 重｜ATM IV 105.1%｜历史 Rank 79%（近端代理）｜IV/RV 1.02×（近似）｜净 delta 敞口 正 81,984 股

📅 事件差分（观察，非因果）: 12-04（1D）ATM IV 144.1% vs 12-11 110.8%（差 +33.2pp）——覆盖 ISM 非制造业 PMI、Non Farm Payrolls、失业率、密歇根消费者信心 Consumer Sentiment Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location ? | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-03/USAR_morning.json