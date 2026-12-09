# 期权晨报 2026-12-09（快照 10:20 ET）

📊 市场环境

SPY $724.52 ｜ QQQ $653.69
VIX 20.83 ↓4.6%（5D +13.3%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 28.8（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-09 12:33） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-09 10:00　【高】成屋销售　预测 3.65 ｜ 实际 3.49 ｜ 前值 3.72　✅ 今日已公布
- 周三 12-09 14:00　【高】美联储利率决议　预测 4.25 ｜ 实际 4.25 ｜ 前值 4　✅ 今日已公布
- 周四 12-10 08:30　【高】Core Inflation Rate MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周四 12-10 08:30　【高】Core Inflation Rate YoY　预测 2.9 ｜ 实际 待公布 ｜ 前值 2.6
- 周四 12-10 08:30　【高】Inflation Rate MoM　预测 -0.1 ｜ 实际 待公布 ｜ 前值 0.4
- 周四 12-10 08:30　【高】Inflation Rate YoY　预测 3.7 ｜ 实际 待公布 ｜ 前值 3.7

🔍 重点速览
🟡 **事件差分**: 12-11 ATM IV 100.0% vs 12-14 87.3%（差 +12.7pp）
   ⇒ 覆盖事件的期限隐含波动相对相邻期限偏高（观察，非因果）
🟡 **近现价集中开仓**: 12-14 130C ΔOI +3,297（距现价 -0.2%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-16 125P ΔOI +5,395 占该期限总 OI 10.8%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## NVDA---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
NVDA  昨收 129.86 → 今开 129.97（+0.1%） | 较昨收变动（含盘初走势） ｜ 今日高 134.39 ｜ 低 129.71

Options: P/C成交量 0.79 | OI比 0.69 | ATM IV 100.8% | Skew 8.8pp | Term 0.73 | ExpMove ±0.0%（近端） | Rank 94%
量化视角： IV 历史高位（Rank 94%，期权偏贵）｜期限结构倒挂（Term 0.73，近月 IV 高于远月）｜保护溢价显著（Skew 8.8pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.69）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.79×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.69×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-11（2D）±0.0% ｜ 12-14（5D）±8.9% ｜ 12-16（7D）±10.1% ｜ 12-18（9D）±0.0%
   ⇒ IV–VIX Spread: +80.0pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -43,577,445 | GEX Change vs 上次快照 17,864,797 | Flip: Candidates 131.85 ｜ Primary: N/A（CONDITIONAL）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 50%（带内） ｜ IV 有效性: VALID 2 / LOW 1560 / INVALID 1452
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: ≈132（全链重定价，覆盖 50%，CONDITIONAL）
最近结构参考: Flip 132（现价低于该位 1.2%）
量化视角： 负 Gamma（4358万，无历史分位）｜负 Gamma 缓解（+1786万）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 131（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 132（全链重定价，覆盖 50%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 150.0C — Vol 51,660 | 最新价 $0.47 | OI 22723→48287 (ΔOI +25564张) | ΔOI/Volume 49.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增25564张（+112.5% vs前日OI），连续性待观察（方向未知）
12-11 140.0C — Vol 36,741 | 最新价 $1.56 | OI 20124→41055 (ΔOI +20931张) | ΔOI/Volume 57.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增20931张（+104.0% vs前日OI），连续性待观察（方向未知）
12-11 145.0C — Vol 21,551 | 最新价 $0.80 | OI 6276→23312 (ΔOI +17036张) | ΔOI/Volume 79.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增17036张（+271.4% vs前日OI），连续性待观察（方向未知）
12-09 225.0C — Vol 15,575（Yahoo补） | 最新价 $0.01 | OI 153→15636 (ΔOI +15483张) | ΔOI/Volume 99.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增15483张（+10119.6% vs前日OI），连续性待观察（方向未知）
12-09 120.0P — Vol 38,691 | 最新价 $0.38 | OI 4013→18315 (ΔOI +14302张) | ΔOI/Volume 37.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增14302张（+356.4% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 93,316 张（Put 14,302 / Call 79,014），跨 2 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 268.4k / P 186.3k，今日成交量: C 556.3k / P 424.9k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 100.8%，预期波动 ±0.0%，Max Pain 131
Top ΔOI: C 225 +15,483 ｜ P 120 +14,302 ｜ C 140 +14,093

📆 Forward Expiration Structure

12-11  C +168.8k / P +89.9k ｜ Activity HIGH ｜ 2D
12-14  C +25.5k / P +18.5k ｜ Activity HIGH ｜ 5D
12-16  C +13.2k / P +16.0k ｜ Activity HIGH ｜ 7D
12-18  C +31.9k / P -34.1k ｜ Activity MEDIUM △ ｜ 9D

📆 12-11 Forward Structure
存量OI: C 604.3k / P 364.5k，今日变化ΔOI: C +168.8k / P +89.9k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 100.0%，净 delta 敞口 2.1M shares
Top ΔOI: C 150 +25,564 ｜ C 140 +20,931 ｜ C 145 +17,036
仓位参考: Max Pain 138 ｜ Call Wall 140（+7.5%，弱）（OI 41.1k） ｜ Put Wall 125（-4.0%，弱）（OI 21.3k）
量化解读： 存量 Call 重｜ATM IV 100.0%｜历史 Rank 94%（近端代理）｜IV/RV 0.81×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 2,141,172 股

📆 12-14 Forward Structure
存量OI: C 56.8k / P 32.3k，今日变化ΔOI: C +25.5k / P +18.5k，平值价格ATM: C $5.81 / P $5.83 ｜ ATM IV 87.3%，净 delta 敞口 196k shares
Top ΔOI: C 140 +4,284 ｜ C 130 +3,297 ｜ P 125 +2,925
仓位参考: Max Pain 135 ｜ Call Wall 140（+7.5%，弱）（OI 4.9k） ｜ Put Wall 130（-0.2%，弱）（OI 4.2k）
量化解读： 存量 Call 重｜ATM IV 87.3%｜历史 Rank 94%（近端代理）｜IV/RV 0.71×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 196,124 股

📆 12-16 Forward Structure
存量OI: C 29.1k / P 21.0k，今日变化ΔOI: C +13.2k / P +16.0k，平值价格ATM: C $6.59 / P $6.58 ｜ ATM IV 86.1%，净 delta 敞口 -97k shares
Top ΔOI: P 125 +5,395 ｜ C 150 +4,812 ｜ P 100 +2,797
仓位参考: Max Pain 133 ｜ Put Wall 125（-4.0%）（OI 5.6k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 86.1%｜历史 Rank 94%（近端代理）｜IV/RV 0.70×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 96,964 股

12-18（MEDIUM △）Top ΔOI: 170C -30,269 ｜ 200P -19,078
12-18（MEDIUM △）仓位参考: Max Pain 160 ｜ Call Wall 130（-0.2%，弱）（OI 30.9k） ｜ Put Wall 120（-7.9%，弱）（OI 68.3k）

📅 事件差分（观察，非因果）: 12-11（2D）ATM IV 100.0% vs 12-14 87.3%（差 +12.7pp）——覆盖 成屋销售、美联储利率决议、Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime RANGE | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-09/NVDA_morning.json