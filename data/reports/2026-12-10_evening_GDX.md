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
🔴 **事件差分**: 12-11（1D）ATM IV 69.4% vs 12-14 46.7%（差 +22.8pp），覆盖 Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🔴 **Vol Regime 升档**: ELEVATED → STRESS（vol_regime_v1）
   ⇒ 波动环境升档仅作环境标签，不判方向、不参与 Gate
🟡 **近现价集中开仓**: 12-11 80P ΔOI +3,814（距现价 +1.9%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## GDX---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
GDX: 今开 82.28 → 收盘 78.49（-4.6%） ｜ 今日高 82.62 ｜ 低 78.42 ｜ 昨收 84.27 → 收盘 78.49（-6.9%）
Target 等待验证: 3D 收盘涨跌 <= -0.02（3D） — PENDING（评估日 ≈ 2026-12-15，窗口结束前不做对错判定）

Options: P/C成交量 0.22 | OI比 0.44 | ATM IV 69.4% | Skew 1.4pp | Term 0.70 | ExpMove ±2.8%（近端） | Rank 97%
量化视角： IV 历史高位（Rank 97%，期权偏贵）｜期限结构倒挂（Term 0.70，近月 IV 高于远月）｜保护溢价薄（Skew 1.4pp）｜存量 Call 偏重（OI比 0.44）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.22×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.44×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-11（1D）±2.8% ｜ 12-14（4D）±9.9% ｜ 12-16（6D）±6.3% ｜ 12-18（8D）±6.2%
   ⇒ IV–VIX Spread: +43.2pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -50,898,943 | GEX Change vs 上次快照 -34,449,827 | Flip: Primary Flip: 80.53（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 96%（带内） ｜ IV 有效性: VALID 657 / LOW 225 / INVALID 484
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 80.53（全链重定价，覆盖 96%）
Put Wall 75（现价高于该位 4.7%）
最近结构参考: Flip 81（现价低于该位 2.5%）
量化视角： 负 Gamma（5090万，无历史分位）｜负 Gamma 加深（3445万）｜现价位于 Flip 下方 2.53%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 75（Put Wall）；上方 80（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 81（全链重定价，覆盖 96%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 80.0P — Vol 2,277 | 最新价 $1.19 | OI 15046→15911 (ΔOI +865张) | ΔOI/Volume 38.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增865张（+5.8% vs前日OI），连续性待观察（方向未知）
12-18 77.0P — Vol 756 | 最新价 $0.62 | OI 4059→4872 (ΔOI +813张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增813张（+20.0% vs前日OI），连续性待观察（方向未知）
12-11 86.0C — Vol 696 | 最新价 $1.00 | OI 523→1181 (ΔOI +658张) | ΔOI/Volume 94.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增658张（+125.8% vs前日OI），连续性待观察（方向未知）
12-11 78.0P — Vol 358 | 最新价 $0.16 | OI 864→1417 (ΔOI +553张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增553张（+64.0% vs前日OI），连续性待观察（方向未知）
12-14 78.0P — Vol 5 | 最新价 $0.29 | OI 55→560 (ΔOI +505张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增505张（+918.2% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 3,394 张（Put 2,736 / Call 658），跨 3 个期限｜近端保护（4 档，距现价 ≤5%，权利金合计约 $0M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-11  C +4.9k / P +6.0k ｜ Activity HIGH ｜ 1D
12-14  C +0.7k / P +11 ｜ Activity HIGH ｜ 4D
12-16  C +0.2k / P +45 ｜ Activity HIGH ｜ 6D
12-18  C +13.6k / P +4.7k ｜ Activity HIGH ｜ 8D

📆 12-11 Forward Structure
存量OI: C 91.1k / P 40.3k，今日变化ΔOI: C +4.9k / P +6.0k，平值价格ATM: C $1.14 / P $1.07 ｜ ATM IV 69.4%，净 delta 敞口 -397k shares
Top ΔOI: P 80 +3,814 ｜ C 83 +1,707 ｜ C 85 +1,413
仓位参考: Max Pain 80 ｜ Call Wall 83（+5.7%，弱）（OI 5.5k） ｜ Put Wall 74（-5.7%，弱）（OI 6.0k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 69.4%｜历史 Rank 97%（近端代理）｜IV/RV 1.33×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 397,368 股

📆 12-14 Forward Structure
存量OI: C 1.7k / P 1.4k，今日变化ΔOI: C +0.7k / P +11，平值价格ATM: C $6.55 / P $1.25 ｜ ATM IV 46.7%，净 delta 敞口 8k shares
Top ΔOI: C 83 +531 ｜ P 80 -96 ｜ C 84 +72
仓位参考: Max Pain 82 ｜ Call Wall 83（+5.7%）（OI 0.6k） ｜ Put Wall 78（-0.6%）（OI 0.6k）
量化解读： 存量 Call 重｜ATM IV 46.7%｜历史 Rank 97%（近端代理）｜IV/RV 0.89×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 8,301 股

📆 12-16 Forward Structure
存量OI: C 3.0k / P 0.2k，今日变化ΔOI: C +0.2k / P +45，平值价格ATM: C $3.46 / P $1.50 ｜ ATM IV 52.1%，净 delta 敞口 -352 shares
Top ΔOI: C 84 +107 ｜ P 81 +31
仓位参考: Max Pain 79 ｜ Put Wall 78（-0.6%，弱）（OI 44）
量化解读： 存量 Call 重｜ATM IV 52.1%｜历史 Rank 97%（近端代理）｜IV/RV 0.99×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 352 股

📆 12-18 Forward Structure
存量OI: C 390.5k / P 381.4k，今日变化ΔOI: C +13.6k / P +4.7k，平值价格ATM: C $2.82 / P $2.07 ｜ ATM IV 55.5%，净 delta 敞口 -38k shares
Top ΔOI: C 85 +5,339 ｜ C 88 +2,398 ｜ P 78 +2,054
仓位参考: Max Pain 81 ｜ Call Wall 80（+1.9%，弱）（OI 14.4k） ｜ Put Wall 75（-4.4%，弱）（OI 59.4k）
量化解读： 存量两侧均衡｜ATM IV 55.5%｜历史 Rank 97%（近端代理）｜IV/RV 1.06×（近似）｜净 delta 敞口 负 38,220 股

📅 事件差分（观察，非因果）: 12-11（1D）ATM IV 69.4% vs 12-14 46.7%（差 +22.8pp）——覆盖 Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 1（? put_buy_confirmation）
验证状态: N=118 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=118）
环境: Vol STRESS（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-10/GDX_evening.json