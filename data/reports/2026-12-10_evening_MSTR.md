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
🔴 **事件差分**: 12-11（1D）ATM IV 124.9% vs 12-18 109.0%（差 +15.8pp），覆盖 Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🔴 **Vol Regime 升档**: ELEVATED → STRESS（vol_regime_v1）
   ⇒ 波动环境升档仅作环境标签，不判方向、不参与 Gate
🟡 **近现价集中开仓**: 12-11 65P ΔOI -3,825（距现价 +1.0%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## MSTR---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
MSTR: 今开 67.70 → 收盘 64.33（-5.0%） ｜ 今日高 69.13 ｜ 低 63.50 ｜ 昨收 70.10 → 收盘 64.33（-8.2%）
Target 等待验证: 3D 收盘涨跌 <= -0.02（3D） — PENDING（评估日 ≈ 2026-12-15，窗口结束前不做对错判定）

Options: P/C成交量 0.51 | OI比 0.76 | ATM IV 124.9% | Skew 5.2pp | Term 0.78 | ExpMove ±5.3%（近端） | Rank 91%
量化视角： IV 历史高位（Rank 91%，期权偏贵）｜期限结构倒挂（Term 0.78，近月 IV 高于远月）｜保护溢价中性（Skew 5.2pp）｜存量 Call 偏重（OI比 0.76）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.51×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.76×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-11（1D）±5.3% ｜ 12-18（8D）±13.0% ｜ 12-24（14D）±16.3% ｜ 12-31（21D）±18.5%
   ⇒ IV–VIX Spread: +98.7pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -24,260,982 | GEX Change vs 上次快照 -24,140,740 | Flip: Primary Flip: 66.42（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 507 / LOW 283 / INVALID 378
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 66.42（全链重定价，覆盖 100%）
最近结构参考: Flip 66（现价低于该位 3.1%）
量化视角： 负 Gamma（2426万，无历史分位）｜负 Gamma 加深（2414万）｜现价位于 Flip 下方 3.14%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 69（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 66（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 65.0C — Vol 5,866 | 最新价 $6.09 | OI 3282→7009 (ΔOI +3727张) | ΔOI/Volume 63.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3727张（+113.6% vs前日OI），连续性待观察（方向未知）
12-11 55.0P — Vol 3,370 | 最新价 $0.10 | OI 9262→11714 (ΔOI +2452张) | ΔOI/Volume 72.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2452张（+26.5% vs前日OI），连续性待观察（方向未知）
12-11 40.0P — Vol 484 | 最新价 $0.03 | OI 6313→8211 (ΔOI +1898张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1898张（+30.1% vs前日OI），连续性待观察（方向未知）
12-11 78.0C — Vol 8,287 | 最新价 $0.48 | OI 4330→5813 (ΔOI +1483张) | ΔOI/Volume 17.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1483张（+34.2% vs前日OI），连续性待观察（方向未知）
01-08 45.0P — Vol 603 | 最新价 $1.05 | OI 672→1842 (ΔOI +1170张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1170张（+174.1% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 10,730 张（Put 5,520 / Call 5,210），跨 2 个期限｜有实质成本保护 1 档（权利金 >$1，买/卖方向不可观测）｜远端彩票/名义（3 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-11  C +5.6k / P -2.5k ｜ Activity MEDIUM △ ｜ 1D
12-18  C +4.9k / P +7.6k ｜ Activity MEDIUM △ ｜ 8D
12-24  C -0.3k / P +9.2k ｜ Activity HIGH ｜ 14D
12-31  C +0.8k / P +2.9k ｜ Activity HIGH ｜ 21D

📆 12-11 Forward Structure
存量OI: C 267.1k / P 203.3k，今日变化ΔOI: C +5.6k / P -2.5k，平值价格ATM: C $1.85 / P $1.55 ｜ ATM IV 124.9%，净 delta 敞口 -12k shares
Top ΔOI: P 65 -3,825 ｜ P 69 +2,489
仓位参考: Max Pain 69 ｜ Call Wall 69（+7.3%，弱）（OI 24.8k） ｜ Put Wall 60（-6.7%，弱）（OI 16.5k）
量化解读： 存量 Call 重｜ATM IV 124.9%｜历史 Rank 91%（近端代理）｜IV/RV 1.21×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 11,606 股

12-18（MEDIUM △）Top ΔOI: 67P +1,302 ｜ 60P +951
12-18（MEDIUM △）仓位参考: Max Pain 85 ｜ Put Wall 70（+8.8%，弱）（OI 17.4k）

📆 12-24 Forward Structure
存量OI: C 22.5k / P 50.5k，今日变化ΔOI: C -0.3k / P +9.2k，平值价格ATM: C $5.55 / P $4.92 ｜ ATM IV 102.6%，净 delta 敞口 -365k shares
Top ΔOI: P 67 +2,409 ｜ P 68 +1,985 ｜ P 60 +1,038
仓位参考: Max Pain 75 ｜ Call Wall 66（+2.6%，弱）（OI 2.5k） ｜ Put Wall 60（-6.7%，弱）（OI 4.9k）
量化解读： 存量 Put 重｜ATM IV 102.6%｜历史 Rank 91%（近端代理）｜IV/RV 1.00×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 365,444 股

📆 12-31 Forward Structure
存量OI: C 20.4k / P 44.7k，今日变化ΔOI: C +0.8k / P +2.9k，平值价格ATM: C $5.77 / P $6.12 ｜ ATM IV 98.7%，净 delta 敞口 -61k shares
Top ΔOI: P 50 +635 ｜ P 45 +577 ｜ P 55 +409
仓位参考: Max Pain 85 ｜ Call Wall 70（+8.8%，弱）（OI 0.7k）
量化解读： 存量 Put 重｜ATM IV 98.7%｜历史 Rank 91%（近端代理）｜IV/RV 0.96×（近似）｜净 delta 敞口 负 60,991 股

📅 事件差分（观察，非因果）: 12-11（1D）ATM IV 124.9% vs 12-18 109.0%（差 +15.8pp）——覆盖 Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 1（? put_buy_confirmation）
验证状态: N=118 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=118）
环境: Vol STRESS（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-10/MSTR_evening.json