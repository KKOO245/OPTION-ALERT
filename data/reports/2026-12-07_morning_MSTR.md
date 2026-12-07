# 期权晨报 2026-12-07（快照 10:20 ET）

📊 市场环境

SPY $720.80 ｜ QQQ $644.16
VIX 22.86 ↑5.5%（5D +4.1%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 32.0（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据来源：全部更新自 2026-12-07

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-09 10:00　【高】成屋销售　预测 3.65 ｜ 实际 待公布 ｜ 前值 3.75
- 周三 12-09 14:00　【高】美联储利率决议　预测 4.25 ｜ 实际 待公布
- 周四 12-10 08:30　【高】Core Inflation Rate MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周四 12-10 08:30　【高】Core Inflation Rate YoY　预测 2.9 ｜ 实际 待公布 ｜ 前值 2.6
- 周四 12-10 08:30　【高】Inflation Rate MoM　预测 -0.1 ｜ 实际 待公布 ｜ 前值 0.4
- 周四 12-10 08:30　【高】Inflation Rate YoY　预测 3.7 ｜ 实际 待公布 ｜ 前值 3.7

🔍 重点速览
🔴 **事件差分**: 12-11（4D）ATM IV 154.2% vs 12-18 133.9%（差 +20.2pp），覆盖 成屋销售、美联储利率决议、Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）


## MSTR

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
MSTR  昨收 64.40 → 今开 63.82（-0.9%） | 较昨收变动（含盘初走势） ｜ 今日高 65.27 ｜ 低 62.32

Options: P/C成交量 1.21 | OI比 0.81 | ATM IV 154.2% | Skew 23.9pp | Term 0.74 | ExpMove ±13.2%（近端） | Rank 97%
量化视角： IV 历史高位（Rank 97%，期权偏贵）｜期限结构倒挂（Term 0.74，近月 IV 高于远月）｜保护溢价显著（Skew 23.9pp，Put 明显贵于 Call）｜⚠️ 重点观察：存量 Call 重（OI比 0.81）+ 当日成交偏 Put（P/C量 1.21）——结构背离，买/卖方向不可观测——观察点，非方向信号
   ⇒ Put/Call Volume: 1.21×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 0.81×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-11（4D）±13.2% ｜ 12-18（11D）±19.2% ｜ 12-24（17D）±21.9% ｜ 12-31（24D）±24.1%
   ⇒ IV–VIX Spread: +131.3pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -9,847,039 | GEX Change vs 上次快照 8,382,200 | Flip: Primary Flip: 67.09（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 557 / LOW 237 / INVALID 326
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 67.09（全链重定价，覆盖 100%）
最近结构参考: Flip 67（现价低于该位 4.0%）
量化视角： 负 Gamma（985万，无历史分位）｜负 Gamma 缓解（+838万）｜现价位于 Flip 下方 3.97%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 69（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 67（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 74.0C — Vol 39,457 | 最新价 $1.67 | OI 769→38925 (ΔOI +38156张) | ΔOI/Volume 96.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增38156张（+4961.8% vs前日OI），连续性待观察（方向未知）
12-11 69.0C — Vol 25,541 | 最新价 $3.22 | OI 208→23439 (ΔOI +23231张) | ΔOI/Volume 91.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增23231张（+11168.8% vs前日OI），连续性待观察（方向未知）
12-11 70.0C — Vol 21,798 | 最新价 $2.79 | OI 848→16580 (ΔOI +15732张) | ΔOI/Volume 72.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增15732张（+1855.2% vs前日OI），连续性待观察（方向未知）
12-11 37.0P — Vol 14,581 | 最新价 $0.73 | OI 0→14535 (ΔOI +14535张) | ΔOI/Volume 99.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增14535张（前日OI缺失），连续性待观察（方向未知）
12-11 30.0P — Vol 11,552 | 最新价 $0.29 | OI 2134→9975 (ΔOI +7841张) | ΔOI/Volume 67.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7841张（+367.4% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 99,495 张（Put 22,376 / Call 77,119），跨 1 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-11  C +113.5k / P +69.0k ｜ Activity HIGH ｜ 4D
12-18  C +10.8k / P +12.7k ｜ Activity HIGH ｜ 11D
12-24  C +3.0k / P +2.3k ｜ Activity HIGH ｜ 17D
12-31  C +1.6k / P +0.4k ｜ Activity HIGH ｜ 24D

📆 12-11 Forward Structure
存量OI: C 236.5k / P 191.0k，今日变化ΔOI: C +113.5k / P +69.0k，平值价格ATM: C $4.55 / P $3.95 ｜ ATM IV 154.2%，净 delta 敞口 2.6M shares
Top ΔOI: C 74 +38,156 ｜ C 69 +23,231 ｜ C 70 +15,732
仓位参考: Max Pain 69 ｜ Call Wall 69（+7.1%，弱）（OI 23.4k） ｜ Put Wall 60（-6.9%，弱）（OI 17.8k）
量化解读： 存量 Call 重｜ATM IV 154.2%｜历史 Rank 97%（近端代理）｜IV/RV 1.60×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 2,593,762 股

📆 12-18 Forward Structure
存量OI: C 294.6k / P 245.7k，今日变化ΔOI: C +10.8k / P +12.7k，平值价格ATM: C $6.40 / P $5.95 ｜ ATM IV 133.9%，净 delta 敞口 200k shares
Top ΔOI: P 50 +3,716
仓位参考: Max Pain 90 ｜ Put Wall 70（+8.6%，弱）（OI 17.1k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 133.9%｜历史 Rank 97%（近端代理）｜IV/RV 1.39×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 199,732 股

📆 12-24 Forward Structure
存量OI: C 15.2k / P 33.3k，今日变化ΔOI: C +3.0k / P +2.3k，平值价格ATM: C $7.08 / P $7.03 ｜ ATM IV 127.0%，净 delta 敞口 105k shares
Top ΔOI: C 80 +994 ｜ P 40 +953 ｜ P 45 +888
仓位参考: Max Pain 85 ｜ Call Wall 70（+8.6%，弱）（OI 0.9k） ｜ Put Wall 60（-6.9%，弱）（OI 4.8k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 127.0%｜历史 Rank 97%（近端代理）｜IV/RV 1.31×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 105,495 股

📆 12-31 Forward Structure
存量OI: C 17.7k / P 38.4k，今日变化ΔOI: C +1.6k / P +0.4k，平值价格ATM: C $7.35 / P $8.15 ｜ ATM IV 119.2%，净 delta 敞口 117k shares
Top ΔOI: P 85 -917 ｜ P 45 +642 ｜ P 40 +459
仓位参考: Max Pain 90 ｜ Call Wall 70（+8.6%，弱）（OI 0.7k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 119.2%｜历史 Rank 97%（近端代理）｜IV/RV 1.23×（近似）｜净 delta 敞口 正 117,289 股

📅 事件差分（观察，非因果）: 12-11（4D）ATM IV 154.2% vs 12-18 133.9%（差 +20.2pp）——覆盖 成屋销售、美联储利率决议、Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime RANGE | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-07/MSTR_morning.json