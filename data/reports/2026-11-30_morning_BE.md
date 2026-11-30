# 期权晨报 2026-11-30（快照 10:20 ET）

📊 市场环境

SPY $733.02 ｜ QQQ $658.15
VIX 23.20 ↓2.6%（5D -12.8%） ｜ Vol Regime: ELEVATED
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
🟡 **事件差分**: 12-04 ATM IV 120.9% vs 12-11 108.2%（差 +12.7pp）
   ⇒ 覆盖事件的期限隐含波动相对相邻期限偏高（观察，非因果）
🟡 **近现价集中开仓**: 12-18 180C ΔOI +582（距现价 +1.4%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## BE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
BE  昨收 163.02 → 今开 168.16（+3.2%） | 较昨收变动（含盘初走势） ｜ 今日高 179.67 ｜ 低 167.32

Options: P/C成交量 0.65 | OI比 0.94 | ATM IV 120.9% | Skew 14.7pp | Term 0.81 | ExpMove ±10.4%（近端） | Rank 77%
量化视角： IV 历史高位（Rank 77%，期权偏贵）｜期限结构倒挂（Term 0.81，近月 IV 高于远月）｜保护溢价显著（Skew 14.7pp，Put 明显贵于 Call）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.65×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.94×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-04（4D）±10.4% ｜ 12-11（11D）±15.0% ｜ 12-18（18D）±18.2% ｜ 12-24（24D）±20.7%
   ⇒ IV–VIX Spread: +97.7pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -1,223,952 | GEX Change vs 上次快照 3,700,879 | Flip: Primary Flip: 183.91（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 585 / LOW 65 / INVALID 220
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 183.91（全链重定价，覆盖 100%）
最近结构参考: Flip 184（现价低于该位 3.5%）
量化视角： 负 Gamma（122万，无历史分位）｜负 Gamma 缓解（+370万）｜现价位于 Flip 下方 3.52%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 170（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 184（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 130.0P — Vol 1,298 | 最新价 $4.98 | OI 1762→3000 (ΔOI +1238张) | ΔOI/Volume 95.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1238张（+70.3% vs前日OI），连续性待观察（方向未知）
12-04 150.0C — Vol 1,550 | 最新价 $17.80 | OI 779→1893 (ΔOI +1114张) | ΔOI/Volume 71.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1114张（+143.0% vs前日OI），连续性待观察（方向未知）
12-04 200.0C — Vol 2,002 | 最新价 $0.80 | OI 1492→2214 (ΔOI +722张) | ΔOI/Volume 36.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增722张（+48.4% vs前日OI），连续性待观察（方向未知）
12-04 155.0P — Vol 1,296 | 最新价 $6.57 | OI 514→1172 (ΔOI +658张) | ΔOI/Volume 50.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增658张（+128.0% vs前日OI），连续性待观察（方向未知）
12-04 150.0P — Vol 1,593 | 最新价 $4.90 | OI 2129→2730 (ΔOI +601张) | ΔOI/Volume 37.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增601张（+28.2% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 4,333 张（Put 2,497 / Call 1,836），跨 2 个期限｜有实质成本保护 3 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-04  C +6.5k / P +3.3k ｜ Activity HIGH ｜ 4D
12-11  C +0.6k / P +0.4k ｜ Activity HIGH ｜ 11D
12-18  C +1.5k / P +2.4k ｜ Activity HIGH ｜ 18D
12-24  C +0.4k / P +0.2k ｜ Activity MEDIUM △ ｜ 24D

📆 12-04 Forward Structure
存量OI: C 24.5k / P 23.2k，今日变化ΔOI: C +6.5k / P +3.3k，平值价格ATM: C $9.03 / P $9.52 ｜ ATM IV 120.9%，净 delta 敞口 274k shares
Top ΔOI: C 150 +1,114 ｜ P 140 -778 ｜ C 200 +722
仓位参考: Max Pain 170 ｜ Call Wall 170（-4.2%，弱）（OI 1.3k） ｜ Put Wall 160（-9.8%，弱）（OI 1.0k）
量化解读： 存量两侧均衡｜ATM IV 120.9%｜历史 Rank 77%（近端代理）｜IV/RV 1.01×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 274,031 股

📆 12-11 Forward Structure
存量OI: C 7.7k / P 6.4k，今日变化ΔOI: C +0.6k / P +0.4k，平值价格ATM: C $13.39 / P $13.30 ｜ ATM IV 108.2%，净 delta 敞口 9k shares
仓位参考: Max Pain 175 ｜ Call Wall 185（+4.3%，弱）（OI 0.3k） ｜ Put Wall 175（-1.4%）（OI 1.3k）
量化解读： 存量 Call 重｜ATM IV 108.2%｜历史 Rank 77%（近端代理）｜IV/RV 0.91×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 9,391 股

📆 12-18 Forward Structure
存量OI: C 68.7k / P 81.0k，今日变化ΔOI: C +1.5k / P +2.4k，平值价格ATM: C $17.50 / P $14.83 ｜ ATM IV 104.5%，净 delta 敞口 81k shares
Top ΔOI: P 130 +1,238 ｜ C 180 +582
仓位参考: Max Pain 200 ｜ Call Wall 180（+1.4%，弱）（OI 2.6k） ｜ Put Wall 175（-1.4%，弱）（OI 5.6k）
量化解读： 存量两侧均衡｜ATM IV 104.5%｜历史 Rank 77%（近端代理）｜IV/RV 0.88×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 80,792 股

12-24（MEDIUM △）Top ΔOI: 175C +132 ｜ 220C +119
12-24（MEDIUM △）仓位参考: Max Pain 170 ｜ Call Wall 180（+1.4%，弱）（OI 0.5k）

📅 事件差分（观察，非因果）: 12-04（4D）ATM IV 120.9% vs 12-11 108.2%（差 +12.7pp）——覆盖 ISM 制造业 PMI、职位空缺(JOLTS) Job Openings 等
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-11-30/BE_morning.json