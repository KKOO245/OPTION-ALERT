# 期权晨报 2026-12-03（快照 10:20 ET）

📊 市场环境

SPY $735.64 ｜ QQQ $669.24
VIX 19.52 ↑6.2%（5D -27.2%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 46.6（neutral）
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
🟡 **近现价集中开仓**: 12-04 41C ΔOI +2,577（距现价 -1.9%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-09 35P ΔOI +1,400 占该期限总 OI 13.2%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## SLV

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SLV  昨收 40.25 → 今开 41.57（+3.3%） | 较昨收变动（含盘初走势） ｜ 今日高 41.92 ｜ 低 41.53

Options: P/C成交量 0.26 | OI比 0.29 | ATM IV 56.3% | Skew -0.2pp | Term 1.09 | ExpMove ±0.0%（近端） | Rank 87%
量化视角： IV 历史高位（Rank 87%，期权偏贵）｜期限结构正常（Term 1.09）｜Put 保护异常便宜（Skew -0.2pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.29）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.26×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.29×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-04（1D）±0.0% ｜ 12-07（4D）±4.0% ｜ 12-09（6D）±5.5% ｜ 12-11（8D）±0.0%
   ⇒ IV–VIX Spread: +36.8pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 69,969,148 | GEX Change vs 上次快照 19,973,884 | Flip: Primary Flip: 38.55（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 97%（带内） ｜ IV 有效性: VALID 796 / LOW 235 / INVALID 715
结构观察区: Primary Flip 38.55（全链重定价，覆盖 97%）
最近结构参考: Flip 39（现价高于该位 8.4%）
量化视角： 正 Gamma（6997万，无历史分位）｜正 Gamma 增强（+1997万）｜现价位于 Flip 上方 8.38%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 40（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 39（全链重定价，覆盖 97%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-24 35.0P — Vol 5,138 | 最新价 $0.32 | OI 1623→6569 (ΔOI +4946张) | ΔOI/Volume 96.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4946张（+304.7% vs前日OI），连续性待观察（方向未知）
12-18 35.0P — Vol 6,267 | 最新价 $0.23 | OI 12692→15379 (ΔOI +2687张) | ΔOI/Volume 42.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2687张（+21.2% vs前日OI），连续性待观察（方向未知）
12-04 41.0C — Vol 7,051 | 最新价 $0.35 | OI 3189→5766 (ΔOI +2577张) | ΔOI/Volume 36.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2577张（+80.8% vs前日OI），连续性待观察（方向未知）
12-31 45.5C — Vol 2,252 | 最新价 $0.56 | OI 136→2179 (ΔOI +2043张) | ΔOI/Volume 90.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2043张（+1502.2% vs前日OI），连续性待观察（方向未知）
12-11 36.0P — Vol 1,767 | 最新价 $0.16 | OI 519→2187 (ΔOI +1668张) | ΔOI/Volume 94.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1668张（+321.4% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 13,921 张（Put 9,301 / Call 4,620），跨 5 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-04  C +2.5k / P +0.8k ｜ Activity HIGH ｜ 1D
12-07  C +2.0k / P +1.8k ｜ Activity HIGH ｜ 4D
12-09  C +0.8k / P +2.3k ｜ Activity HIGH ｜ 6D
12-11  C +1.8k / P +2.4k ｜ Activity HIGH ｜ 8D

📆 12-04 Forward Structure
存量OI: C 142.9k / P 40.8k，今日变化ΔOI: C +2.5k / P +0.8k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 52.8%，净 delta 敞口 70k shares
Top ΔOI: C 41 +2,577 ｜ C 40 -1,342 ｜ C 42 +1,221
仓位参考: Max Pain 40 ｜ Call Wall 40（-4.2%，弱）（OI 10.3k） ｜ Put Wall 40（-4.2%，弱）（OI 4.0k）
量化解读： 存量 Call 重｜ATM IV 52.8%｜历史 Rank 87%（近端代理）｜IV/RV 1.00×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 70,366 股

📆 12-07 Forward Structure
存量OI: C 11.4k / P 7.7k，今日变化ΔOI: C +2.0k / P +1.8k，平值价格ATM: C $0.73 / P $0.96 ｜ ATM IV 45.5%，净 delta 敞口 89k shares
Top ΔOI: C 40 +570 ｜ C 42 +481
仓位参考: Max Pain 36 ｜ Call Wall 42（+0.5%，弱）（OI 2.4k） ｜ Put Wall 38（-9.0%，弱）（OI 0.6k）
量化解读： 存量 Call 重｜ATM IV 45.5%｜历史 Rank 87%（近端代理）｜IV/RV 0.86×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 88,745 股

📆 12-09 Forward Structure
存量OI: C 5.7k / P 4.9k，今日变化ΔOI: C +0.8k / P +2.3k，平值价格ATM: C $1.05 / P $1.25 ｜ ATM IV 51.7%，净 delta 敞口 17k shares
Top ΔOI: P 39 +374 ｜ C 43 +293
仓位参考: Max Pain 38 ｜ Call Wall 44（+5.3%，弱）（OI 0.8k） ｜ Put Wall 39（-6.6%，弱）（OI 0.5k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 51.7%｜历史 Rank 87%（近端代理）｜IV/RV 0.98×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 16,764 股

📆 12-11 Forward Structure
存量OI: C 83.5k / P 37.0k，今日变化ΔOI: C +1.8k / P +2.4k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 28.0%，净 delta 敞口 36k shares
Top ΔOI: C 41 +851
仓位参考: Max Pain 40 ｜ Call Wall 42（+0.5%，弱）（OI 8.9k） ｜ Put Wall 40（-4.2%）（OI 10.7k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 28.0%｜历史 Rank 87%（近端代理）｜IV/RV 0.53×（近似）｜净 delta 敞口 正 35,942 股

📅 事件差分（观察，非因果）: 12-04（1D）ATM IV 52.8% vs 12-07 45.5%（差 +7.3pp）——覆盖 ISM 非制造业 PMI、Non Farm Payrolls、失业率、密歇根消费者信心 Consumer Sentiment Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 3 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-03/SLV_morning.json