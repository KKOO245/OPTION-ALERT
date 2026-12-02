# 期权晨报 2026-12-02（快照 10:20 ET）

📊 市场环境

SPY $739.01 ｜ QQQ $663.87
VIX 18.99 ↓1.4%（5D -32.9%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 33.1（fear）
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
🔵 **期限 OI 集中**: 12-11 134P ΔOI +5,002 占该期限总 OI 11.4%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## SOXX

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SOXX  昨收 144.86 → 今开 141.55（-2.3%） | 较昨收变动（含盘初走势） ｜ 今日高 143.68 ｜ 低 140.23

Options: P/C成交量 0.74 | OI比 2.06 | ATM IV 65.9% | Skew 9.3pp | Term 0.78 | ExpMove ±3.8%（近端） | Rank 92%
量化视角： IV 历史高位（Rank 92%，期权偏贵）｜期限结构倒挂（Term 0.78，近月 IV 高于远月）｜保护溢价显著（Skew 9.3pp，Put 明显贵于 Call）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.74×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 2.06×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 12-04（2D）±3.8% ｜ 12-11（9D）±8.4% ｜ 12-18（16D）±10.7% ｜ 12-24（22D）±9.9%
   ⇒ IV–VIX Spread: +46.9pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 13,899,732 | GEX Change vs 上次快照 -5,563,679 | Flip: Primary Flip: 138.51（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 610 / LOW 296 / INVALID 518
结构观察区: Primary Flip 138.51（全链重定价，覆盖 99%）
Call Wall 145（弱结构｜现价低于该位 2.0%）
最近结构参考: Call Wall 145（现价低于该位 2.0%）
量化视角： 正 Gamma（1390万，无历史分位）｜正 Gamma 减弱（556万）｜现价位于 Flip 上方 2.61%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 140（MaxPain，仅结算参考）；上方 145（Call Wall，弱结构）。
• Gamma 区域：切换参考 139（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 155.0C — Vol 12,859 | 最新价 $2.80 | OI 26645→32069 (ΔOI +5424张) | ΔOI/Volume 42.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5424张（+20.4% vs前日OI），连续性待观察（方向未知）
12-11 134.0P — Vol 5,052 | 最新价 $1.75 | OI 5064→10066 (ΔOI +5002张) | ΔOI/Volume 99.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5002张（+98.8% vs前日OI），连续性待观察（方向未知）
12-11 160.0C — Vol 1,599 | 最新价 $0.79 | OI 736→1811 (ΔOI +1075张) | ΔOI/Volume 67.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1075张（+146.1% vs前日OI），连续性待观察（方向未知）
12-11 155.0C — Vol 2,173 | 最新价 $1.65 | OI 451→1440 (ΔOI +989张) | ΔOI/Volume 45.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增989张（+219.3% vs前日OI），连续性待观察（方向未知）
12-18 165.0C — Vol 1,252 | 最新价 $0.90 | OI 3467→4359 (ΔOI +892张) | ΔOI/Volume 71.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增892张（+25.7% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 13,382 张（Put 5,002 / Call 8,380），跨 2 个期限｜有实质成本保护 1 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-04  C +1.7k / P -1.2k ｜ Activity MEDIUM △ ｜ 2D
12-11  C +2.5k / P +6.1k ｜ Activity HIGH ｜ 9D
12-18  C +6.0k / P -3.1k ｜ Activity MEDIUM △ ｜ 16D
12-24  C +0.3k / P -5.2k ｜ Activity HIGH ｜ 22D

📆 12-04 Forward Structure
存量OI: C 27.2k / P 55.9k，今日变化ΔOI: C +1.7k / P -1.2k，平值价格ATM: C $2.75 / P $2.70 ｜ ATM IV 65.9%，净 delta 敞口 13k shares
Top ΔOI: P 130 -1,573
仓位参考: Max Pain 140 ｜ Call Wall 140（-1.5%，弱）（OI 2.5k） ｜ Put Wall 140（-1.5%，弱）（OI 4.4k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 65.9%｜历史 Rank 92%（近端代理）｜IV/RV 0.81×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 13,176 股

📆 12-11 Forward Structure
存量OI: C 13.6k / P 30.1k，今日变化ΔOI: C +2.5k / P +6.1k，平值价格ATM: C $7.10 / P $4.89 ｜ ATM IV 57.4%，净 delta 敞口 -137k shares
Top ΔOI: P 134 +5,002 ｜ C 155 +989
仓位参考: Max Pain 135 ｜ Call Wall 135（-5.0%）（OI 2.7k） ｜ Put Wall 134（-5.7%）（OI 10.1k）
量化解读： 存量 Put 重｜ATM IV 57.4%｜历史 Rank 92%（近端代理）｜IV/RV 0.70×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 137,242 股

12-18（MEDIUM △）Top ΔOI: 155C +5,424 ｜ 125P -1,528
12-18（MEDIUM △）仓位参考: Max Pain 145 ｜ Call Wall 145（+2.0%，弱）（OI 59.6k） ｜ Put Wall 150（+5.5%，弱）（OI 13.5k）

📆 12-24 Forward Structure
存量OI: C 16.5k / P 14.0k，今日变化ΔOI: C +0.3k / P -5.2k，平值价格ATM: C $7.80 / P $6.30 ｜ ATM IV 53.2%，净 delta 敞口 12k shares
Top ΔOI: P 100 -5,324
仓位参考: Max Pain 131
量化解读： 存量 Call 重｜ATM IV 53.2%｜历史 Rank 92%（近端代理）｜IV/RV 0.65×（近似）｜净 delta 敞口 正 11,721 股

📅 事件差分（观察，非因果）: 12-04（2D）ATM IV 65.9% vs 12-11 57.4%（差 +8.6pp）——覆盖 ISM 非制造业 PMI、Non Farm Payrolls、失业率、密歇根消费者信心 Consumer Sentiment Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location near_call_concentration | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-02/SOXX_morning.json