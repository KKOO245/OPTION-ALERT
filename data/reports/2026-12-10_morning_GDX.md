# 期权晨报 2026-12-10（快照 10:20 ET）

📊 市场环境

SPY $702.34 ｜ QQQ $632.60
VIX 21.64 ↑4.4%（5D +17.2%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 24.1（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-10 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周四 12-10 08:30　【高】Core Inflation Rate MoM　预测 0.2 ｜ 实际 0.2 ｜ 前值 0.3　✅ 今日已公布
- 周四 12-10 08:30　【高】Core Inflation Rate YoY　预测 2.9 ｜ 实际 2.9 ｜ 前值 2.6　✅ 今日已公布
- 周四 12-10 08:30　【高】Inflation Rate MoM　预测 -0.1 ｜ 实际 -0.1 ｜ 前值 0.4　✅ 今日已公布
- 周四 12-10 08:30　【高】Inflation Rate YoY　预测 3.7 ｜ 实际 3.7 ｜ 前值 3.7　✅ 今日已公布

🔍 重点速览
🔴 **事件差分**: 12-11（1D）ATM IV 66.9% vs 12-14 48.7%（差 +18.1pp），覆盖 Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🔴 **Gamma Regime 切换**: POSITIVE → NEGATIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）
🟡 **近现价集中开仓**: 12-11 80P ΔOI +3,814（距现价 -0.1%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## GDX---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
GDX  昨收 84.27 → 今开 82.28（-2.4%） | 较昨收变动（含盘初走势） ｜ 今日高 82.62 ｜ 低 79.71

Options: P/C成交量 1.81 | OI比 0.44 | ATM IV 66.9% | Skew -8.1pp | Term 0.70 | ExpMove ±3.2%（近端） | Rank 96%
量化视角： IV 历史高位（Rank 96%，期权偏贵）｜期限结构倒挂（Term 0.70，近月 IV 高于远月）｜Put 保护异常便宜（Skew -8.1pp，Put IV < Call IV）｜⚠️ 重点观察：存量 Call 重（OI比 0.44）+ 当日成交偏 Put（P/C量 1.81）——结构背离，买/卖方向不可观测——观察点，非方向信号
   ⇒ Put/Call Volume: 1.81×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 0.44×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-11（1D）±3.2% ｜ 12-14（4D）±4.4% ｜ 12-16（6D）±8.6% ｜ 12-18（8D）±6.6%
   ⇒ IV–VIX Spread: +45.2pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -16,449,116 | GEX Change vs 上次快照 -92,220,051 | Flip: Primary Flip: 80.68（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 96%（带内） ｜ IV 有效性: VALID 659 / LOW 220 / INVALID 487
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 80.68（全链重定价，覆盖 96%）
Put Wall 75（现价高于该位 6.8%）
最近结构参考: Flip 81（现价低于该位 0.7%）
量化视角： 负 Gamma（1645万，无历史分位）｜由正转负（9222万）｜现价位于 Flip 下方 0.70%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 75（Put Wall）；上方 80（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 81（全链重定价，覆盖 96%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 85.0C — Vol 1,928 | 最新价 $2.65 | OI 25492→30831 (ΔOI +5339张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5339张（+20.9% vs前日OI），连续性待观察（方向未知）
12-11 80.0P — Vol 5,164 | 最新价 $0.34 | OI 1914→5728 (ΔOI +3814张) | ΔOI/Volume 73.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3814张（+199.3% vs前日OI），连续性待观察（方向未知）
12-18 88.0C — Vol 3,742 | 最新价 $1.45 | OI 3190→5588 (ΔOI +2398张) | ΔOI/Volume 64.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2398张（+75.2% vs前日OI），连续性待观察（方向未知）
12-18 78.0P — Vol 3,468 | 最新价 $0.81 | OI 5752→7806 (ΔOI +2054张) | ΔOI/Volume 59.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2054张（+35.7% vs前日OI），连续性待观察（方向未知）
12-18 95.0C — Vol 3,740 | 最新价 $0.29 | OI 28102→29918 (ΔOI +1816张) | ΔOI/Volume 48.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1816张（+6.5% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 15,421 张（Put 5,868 / Call 9,553），跨 2 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-11  C +4.9k / P +6.0k ｜ Activity MEDIUM △ ｜ 1D
12-14  C +0.7k / P +11 ｜ Activity HIGH ｜ 4D
12-16  C +0.2k / P +45 ｜ Activity HIGH ｜ 6D
12-18  C +13.6k / P +4.7k ｜ Activity MEDIUM △ ｜ 8D

📆 12-11 Forward Structure
存量OI: C 91.1k / P 40.3k，今日变化ΔOI: C +4.9k / P +6.0k，平值价格ATM: C $1.40 / P $1.16 ｜ ATM IV 66.9%，净 delta 敞口 -251k shares
Top ΔOI: P 80 +3,814 ｜ C 83 +1,707 ｜ C 85 +1,413
仓位参考: Max Pain 80 ｜ Call Wall 84（+4.9%，弱）（OI 25.7k） ｜ Put Wall 80（-0.1%，弱）（OI 5.7k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 66.9%｜历史 Rank 96%（近端代理）｜IV/RV 1.28×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 250,540 股

📆 12-14 Forward Structure
存量OI: C 1.7k / P 1.4k，今日变化ΔOI: C +0.7k / P +11，平值价格ATM: C $2.28 / P $1.28 ｜ ATM IV 48.7%，净 delta 敞口 16k shares
Top ΔOI: C 83 +531 ｜ P 80 -96 ｜ C 84 +72
仓位参考: Max Pain 82 ｜ Call Wall 83（+3.6%）（OI 0.6k） ｜ Put Wall 78（-2.6%）（OI 0.6k）
量化解读： 存量 Call 重｜ATM IV 48.7%｜历史 Rank 96%（近端代理）｜IV/RV 0.93×（近似）｜净 delta 敞口 正 16,137 股

📆 12-16 Forward Structure
存量OI: C 3.0k / P 0.2k，今日变化ΔOI: C +0.2k / P +45，平值价格ATM: C $5.15 / P $1.75 ｜ ATM IV 50.2%，净 delta 敞口 1k shares
Top ΔOI: C 84 +107 ｜ P 81 +31
仓位参考: Max Pain 79 ｜ Call Wall 84（+4.9%）（OI 2.2k） ｜ Put Wall 78（-2.6%，弱）（OI 44）
量化解读： 存量 Call 重｜ATM IV 50.2%｜历史 Rank 96%（近端代理）｜IV/RV 0.96×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 1,374 股

12-18（MEDIUM △）Top ΔOI: 85C +5,339 ｜ 88C +2,398
12-18（MEDIUM △）仓位参考: Max Pain 81 ｜ Call Wall 85（+6.1%，弱）（OI 30.8k） ｜ Put Wall 75（-6.4%，弱）（OI 59.4k）

📅 事件差分（观察，非因果）: 12-11（1D）ATM IV 66.9% vs 12-14 48.7%（差 +18.1pp）——覆盖 Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 1（? put_buy_confirmation）
验证状态: N=118 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=118）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-10/GDX_morning.json