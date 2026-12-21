# 期权晨报 2026-12-21（快照 10:21 ET）

📊 市场环境

SPY $730.60 ｜ QQQ $675.57
VIX 17.79 ↑2.3%（5D -27.7%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 40.3（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-21 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-23 08:30　【高】Personal Spending MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】PCE 物价 Price Index MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】Personal Income MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.7
- 周三 12-23 08:30　【高】GDP 增速 Rate QoQ Final　预测 4.3 ｜ 实际 待公布 ｜ 前值 2.2
- 周三 12-23 08:30　【高】耐用品订单 Orders MoM　预测 -0.6 ｜ 实际 待公布 ｜ 前值 0.2

🔍 重点速览
🟡 **近现价集中开仓**: 12-22 663P ΔOI +12,880（距现价 -1.6%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## QQQ---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
QQQ  昨收 677.90 → 今开 679.97（+0.3%） | 较昨收变动（含盘初走势） ｜ 今日高 681.60 ｜ 低 672.93

Options: P/C成交量 1.11 | OI比 2.15 | ATM IV 27.8% | Skew 3.5pp | Term 0.73 | ExpMove ±1.0%（近端） | Rank 80%
量化视角： IV 历史高位（Rank 80%，期权偏贵）｜期限结构倒挂（Term 0.73，近月 IV 高于远月）｜保护溢价中性（Skew 3.5pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 1.11×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 2.15×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Put-dominant
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 74% ｜ P/C OI(近端) 83%
量化视角的组合解读： Gamma 处于历史中位（GEX 分位 74%）｜近端持仓结构中性（P/C OI 分位 83%）——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-22（1D）±1.0% ｜ 12-23（2D）±1.4% ｜ 12-24（3D）±1.5% ｜ 12-28（7D）±1.8%
   ⇒ IV–VIX Spread: +10.0pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 238,041,967 | GEX Change vs 上次快照 -145,883,947 | Flip: Primary Flip: 668.63（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 97%（带内） ｜ IV 有效性: VALID 2773 / LOW 439 / INVALID 2672
结构观察区: Primary Flip 668.63（全链重定价，覆盖 97%）
Call Wall 680（弱结构｜现价低于该位 0.9%）
最近结构参考: Flip 669（现价高于该位 0.8%）
量化视角： 正 Gamma（2.38亿，历史分位 74%，中性区）｜正 Gamma 减弱（1.46亿）｜现价位于 Flip 上方 0.76%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 675（MaxPain，仅结算参考） / 680（Call Wall，弱结构）。
• Gamma 区域：切换参考 669（全链重定价，覆盖 97%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-21 675.0P — Vol 50,119 | 最新价 $2.35 | OI 190→22586 (ΔOI +22396张) | ΔOI/Volume 44.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增22396张（+11787.4% vs前日OI），连续性待观察（方向未知）
12-21 674.0P — Vol 36,203 | 最新价 $2.07 | OI 44→21420 (ΔOI +21376张) | ΔOI/Volume 59.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增21376张（+48581.8% vs前日OI），连续性待观察（方向未知）
12-21 689.0C — Vol 24,665 | 最新价 $0.16 | OI 433→20753 (ΔOI +20320张) | ΔOI/Volume 82.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增20320张（+4692.8% vs前日OI），连续性待观察（方向未知）
01-15 625.0P — Vol 27,436 | 最新价 $3.44 | OI 35918→54842 (ΔOI +18924张) | ΔOI/Volume 69.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增18924张（+52.7% vs前日OI），连续性待观察（方向未知）
12-29 665.0P — Vol 17,484 | 最新价 $3.64 | OI 28→17196 (ΔOI +17168张) | ΔOI/Volume 98.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增17168张（+61314.3% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 100,184 张（Put 79,864 / Call 20,320），跨 3 个期限｜近端保护（3 档，距现价 ≤5%，权利金合计约 $22M，买/卖方向不可观测）｜多期限 Put 集中加仓呈尾部对冲特征（买/卖方向不可观测）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 131.0k / P 282.2k，今日成交量: C 458.4k / P 507.1k，平值价格ATM: C $1.99 / P $2.03 ｜ ATM IV 27.8%，预期波动 ±0.6%，Max Pain 675
Top ΔOI: P 675 +22,396 ｜ P 674 +21,376 ｜ C 689 +20,320

📆 Forward Expiration Structure

12-22  C +6.6k / P +48.9k ｜ Activity HIGH ｜ 1D
12-23  C +0.8k / P +45.7k ｜ Activity HIGH ｜ 2D
12-24  C +1.6k / P +29.5k ｜ Activity HIGH ｜ 3D
12-28  C +3.5k / P +9.3k ｜ Activity HIGH ｜ 7D

📆 12-22 Forward Structure
存量OI: C 44.5k / P 107.9k，今日变化ΔOI: C +6.6k / P +48.9k，平值价格ATM: C $3.52 / P $3.45 ｜ ATM IV 22.1%，净 delta 敞口 -1.8M shares
Top ΔOI: P 663 +12,880 ｜ P 636 +5,989 ｜ C 715 +4,972
仓位参考: Max Pain 669 ｜ Call Wall 685（+1.7%，弱）（OI 3.0k） ｜ Put Wall 663（-1.6%）（OI 13.1k）
量化解读： 存量 Put 重｜ATM IV 22.1%｜历史 Rank 80%（近端代理）｜IV/RV 0.68×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 1,828,283 股

📆 12-23 Forward Structure
存量OI: C 36.0k / P 79.4k，今日变化ΔOI: C +0.8k / P +45.7k，平值价格ATM: C $4.70 / P $4.51 ｜ ATM IV 21.6%，净 delta 敞口 -1.3M shares
Top ΔOI: C 640 -5,641
仓位参考: Max Pain 667 ｜ Call Wall 680（+0.9%，弱）（OI 4.5k） ｜ Put Wall 660（-2.0%，弱）（OI 3.1k）
量化解读： 存量 Put 重｜ATM IV 21.6%｜历史 Rank 80%（近端代理）｜IV/RV 0.67×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 1,316,508 股

📆 12-24 Forward Structure
存量OI: C 153.5k / P 221.0k，今日变化ΔOI: C +1.6k / P +29.5k，平值价格ATM: C $5.44 / P $4.85 ｜ ATM IV 20.5%，净 delta 敞口 -2.5M shares
Top ΔOI: C 640 -9,414 ｜ P 664 +4,343 ｜ P 670 +4,097
仓位参考: Max Pain 664 ｜ Call Wall 685（+1.7%，弱）（OI 13.7k） ｜ Put Wall 655（-2.8%，弱）（OI 8.0k）
量化解读： 存量 Put 重｜ATM IV 20.5%｜历史 Rank 80%（近端代理）｜IV/RV 0.63×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 2,512,929 股

📆 12-28 Forward Structure
存量OI: C 27.6k / P 23.4k，今日变化ΔOI: C +3.5k / P +9.3k，平值价格ATM: C $6.31 / P $5.96 ｜ ATM IV 16.5%，净 delta 敞口 -160k shares
Top ΔOI: P 669 +2,045 ｜ P 670 +491 ｜ P 666 +457
仓位参考: Max Pain 650 ｜ Call Wall 655（-2.8%，弱）（OI 2.6k） ｜ Put Wall 669（-0.7%，弱）（OI 2.1k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 16.5%｜历史 Rank 80%（近端代理）｜IV/RV 0.51×（近似）｜净 delta 敞口 负 160,305 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime DOWN | Location near_call_concentration | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 3 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-21/QQQ_morning.json