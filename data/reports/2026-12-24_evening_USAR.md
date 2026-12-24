# 期权晚报 2026-12-24（快照 16:40 ET）

📊 市场环境

SPY $740.23 ｜ QQQ $680.84
VIX 14.82 ↓5.5%（5D -27.3%） ｜ Vol Regime: LOW
CNN 恐惧贪婪 54.3（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-24 21:40） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🔵 **期限 OI 集中**: 01-08 5C ΔOI +2,561 占该期限总 OI 10.8%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## USAR---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
USAR: 今开 5.32 → 收盘 6.09（+14.5%） ｜ 今日高 6.18 ｜ 低 5.24 ｜ 昨收 5.82 → 收盘 6.09（+4.7%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-31，窗口结束前不做对错判定）

Options: P/C成交量 0.47 | OI比 0.43 | ATM IV 225.5% | Skew -15.4pp | Term 0.49 | ExpMove ±12.8%（近端） | Rank 99%
量化视角： IV 历史高位（Rank 99%，期权偏贵）｜期限结构倒挂（Term 0.49，近月 IV 高于远月）｜Put 保护异常便宜（Skew -15.4pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.43）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.47×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.43×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-31（7D）±12.8% ｜ 01-08（15D）±17.9% ｜ 01-15（22D）±20.7% ｜ 01-22（29D）±22.6%
   ⇒ IV–VIX Spread: +210.7pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 12,193,622 | GEX Change vs 上次快照 -1,715,467 | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 83%（带内） ｜ IV 有效性: VALID 171 / LOW 78 / INVALID 105
结构观察区: NO_CROSS
量化视角： 正 Gamma（1219万，无历史分位）｜正 Gamma 减弱（172万）｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 6（MaxPain，仅结算参考）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 9.0C — Vol 6,112 | 最新价 $0.17 | OI 3218→7430 (ΔOI +4212张) | ΔOI/Volume 68.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4212张（+130.9% vs前日OI），连续性待观察（方向未知）
01-15 6.5C — Vol 2,375 | 最新价 $0.47 | OI 0→3598 (ΔOI +3598张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增3598张（前日OI缺失），值得跟踪（方向未知）
12-31 6.0C — Vol 3,709 | 最新价 $0.35 | OI 338→3650 (ΔOI +3312张) | ΔOI/Volume 89.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3312张（+979.9% vs前日OI），连续性待观察（方向未知）
01-15 6.0C — Vol 3,694 | 最新价 $0.60 | OI 2968→5976 (ΔOI +3008张) | ΔOI/Volume 81.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3008张（+101.3% vs前日OI），连续性待观察（方向未知）
量化视角： 4 个事件合计 ΔOI ≈ 14,130 张（Put 0 / Call 14,130），跨 2 个期限——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-31  C +10.3k / P +5.1k ｜ Activity HIGH ｜ 7D
01-08  C +8.2k / P +0.8k ｜ Activity HIGH ｜ 15D
01-15  C +16.8k / P +2.2k ｜ Activity HIGH ｜ 22D
01-22  C +1.9k / P +0.6k ｜ Activity HIGH ｜ 29D

📆 12-31 Forward Structure
存量OI: C 30.0k / P 10.9k，今日变化ΔOI: C +10.3k / P +5.1k，平值价格ATM: C $0.43 / P $0.35 ｜ ATM IV 105.2%，净 delta 敞口 -79k shares
Top ΔOI: C 6 +2,230
仓位参考: Max Pain 6 ｜ Call Wall 6.5（+6.6%，弱）（OI 4.6k） ｜ Put Wall 6（-1.6%，弱）（OI 2.5k）
量化解读： 存量 Call 重｜ATM IV 105.2%｜历史 Rank 99%（近端代理）｜IV/RV 0.84×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 79,471 股

📆 01-08 Forward Structure
存量OI: C 20.4k / P 3.2k，今日变化ΔOI: C +8.2k / P +0.8k，平值价格ATM: C $0.58 / P $0.51 ｜ ATM IV 106.9%，净 delta 敞口 458k shares
Top ΔOI: C 5 +2,561 ｜ C 5 +1,657
仓位参考: Max Pain 5 ｜ Call Wall 5.5（-9.8%，弱）（OI 3.9k） ｜ Put Wall 5.5（-9.8%，弱）（OI 0.8k）
量化解读： 存量 Call 重｜ATM IV 106.9%｜历史 Rank 99%（近端代理）｜IV/RV 0.86×（近似）｜净 delta 敞口 正 458,071 股

📆 01-15 Forward Structure
存量OI: C 246.1k / P 116.1k，今日变化ΔOI: C +16.8k / P +2.2k，平值价格ATM: C $0.66 / P $0.60 ｜ ATM IV 106.0%，净 delta 敞口 607k shares
Top ΔOI: C 5 +7,905 ｜ C 6 +972
仓位参考: Max Pain 8
量化解读： 存量 Call 重｜ATM IV 106.0%｜历史 Rank 99%（近端代理）｜IV/RV 0.85×（近似）｜净 delta 敞口 正 607,286 股

📆 01-22 Forward Structure
存量OI: C 4.9k / P 1.2k，今日变化ΔOI: C +1.9k / P +0.6k，平值价格ATM: C $0.75 / P $0.63 ｜ ATM IV 111.1%，净 delta 敞口 15k shares
仓位参考: Max Pain 6 ｜ Call Wall 5.5（-9.8%，弱）（OI 0.8k） ｜ Put Wall 6.5（+6.6%，弱）（OI 0.2k）
量化解读： 存量 Call 重｜ATM IV 111.1%｜历史 Rank 99%（近端代理）｜IV/RV 0.89×（近似）｜净 delta 敞口 正 14,751 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location ? | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol LOW（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-24/USAR_evening.json