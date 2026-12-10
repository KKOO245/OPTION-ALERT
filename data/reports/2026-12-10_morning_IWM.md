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
🟡 **近现价集中开仓**: 12-11 277C ΔOI +18,138（距现价 +3.4%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## IWM---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
IWM  昨收 272.44 → 今开 269.73（-1.0%） | 较昨收变动（含盘初走势） ｜ 今日高 270.50 ｜ 低 267.73

Options: P/C成交量 1.35 | OI比 1.57 | ATM IV 38.2% | Skew 4.0pp | Term 0.54 | ExpMove ±1.4%（近端） | Rank 86%
量化视角： IV 历史高位（Rank 86%，期权偏贵）｜期限结构倒挂（Term 0.54，近月 IV 高于远月）｜保护溢价中性（Skew 4.0pp）｜当日成交偏 Put（P/C量 1.35）——观察点，非方向信号
   ⇒ Put/Call Volume: 1.35×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 1.57×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 12-11（1D）±1.4% ｜ 12-14（4D）±1.8% ｜ 12-15（5D）±2.6% ｜ 12-16（6D）±2.7%
   ⇒ IV–VIX Spread: +16.6pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -1,179,011,613 | GEX Change vs 上次快照 -365,876,656 | Flip: Primary Flip: 276.91（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 91%（带内） ｜ IV 有效性: VALID 1208 / LOW 226 / INVALID 1322
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 276.91（全链重定价，覆盖 91%）
Put Wall 260（弱结构｜现价高于该位 3.1%）
最近结构参考: Put Wall 260（现价高于该位 3.1%）
量化视角： 负 Gamma（11.79亿，无历史分位）｜负 Gamma 加深（3.66亿）｜现价位于 Flip 下方 3.23%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 260（Put Wall，弱结构）；上方 271（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 277（全链重定价，覆盖 91%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 277.0C — Vol 36,714 | 最新价 $0.58 | OI 10340→28478 (ΔOI +18138张) | ΔOI/Volume 49.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增18138张（+175.4% vs前日OI），连续性待观察（方向未知）
12-10 268.0P — Vol 23,167 | 最新价 $0.54 | OI 2666→13201 (ΔOI +10535张) | ΔOI/Volume 45.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增10535张（+395.2% vs前日OI），连续性待观察（方向未知）
12-10 265.0P — Vol 13,040 | 最新价 $0.21 | OI 1537→8688 (ΔOI +7151张) | ΔOI/Volume 54.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7151张（+465.3% vs前日OI），连续性待观察（方向未知）
12-11 276.0C — Vol 16,770 | 最新价 $0.83 | OI 5031→11042 (ΔOI +6011张) | ΔOI/Volume 35.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6011张（+119.5% vs前日OI），连续性待观察（方向未知）
12-11 264.0P — Vol 11,717 | 最新价 $0.25 | OI 6235→11589 (ΔOI +5354张) | ΔOI/Volume 45.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5354张（+85.9% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 47,189 张（Put 23,040 / Call 24,149），跨 2 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 57.6k / P 90.4k，今日成交量: C 106.2k / P 143.2k，平值价格ATM: C $1.06 / P $1.15 ｜ ATM IV 38.2%，预期波动 ±0.8%，Max Pain 271
Top ΔOI: P 268 +10,535 ｜ P 265 +7,151 ｜ P 260 +4,490

📆 Forward Expiration Structure

12-11  C +45.6k / P +12.8k ｜ Activity HIGH ｜ 1D
12-14  C +3.4k / P +1.6k ｜ Activity HIGH ｜ 4D
12-15  C +1.8k / P +1.9k ｜ Activity HIGH ｜ 5D
12-16  C +1.1k / P +0.9k ｜ Activity HIGH ｜ 6D

📆 12-11 Forward Structure
存量OI: C 153.4k / P 200.2k，今日变化ΔOI: C +45.6k / P +12.8k，平值价格ATM: C $1.89 / P $1.90 ｜ ATM IV 30.3%，净 delta 敞口 -489k shares
Top ΔOI: C 277 +18,138 ｜ P 259 -6,741 ｜ C 276 +6,011
仓位参考: Max Pain 272 ｜ Call Wall 277（+3.4%）（OI 28.5k） ｜ Put Wall 262（-2.2%，弱）（OI 14.2k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 30.3%｜历史 Rank 86%（近端代理）｜IV/RV 1.39×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 488,617 股

📆 12-14 Forward Structure
存量OI: C 15.0k / P 14.1k，今日变化ΔOI: C +3.4k / P +1.6k，平值价格ATM: C $2.46 / P $2.43 ｜ ATM IV 21.3%，净 delta 敞口 -16k shares
Top ΔOI: C 280 +572 ｜ C 286 +551 ｜ C 272 +479
仓位参考: Max Pain 274 ｜ Call Wall 280（+4.5%，弱）（OI 2.4k） ｜ Put Wall 260（-3.0%，弱）（OI 1.5k）
量化解读： 存量两侧均衡｜ATM IV 21.3%｜历史 Rank 86%（近端代理）｜IV/RV 0.98×（近似）｜净 delta 敞口 负 16,135 股

📆 12-15 Forward Structure
存量OI: C 6.1k / P 17.2k，今日变化ΔOI: C +1.8k / P +1.9k，平值价格ATM: C $3.69 / P $3.21 ｜ ATM IV 21.4%，净 delta 敞口 -81k shares
Top ΔOI: P 285 +494 ｜ P 270 +221 ｜ C 272 +218
仓位参考: Max Pain 278 ｜ Call Wall 285（+6.4%）（OI 0.7k） ｜ Put Wall 250（-6.7%）（OI 5.9k）
量化解读： 存量 Put 重｜ATM IV 21.4%｜历史 Rank 86%（近端代理）｜IV/RV 0.98×（近似）｜净 delta 敞口 负 80,660 股

📆 12-16 Forward Structure
存量OI: C 2.6k / P 12.1k，今日变化ΔOI: C +1.1k / P +0.9k，平值价格ATM: C $3.34 / P $3.81 ｜ ATM IV 22.0%，净 delta 敞口 -7k shares
Top ΔOI: C 272 +507 ｜ C 273 +262 ｜ P 266 +181
仓位参考: Max Pain 275 ｜ Call Wall 272（+1.5%）（OI 0.6k） ｜ Put Wall 260（-3.0%）（OI 2.9k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 22.0%｜历史 Rank 86%（近端代理）｜IV/RV 1.01×（近似）｜净 delta 敞口 负 7,210 股

📅 事件差分（观察，非因果）: 12-11（1D）ATM IV 30.3% vs 12-14 21.3%（差 +8.9pp）——覆盖 Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 1（? put_buy_confirmation）
验证状态: N=118 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=118）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-10/IWM_morning.json