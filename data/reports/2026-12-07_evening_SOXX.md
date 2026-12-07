# 期权晚报 2026-12-07（快照 16:40 ET）

📊 市场环境

SPY $721.14 ｜ QQQ $644.16
VIX 23.26 ↑7.3%（5D +5.9%） ｜ Vol Regime: ELEVATED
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
🟡 **事件差分**: 12-11 ATM IV 84.6% vs 12-18 72.3%（差 +12.3pp）
   ⇒ 覆盖事件的期限隐含波动相对相邻期限偏高（观察，非因果）
🟡 **近现价集中开仓**: 12-11 134P ΔOI -7,731（距现价 +1.6%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-11 134P ΔOI -7,731 占该期限总 OI 17.4%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## SOXX

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SOXX: 今开 132.18 → 收盘 131.86（-0.2%） ｜ 今日高 132.95 ｜ 低 129.72 ｜ 昨收 137.60 → 收盘 131.86（-4.2%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-14，窗口结束前不做对错判定）

Options: P/C成交量 1.30 | OI比 1.77 | ATM IV 84.6% | Skew 12.6pp | Term 0.72 | ExpMove ±7.2%（近端） | Rank 98%
量化视角： IV 历史高位（Rank 98%，期权偏贵）｜期限结构倒挂（Term 0.72，近月 IV 高于远月）｜保护溢价显著（Skew 12.6pp，Put 明显贵于 Call）｜当日成交偏 Put（P/C量 1.30）——观察点，非方向信号
   ⇒ Put/Call Volume: 1.30×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 1.77×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 12-11（4D）±7.2% ｜ 12-18（11D）±9.6% ｜ 12-24（17D）±15.1% ｜ 12-31（24D）±12.8%
   ⇒ IV–VIX Spread: +61.3pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -25,521,751 | GEX Change vs 上次快照 4,759,908 | Flip: Primary Flip: 139.13（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 667 / LOW 336 / INVALID 501
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 139.13（全链重定价，覆盖 100%）
Put Wall 125（弱结构｜现价高于该位 5.5%）
最近结构参考: Flip 139（现价低于该位 5.2%）
量化视角： 负 Gamma（2552万，无历史分位）｜负 Gamma 缓解（+476万）｜现价位于 Flip 下方 5.23%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 125（Put Wall，弱结构）；上方 140（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 139（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 130.0P — Vol 4,060 | 最新价 $5.73 | OI 14856→16360 (ΔOI +1504张) | ΔOI/Volume 37.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1504张（+10.1% vs前日OI），连续性待观察（方向未知）
12-11 137.0P — Vol 7 | 最新价 $7.77 | OI 529→1530 (ΔOI +1001张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1001张（+189.2% vs前日OI），连续性待观察（方向未知）
12-11 130.0P — Vol 498 | 最新价 $3.50 | OI 414→1110 (ΔOI +696张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增696张（+168.1% vs前日OI），连续性待观察（方向未知）
12-11 120.0P — Vol 475 | 最新价 $1.10 | OI 4725→5224 (ΔOI +499张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增499张（+10.6% vs前日OI），值得跟踪（方向未知）
12-31 141.0C — Vol 13 | 最新价 $4.45 | OI 15→472 (ΔOI +457张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增457张（+3046.7% vs前日OI），值得跟踪（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 4,157 张（Put 3,700 / Call 457），跨 3 个期限｜近端保护（3 档，距现价 ≤5%，权利金合计约 $2M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-11  C +0.9k / P -4.7k ｜ Activity HIGH ｜ 4D
12-18  C -4.0k / P +0.3k ｜ Activity HIGH ｜ 11D
12-24  C +0.3k / P +0.6k ｜ Activity HIGH ｜ 17D
12-31  C +1.2k / P +0.7k ｜ Activity HIGH ｜ 24D

📆 12-11 Forward Structure
存量OI: C 16.1k / P 28.5k，今日变化ΔOI: C +0.9k / P -4.7k，平值价格ATM: C $4.62 / P $4.90 ｜ ATM IV 84.6%，净 delta 敞口 305k shares
Top ΔOI: P 134 -7,731 ｜ P 137 +1,001 ｜ P 130 +696
仓位参考: Max Pain 140 ｜ Call Wall 135（+2.4%）（OI 2.6k） ｜ Put Wall 134（+1.6%，弱）（OI 2.3k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 84.6%｜历史 Rank 98%（近端代理）｜IV/RV 1.00×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 305,383 股

📆 12-18 Forward Structure
存量OI: C 306.5k / P 203.0k，今日变化ΔOI: C -4.0k / P +0.3k，平值价格ATM: C $6.10 / P $6.60 ｜ ATM IV 72.3%，净 delta 敞口 -76k shares
Top ΔOI: C 155 -3,910 ｜ P 125 -2,235 ｜ P 130 +1,504
仓位参考: Max Pain 145 ｜ Put Wall 125（-5.2%，弱）（OI 24.3k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 72.3%｜历史 Rank 98%（近端代理）｜IV/RV 0.85×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 76,150 股

📆 12-24 Forward Structure
存量OI: C 18.0k / P 15.5k，今日变化ΔOI: C +0.3k / P +0.6k，平值价格ATM: C $12.40 / P $7.55 ｜ ATM IV 62.2%，净 delta 敞口 -7k shares
Top ΔOI: C 130 +401 ｜ P 137 +273 ｜ P 140 +218
仓位参考: Max Pain 131 ｜ Call Wall 131（-0.7%）（OI 10.0k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 62.2%｜历史 Rank 98%（近端代理）｜IV/RV 0.73×（近似）｜净 delta 敞口 负 7,047 股

📆 12-31 Forward Structure
存量OI: C 14.8k / P 21.1k，今日变化ΔOI: C +1.2k / P +0.7k，平值价格ATM: C $8.50 / P $8.34 ｜ ATM IV 64.5%，净 delta 敞口 22k shares
Top ΔOI: C 141 +457 ｜ C 140 +281 ｜ P 127 +193
仓位参考: Max Pain 140 ｜ Call Wall 140（+6.2%，弱）（OI 3.2k） ｜ Put Wall 135（+2.4%）（OI 15.5k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 64.5%｜历史 Rank 98%（近端代理）｜IV/RV 0.76×（近似）｜净 delta 敞口 正 21,822 股

📅 事件差分（观察，非因果）: 12-11（4D）ATM IV 84.6% vs 12-18 72.3%（差 +12.3pp）——覆盖 成屋销售、美联储利率决议、Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime RANGE | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-07/SOXX_evening.json