# 期权晨报 2026-11-30（快照 10:20 ET）

📊 市场环境

SPY $731.27 ｜ QQQ $654.84
VIX 23.20 ↓2.6%（5D -12.8%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 31.2（fear）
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
🔴 **事件差分**: 12-04（4D）ATM IV 148.2% vs 12-11 129.5%（差 +18.6pp），覆盖 ISM 制造业 PMI、职位空缺(JOLTS) Job Openings 等
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🔴 **Gamma Regime 切换**: NEGATIVE → POSITIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）
🟡 **近现价集中开仓**: 12-04 93C ΔOI +5,221（距现价 -4.3%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## NBIS

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
NBIS  昨收 89.46 → 今开 89.34（-0.1%） | 较昨收变动（含盘初走势） ｜ 今日高 99.34 ｜ 低 89.08

Options: P/C成交量 0.63 | OI比 0.55 | ATM IV 148.1% | Skew 12.6pp | Term 0.78 | ExpMove ±12.6%（近端） | Rank 89%
量化视角： IV 历史高位（Rank 89%，期权偏贵）｜期限结构倒挂（Term 0.78，近月 IV 高于远月）｜保护溢价显著（Skew 12.6pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.55）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.63×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.55×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-04（4D）±12.6% ｜ 12-11（11D）±18.3% ｜ 12-18（18D）±21.4% ｜ 12-24（24D）±25.9%
   ⇒ IV–VIX Spread: +124.9pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 2,427,399 | GEX Change vs 上次快照 5,121,372 | Flip: Primary Flip: 91.26（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 580 / LOW 67 / INVALID 171
结构观察区: Primary Flip 91.26（全链重定价，覆盖 100%）
最近结构参考: Flip 91（现价高于该位 6.5%）
量化视角： 正 Gamma（243万，无历史分位）｜由负转正（+512万）｜现价位于 Flip 上方 6.52%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 90（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 91（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-04 93.0C — Vol 7,002 | 最新价 $4.80 | OI 356→5577 (ΔOI +5221张) | ΔOI/Volume 74.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5221张（+1466.6% vs前日OI），连续性待观察（方向未知）
12-04 160.0C — Vol 2,239 | 最新价 $0.04 | OI 599→2463 (ΔOI +1864张) | ΔOI/Volume 83.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1864张（+311.2% vs前日OI），连续性待观察（方向未知）
12-04 155.0C — Vol 1,312 | 最新价 $0.09 | OI 530→1775 (ΔOI +1245张) | ΔOI/Volume 94.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1245张（+234.9% vs前日OI），连续性待观察（方向未知）
12-04 100.0C — Vol 3,505 | 最新价 $2.58 | OI 3049→4169 (ΔOI +1120张) | ΔOI/Volume 31.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1120张（+36.7% vs前日OI），连续性待观察（方向未知）
12-04 110.0C — Vol 2,143 | 最新价 $0.91 | OI 1469→2572 (ΔOI +1103张) | ΔOI/Volume 51.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1103张（+75.1% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 10,553 张（Put 0 / Call 10,553），跨 1 个期限——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-04  C +16.2k / P +5.6k ｜ Activity HIGH ｜ 4D
12-11  C +0.9k / P +2.2k ｜ Activity HIGH ｜ 11D
12-18  C +0.4k / P +1.0k ｜ Activity HIGH ｜ 18D
12-24  C +0.5k / P -78 ｜ Activity HIGH ｜ 24D

📆 12-04 Forward Structure
存量OI: C 52.9k / P 29.0k，今日变化ΔOI: C +16.2k / P +5.6k，平值价格ATM: C $6.15 / P $6.10 ｜ ATM IV 148.2%，净 delta 敞口 590k shares
Top ΔOI: C 93 +5,221
仓位参考: Max Pain 90 ｜ Call Wall 93（-4.3%，弱）（OI 5.6k） ｜ Put Wall 90（-7.4%，弱）（OI 1.5k）
量化解读： 存量 Call 重｜ATM IV 148.2%｜历史 Rank 89%（近端代理）｜IV/RV 0.97×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 589,715 股

📆 12-11 Forward Structure
存量OI: C 14.0k / P 16.2k，今日变化ΔOI: C +0.9k / P +2.2k，平值价格ATM: C $9.00 / P $8.75 ｜ ATM IV 129.5%，净 delta 敞口 21k shares
仓位参考: Max Pain 100 ｜ Call Wall 100（+2.9%，弱）（OI 0.8k） ｜ Put Wall 100（+2.9%，弱）（OI 1.2k）
量化解读： 存量两侧均衡｜ATM IV 129.5%｜历史 Rank 89%（近端代理）｜IV/RV 0.85×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 21,206 股

📆 12-18 Forward Structure
存量OI: C 151.3k / P 113.0k，今日变化ΔOI: C +0.4k / P +1.0k，平值价格ATM: C $10.10 / P $10.65 ｜ ATM IV 125.0%，净 delta 敞口 27k shares
Top ΔOI: P 80 +413
仓位参考: Max Pain 135 ｜ Call Wall 100（+2.9%，弱）（OI 4.2k） ｜ Put Wall 90（-7.4%，弱）（OI 4.1k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 125.0%｜历史 Rank 89%（近端代理）｜IV/RV 0.82×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 26,947 股

📆 12-24 Forward Structure
存量OI: C 8.8k / P 4.9k，今日变化ΔOI: C +0.5k / P -78，平值价格ATM: C $14.20 / P $11.00 ｜ ATM IV 119.5%，净 delta 敞口 16k shares
Top ΔOI: C 110 +128
仓位参考: Max Pain 110 ｜ Call Wall 100（+2.9%，弱）（OI 0.2k） ｜ Put Wall 100（+2.9%，弱）（OI 0.4k）
量化解读： 存量 Call 重｜ATM IV 119.5%｜历史 Rank 89%（近端代理）｜IV/RV 0.79×（近似）｜净 delta 敞口 正 15,944 股

📅 事件差分（观察，非因果）: 12-04（4D）ATM IV 148.2% vs 12-11 129.5%（差 +18.6pp）——覆盖 ISM 制造业 PMI、职位空缺(JOLTS) Job Openings 等
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-11-30/NBIS_morning.json