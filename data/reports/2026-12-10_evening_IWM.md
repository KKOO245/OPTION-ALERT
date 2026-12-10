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
🔴 **Vol Regime 升档**: ELEVATED → STRESS（vol_regime_v1）
   ⇒ 波动环境升档仅作环境标签，不判方向、不参与 Gate
🟡 **近现价集中开仓**: 12-11 277C ΔOI +18,138（距现价 +4.9%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## IWM---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
IWM: 今开 269.73 → 收盘 264.13（-2.1%） ｜ 今日高 270.50 ｜ 低 263.90 ｜ 昨收 272.44 → 收盘 264.13（-3.1%）
Target 等待验证: 3D 收盘涨跌 <= -0.02（3D） — PENDING（评估日 ≈ 2026-12-15，窗口结束前不做对错判定）

Options: P/C成交量 1.34 | OI比 1.57 | ATM IV 30.6% | Skew -5.7pp | Term 0.76 | ExpMove ±1.3%（近端） | Rank 62%
量化视角： IV 中性（Rank 62%）｜期限结构倒挂（Term 0.76，近月 IV 高于远月）｜Put 保护异常便宜（Skew -5.7pp，Put IV < Call IV）｜当日成交偏 Put（P/C量 1.34）——观察点，非方向信号
   ⇒ Put/Call Volume: 1.34×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 1.57×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 12-11（1D）±1.3% ｜ 12-14（4D）±1.9% ｜ 12-15（5D）±2.4% ｜ 12-16（6D）±2.7%
   ⇒ IV–VIX Spread: +4.4pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -1,284,722,302 | GEX Change vs 上次快照 -105,710,690 | Flip: Primary Flip: 276.28（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 88%（带内） ｜ IV 有效性: VALID 1167 / LOW 264 / INVALID 1325
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 276.28（全链重定价，覆盖 88%）
Put Wall 260（弱结构｜现价高于该位 1.6%）
最近结构参考: Put Wall 260（现价高于该位 1.6%）
量化视角： 负 Gamma（12.85亿，无历史分位）｜负 Gamma 加深（1.06亿）｜现价位于 Flip 下方 4.40%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 260（Put Wall，弱结构）；上方 271（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 276（全链重定价，覆盖 88%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 220.0P — Vol 2,015 | 最新价 $0.07 | OI 46311→53944 (ΔOI +7633张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增7633张（+16.5% vs前日OI），值得跟踪（方向未知）
12-11 273.0C — Vol 17,439 | 最新价 $1.98 | OI 4796→11417 (ΔOI +6621张) | ΔOI/Volume 38.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6621张（+138.1% vs前日OI），连续性待观察（方向未知）
12-18 275.0C — Vol 14,152 | 最新价 $2.19 | OI 41404→47765 (ΔOI +6361张) | ΔOI/Volume 45.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6361张（+15.4% vs前日OI），连续性待观察（方向未知）
12-31 280.0C — Vol 9,961 | 最新价 $1.83 | OI 4722→10782 (ΔOI +6060张) | ΔOI/Volume 60.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6060张（+128.3% vs前日OI），连续性待观察（方向未知）
12-11 262.0P — Vol 4,753 | 最新价 $0.14 | OI 8874→14208 (ΔOI +5334张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5334张（+60.1% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 32,009 张（Put 12,967 / Call 19,042），跨 3 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-11  C +45.6k / P +12.8k ｜ Activity HIGH ｜ 1D
12-14  C +3.4k / P +1.6k ｜ Activity HIGH ｜ 4D
12-15  C +1.8k / P +1.9k ｜ Activity HIGH ｜ 5D
12-16  C +1.1k / P +0.9k ｜ Activity HIGH ｜ 6D

📆 12-11 Forward Structure
存量OI: C 153.4k / P 200.2k，今日变化ΔOI: C +45.6k / P +12.8k，平值价格ATM: C $1.86 / P $1.65 ｜ ATM IV 31.4%，净 delta 敞口 -1.3M shares
Top ΔOI: C 277 +18,138 ｜ P 259 -6,741 ｜ C 276 +6,011
仓位参考: Max Pain 272 ｜ Call Wall 277（+4.9%）（OI 28.5k） ｜ Put Wall 262（-0.8%，弱）（OI 14.2k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 31.4%｜历史 Rank 62%（近端代理）｜IV/RV 1.44×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 1,323,084 股

📆 12-14 Forward Structure
存量OI: C 15.0k / P 14.1k，今日变化ΔOI: C +3.4k / P +1.6k，平值价格ATM: C $2.68 / P $2.40 ｜ ATM IV 22.9%，净 delta 敞口 -67k shares
Top ΔOI: C 280 +572 ｜ C 286 +551 ｜ C 272 +479
仓位参考: Max Pain 274 ｜ Call Wall 280（+6.0%，弱）（OI 2.4k） ｜ Put Wall 260（-1.6%，弱）（OI 1.5k）
量化解读： 存量两侧均衡｜ATM IV 22.9%｜历史 Rank 62%（近端代理）｜IV/RV 1.05×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 67,188 股

📆 12-15 Forward Structure
存量OI: C 6.1k / P 17.2k，今日变化ΔOI: C +1.8k / P +1.9k，平值价格ATM: C $2.85 / P $3.46 ｜ ATM IV 23.4%，净 delta 敞口 -118k shares
Top ΔOI: P 285 +494 ｜ P 270 +221 ｜ C 272 +218
仓位参考: Max Pain 278 ｜ Call Wall 285（+7.9%）（OI 0.7k） ｜ Put Wall 250（-5.3%）（OI 5.9k）
量化解读： 存量 Put 重｜ATM IV 23.4%｜历史 Rank 62%（近端代理）｜IV/RV 1.07×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 118,382 股

📆 12-16 Forward Structure
存量OI: C 2.6k / P 12.1k，今日变化ΔOI: C +1.1k / P +0.9k，平值价格ATM: C $3.13 / P $3.97 ｜ ATM IV 24.6%，净 delta 敞口 -33k shares
Top ΔOI: C 272 +507 ｜ C 273 +262 ｜ P 266 +181
仓位参考: Max Pain 275 ｜ Call Wall 272（+3.0%）（OI 0.6k） ｜ Put Wall 260（-1.6%）（OI 2.9k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 24.6%｜历史 Rank 62%（近端代理）｜IV/RV 1.13×（近似）｜净 delta 敞口 负 33,128 股

📅 事件差分（观察，非因果）: 12-11（1D）ATM IV 31.4% vs 12-14 22.9%（差 +8.5pp）——覆盖 Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location near_put_concentration | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 1（? put_buy_confirmation）
验证状态: N=118 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=118）
环境: Vol STRESS（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-10/IWM_evening.json