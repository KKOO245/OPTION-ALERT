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
🔴 **Gamma Regime 切换**: NEGATIVE → POSITIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）
🟡 **事件差分**: 12-11 ATM IV 106.6% vs 12-18 95.4%（差 +11.3pp）
   ⇒ 覆盖事件的期限隐含波动相对相邻期限偏高（观察，非因果）
🟡 **近现价集中开仓**: 12-11 99C ΔOI +6,207（距现价 +0.5%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## COIN

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
COIN: 今开 90.48 → 收盘 98.55（+8.9%） ｜ 今日高 99.35 ｜ 低 90.32 ｜ 昨收 91.32 → 收盘 98.55（+7.9%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-14，窗口结束前不做对错判定）

Options: P/C成交量 0.70 | OI比 0.84 | ATM IV 106.6% | Skew 12.4pp | Term 0.78 | ExpMove ±8.9%（近端） | Rank 89%
量化视角： IV 历史高位（Rank 89%，期权偏贵）｜期限结构倒挂（Term 0.78，近月 IV 高于远月）｜保护溢价显著（Skew 12.4pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.84）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.70×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.84×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-11（4D）±8.9% ｜ 12-18（11D）±13.3% ｜ 12-24（17D）±6.8% ｜ 12-31（24D）±17.7%
   ⇒ IV–VIX Spread: +83.4pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 2,431,363 | GEX Change vs 上次快照 3,521,658 | Flip: Primary Flip: 96.27（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 421 / LOW 235 / INVALID 334
结构观察区: Primary Flip 96.27（全链重定价，覆盖 100%）
最近结构参考: Flip 96（现价高于该位 2.4%）
量化视角： 正 Gamma（243万，无历史分位）｜由负转正（+352万）｜现价位于 Flip 上方 2.37%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 96（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 96（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 85.0P — Vol 822 | 最新价 $0.67 | OI 1125→7815 (ΔOI +6690张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6690张（+594.7% vs前日OI），连续性待观察（方向未知）
12-11 99.0C — Vol 742 | 最新价 $4.20 | OI 198→6405 (ΔOI +6207张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6207张（+3134.8% vs前日OI），连续性待观察（方向未知）
12-11 95.0C — Vol 1,905 | 最新价 $6.43 | OI 175→6221 (ΔOI +6046张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6046张（+3454.9% vs前日OI），连续性待观察（方向未知）
12-11 89.0P — Vol 444 | 最新价 $1.33 | OI 99→5289 (ΔOI +5190张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5190张（+5242.4% vs前日OI），连续性待观察（方向未知）
12-11 100.0C — Vol 5,092 | 最新价 $3.75 | OI 2403→7561 (ΔOI +5158张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5158张（+214.7% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 29,291 张（Put 11,880 / Call 17,411），跨 1 个期限｜有实质成本保护 1 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-11  C +39.7k / P +18.9k ｜ Activity HIGH ｜ 4D
12-18  C +4.7k / P +1.1k ｜ Activity HIGH ｜ 11D
12-24  C +0.6k / P -0.3k ｜ Activity HIGH ｜ 17D
12-31  C +1.4k / P +1.6k ｜ Activity HIGH ｜ 24D

📆 12-11 Forward Structure
存量OI: C 63.4k / P 53.0k，今日变化ΔOI: C +39.7k / P +18.9k，平值价格ATM: C $4.20 / P $4.60 ｜ ATM IV 106.6%，净 delta 敞口 1.8M shares
Top ΔOI: P 85 +6,690 ｜ C 99 +6,207 ｜ C 95 +6,046
仓位参考: Max Pain 96 ｜ Call Wall 100（+1.5%，弱）（OI 7.6k） ｜ Put Wall 101（+2.5%，弱）（OI 5.6k）
量化解读： 存量 Call 重｜ATM IV 106.6%｜历史 Rank 89%（近端代理）｜IV/RV 1.59×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 1,794,943 股

📆 12-18 Forward Structure
存量OI: C 150.7k / P 68.4k，今日变化ΔOI: C +4.7k / P +1.1k，平值价格ATM: C $6.23 / P $6.93 ｜ ATM IV 95.4%，净 delta 敞口 257k shares
Top ΔOI: C 100 +1,298 ｜ C 94 +973 ｜ C 90 +949
仓位参考: Max Pain 125 ｜ Call Wall 100（+1.5%，弱）（OI 2.9k） ｜ Put Wall 100（+1.5%，弱）（OI 3.0k）
量化解读： 存量 Call 重｜ATM IV 95.4%｜历史 Rank 89%（近端代理）｜IV/RV 1.43×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 256,668 股

📆 12-24 Forward Structure
存量OI: C 8.2k / P 6.6k，今日变化ΔOI: C +0.6k / P -0.3k，平值价格ATM: C $6.65 / P $0.00 ｜ ATM IV 92.2%，净 delta 敞口 22k shares
Top ΔOI: C 95 +136
仓位参考: Max Pain 105 ｜ Call Wall 105（+6.5%，弱）（OI 0.7k） ｜ Put Wall 90（-8.7%，弱）（OI 1.0k）
量化解读： 存量 Call 重｜ATM IV 92.2%｜历史 Rank 89%（近端代理）｜IV/RV 1.38×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 21,766 股

📆 12-31 Forward Structure
存量OI: C 6.8k / P 17.8k，今日变化ΔOI: C +1.4k / P +1.6k，平值价格ATM: C $8.02 / P $9.45 ｜ ATM IV 86.0%，净 delta 敞口 34k shares
Top ΔOI: C 95 +402
仓位参考: Max Pain 110 ｜ Call Wall 95（-3.6%，弱）（OI 0.4k）
量化解读： 存量 Put 重｜ATM IV 86.0%｜历史 Rank 89%（近端代理）｜IV/RV 1.29×（近似）｜净 delta 敞口 正 34,008 股

📅 事件差分（观察，非因果）: 12-11（4D）ATM IV 106.6% vs 12-18 95.4%（差 +11.3pp）——覆盖 成屋销售、美联储利率决议、Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-07/COIN_evening.json