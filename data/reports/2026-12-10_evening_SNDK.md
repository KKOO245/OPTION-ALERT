# 期权晚报 2026-12-10（快照 16:40 ET）

📊 市场环境

SPY $703.50 ｜ QQQ $632.60
VIX 26.23 ↑26.5%（5D +42.1%） ｜ Vol Regime: STRESS
CNN 恐惧贪婪 24.1（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-10 21:40） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周四 12-10 08:30　【高】Core Inflation Rate MoM　预测 0.2 ｜ 实际 0.2 ｜ 前值 0.3　✅ 今日已公布
- 周四 12-10 08:30　【高】Core Inflation Rate YoY　预测 2.9 ｜ 实际 2.9 ｜ 前值 2.6　✅ 今日已公布
- 周四 12-10 08:30　【高】Inflation Rate MoM　预测 -0.1 ｜ 实际 -0.1 ｜ 前值 0.4　✅ 今日已公布
- 周四 12-10 08:30　【高】Inflation Rate YoY　预测 3.7 ｜ 实际 3.7 ｜ 前值 3.7　✅ 今日已公布

🔍 重点速览
🔴 **事件差分**: 12-11（1D）ATM IV 141.4% vs 12-18 122.5%（差 +18.9pp），覆盖 Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🔴 **Gamma Regime 切换**: POSITIVE → NEGATIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）
🔴 **Vol Regime 升档**: ELEVATED → STRESS（vol_regime_v1）
   ⇒ 波动环境升档仅作环境标签，不判方向、不参与 Gate


## SNDK---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SNDK: 今开 91.34 → 收盘 85.43（-6.5%） ｜ 今日高 96.30 ｜ 低 84.92 ｜ 昨收 93.42 → 收盘 85.43（-8.6%）
Target 等待验证: 3D 收盘涨跌 <= -0.02（3D） — PENDING（评估日 ≈ 2026-12-15，窗口结束前不做对错判定）

Options: P/C成交量 0.51 | OI比 0.62 | ATM IV 141.4% | Skew 12.3pp | Term 0.74 | ExpMove ±6.0%（近端） | Rank 87%
量化视角： IV 历史高位（Rank 87%，期权偏贵）｜期限结构倒挂（Term 0.74，近月 IV 高于远月）｜保护溢价显著（Skew 12.3pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.62）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.51×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.62×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-11（1D）±6.0% ｜ 12-18（8D）±14.5% ｜ 12-24（14D）±17.4% ｜ 12-31（21D）±20.4%
   ⇒ IV–VIX Spread: +115.2pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -15,687,035 | GEX Change vs 上次快照 -37,322,108 | Flip: Primary Flip: 88.24（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 1038 / LOW 833 / INVALID 761
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 88.24（全链重定价，覆盖 99%）
最近结构参考: Flip 88（现价低于该位 3.2%）
量化视角： 负 Gamma（1569万，无历史分位）｜由正转负（3732万）｜现价位于 Flip 下方 3.19%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 92（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 88（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 90.0C — Vol 16,364 | 最新价 $6.32 | OI 3781→6304 (ΔOI +2523张) | ΔOI/Volume 15.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2523张（+66.7% vs前日OI），连续性待观察（方向未知）
12-18 75.0P — Vol 2,875 | 最新价 $1.35 | OI 43789→45482 (ΔOI +1693张) | ΔOI/Volume 58.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1693张（+3.9% vs前日OI），连续性待观察（方向未知）
12-11 95.0C — Vol 16,690 | 最新价 $3.88 | OI 9133→10612 (ΔOI +1479张) | ΔOI/Volume 8.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1479张（+16.2% vs前日OI），连续性待观察（方向未知）
12-11 85.0P — Vol 3,231 | 最新价 $1.35 | OI 6327→7526 (ΔOI +1199张) | ΔOI/Volume 37.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1199张（+18.9% vs前日OI），连续性待观察（方向未知）
12-18 80.0P — Vol 3,593 | 最新价 $2.30 | OI 6596→7554 (ΔOI +958张) | ΔOI/Volume 26.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增958张（+14.5% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 7,852 张（Put 3,850 / Call 4,002），跨 2 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $1M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-11  C +23.7k / P +8.8k ｜ Activity HIGH ｜ 1D
12-18  C +7.8k / P +4.5k ｜ Activity MEDIUM △ ｜ 8D
12-24  C +1.9k / P +3.2k ｜ Activity HIGH ｜ 14D
12-31  C +1.6k / P +0.5k ｜ Activity HIGH ｜ 21D

📆 12-11 Forward Structure
存量OI: C 187.8k / P 116.7k，今日变化ΔOI: C +23.7k / P +8.8k，平值价格ATM: C $2.73 / P $2.42 ｜ ATM IV 141.4%，净 delta 敞口 -105k shares
Top ΔOI: C 90 +3,823 ｜ C 92 +2,808
仓位参考: Max Pain 92 ｜ Call Wall 90（+5.3%，弱）（OI 10.1k） ｜ Put Wall 80（-6.4%）（OI 14.6k）
量化解读： 存量 Call 重｜ATM IV 141.4%｜历史 Rank 87%（近端代理）｜IV/RV 0.17×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 105,193 股

12-18（MEDIUM △）Top ΔOI: 105C +4,565 ｜ 85P +1,578
12-18（MEDIUM △）仓位参考: Max Pain 100 ｜ Call Wall 90（+5.3%，弱）（OI 7.2k） ｜ Put Wall 87.5（+2.4%，弱）（OI 19.0k）

📆 12-24 Forward Structure
存量OI: C 47.5k / P 35.1k，今日变化ΔOI: C +1.9k / P +3.2k，平值价格ATM: C $7.70 / P $7.21 ｜ ATM IV 111.6%，净 delta 敞口 14k shares
仓位参考: Max Pain 100 ｜ Put Wall 87.5（+2.4%，弱）（OI 1.6k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 111.6%｜历史 Rank 87%（近端代理）｜IV/RV 0.14×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 13,627 股

📆 12-31 Forward Structure
存量OI: C 53.2k / P 30.9k，今日变化ΔOI: C +1.6k / P +0.5k，平值价格ATM: C $8.86 / P $8.53 ｜ ATM IV 105.9%，净 delta 敞口 28k shares
Top ΔOI: C 120 -788 ｜ P 85 +507 ｜ C 102 +444
仓位参考: Max Pain 95 ｜ Put Wall 80（-6.4%，弱）（OI 1.6k）
量化解读： 存量 Call 重｜ATM IV 105.9%｜历史 Rank 87%（近端代理）｜IV/RV 0.13×（近似）｜净 delta 敞口 正 28,079 股

📅 事件差分（观察，非因果）: 12-11（1D）ATM IV 141.4% vs 12-18 122.5%（差 +18.9pp）——覆盖 Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 1（? put_buy_confirmation）
验证状态: N=118 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=118）
环境: Vol STRESS（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-10/SNDK_evening.json