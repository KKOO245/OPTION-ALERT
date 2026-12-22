# 期权晨报 2026-12-22（快照 10:20 ET）

📊 市场环境

SPY $728.38 ｜ QQQ $667.75
VIX 17.99 ↑5.8%（5D -29.2%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 43.7（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-22 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-23 08:30　【高】Personal Spending MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】PCE 物价 Price Index MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】Personal Income MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.7
- 周三 12-23 08:30　【高】GDP 增速 Rate QoQ Final　预测 4.3 ｜ 实际 待公布 ｜ 前值 2.2
- 周三 12-23 08:30　【高】耐用品订单 Orders MoM　预测 -0.6 ｜ 实际 待公布 ｜ 前值 0.2

🔍 重点速览
🔴 **Gamma Regime 切换**: POSITIVE → NEGATIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）
🟡 **近现价集中开仓**: 12-23 660P ΔOI +7,124（距现价 -1.0%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## QQQ---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
QQQ  昨收 677.99 → 今开 670.19（-1.2%） | 较昨收变动（含盘初走势） ｜ 今日高 670.27 ｜ 低 665.54

Options: P/C成交量 1.29 | OI比 1.64 | ATM IV 28.2% | Skew 3.4pp | Term 0.73 | ExpMove ±1.1%（近端） | Rank 81%
量化视角： IV 历史高位（Rank 81%，期权偏贵）｜期限结构倒挂（Term 0.73，近月 IV 高于远月）｜保护溢价中性（Skew 3.4pp）｜当日成交偏 Put（P/C量 1.29）——观察点，非方向信号
   ⇒ Put/Call Volume: 1.29×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 1.64×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量Put-dominant
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 46% ｜ P/C OI(近端) 51%
量化视角的组合解读： Gamma 处于历史中位（GEX 分位 46%）｜近端持仓结构中性（P/C OI 分位 51%）——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-23（1D）±1.1% ｜ 12-24（2D）±1.4% ｜ 12-28（6D）±1.8% ｜ 12-29（7D）±2.0%
   ⇒ IV–VIX Spread: +10.2pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -80,249,050 | GEX Change vs 上次快照 -547,663,681 | Flip: Primary Flip: 668.35（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 95%（带内） ｜ IV 有效性: VALID 2656 / LOW 491 / INVALID 2967
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 668.35（全链重定价，覆盖 95%）
最近结构参考: Flip 668（现价低于该位 0.2%）
量化视角： 负 Gamma（8025万，历史分位 46%，中性区）｜由正转负（5.48亿）｜现价位于 Flip 下方 0.25%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 675（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 668（全链重定价，覆盖 95%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 630.0P — Vol 26,559 | 最新价 $0.66 | OI 31888→55369 (ΔOI +23481张) | ΔOI/Volume 88.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增23481张（+73.6% vs前日OI），连续性待观察（方向未知）
12-31 595.0P — Vol 23,648 | 最新价 $0.27 | OI 4923→28108 (ΔOI +23185张) | ΔOI/Volume 98.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增23185张（+470.9% vs前日OI），连续性待观察（方向未知）
12-22 669.0P — Vol 24,248 | 最新价 $0.52 | OI 421→11183 (ΔOI +10762张) | ΔOI/Volume 44.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增10762张（+2556.3% vs前日OI），连续性待观察（方向未知）
12-22 680.0C — Vol 51,627 | 最新价 $1.46 | OI 1321→10475 (ΔOI +9154张) | ΔOI/Volume 17.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9154张（+693.0% vs前日OI），连续性待观察（方向未知）
12-22 685.0C — Vol 25,135 | 最新价 $0.34 | OI 3048→11899 (ΔOI +8851张) | ΔOI/Volume 35.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8851张（+290.4% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 75,433 张（Put 57,428 / Call 18,005），跨 2 个期限｜多期限 Put 集中加仓呈尾部对冲特征（买/卖方向不可观测）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 111.8k / P 183.8k，今日成交量: C 366.2k / P 472.0k，平值价格ATM: C $1.66 / P $2.46 ｜ ATM IV 28.2%，预期波动 ±0.6%，Max Pain 675
Top ΔOI: P 669 +10,762 ｜ C 680 +9,154 ｜ C 685 +8,851

📆 Forward Expiration Structure

12-23  C +19.6k / P +31.8k ｜ Activity HIGH ｜ 1D
12-24  C +27.9k / P +27.3k ｜ Activity HIGH ｜ 2D
12-28  C +8.2k / P +37.7k ｜ Activity HIGH ｜ 6D
12-29  C +4.5k / P +12.6k ｜ Activity HIGH ｜ 7D

📆 12-23 Forward Structure
存量OI: C 55.5k / P 111.2k，今日变化ΔOI: C +19.6k / P +31.8k，平值价格ATM: C $3.50 / P $4.16 ｜ ATM IV 24.3%，净 delta 敞口 -904k shares
Top ΔOI: P 660 +7,124 ｜ C 690 +4,235 ｜ C 680 +3,482
仓位参考: Max Pain 670 ｜ Call Wall 680（+2.0%，弱）（OI 8.0k） ｜ Put Wall 660（-1.0%，弱）（OI 10.3k）
量化解读： 存量 Put 重｜ATM IV 24.3%｜历史 Rank 81%（近端代理）｜IV/RV 0.78×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 903,547 股

📆 12-24 Forward Structure
存量OI: C 181.4k / P 248.3k，今日变化ΔOI: C +27.9k / P +27.3k，平值价格ATM: C $4.48 / P $4.83 ｜ ATM IV 22.5%，净 delta 敞口 -1.0M shares
Top ΔOI: C 700 +6,769 ｜ P 670 +5,556
仓位参考: Max Pain 666 ｜ Call Wall 685（+2.7%，弱）（OI 15.1k） ｜ Put Wall 670（+0.5%，弱）（OI 10.7k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 22.5%｜历史 Rank 81%（近端代理）｜IV/RV 0.72×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 1,007,066 股

📆 12-28 Forward Structure
存量OI: C 35.8k / P 61.1k，今日变化ΔOI: C +8.2k / P +37.7k，平值价格ATM: C $5.88 / P $6.10 ｜ ATM IV 17.1%，净 delta 敞口 -266k shares
仓位参考: Max Pain 655 ｜ Call Wall 650（-2.5%，弱）（OI 3.2k） ｜ Put Wall 669（+0.3%，弱）（OI 2.1k）
量化解读： 存量 Put 重｜ATM IV 17.1%｜历史 Rank 81%（近端代理）｜IV/RV 0.55×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 265,631 股

📆 12-29 Forward Structure
存量OI: C 32.8k / P 44.7k，今日变化ΔOI: C +4.5k / P +12.6k，平值价格ATM: C $6.89 / P $6.79 ｜ ATM IV 18.4%，净 delta 敞口 -102k shares
Top ΔOI: P 646 +1,379 ｜ C 685 +1,294 ｜ P 600 +1,136
仓位参考: Max Pain 665 ｜ Call Wall 670（+0.5%）（OI 17.2k） ｜ Put Wall 665（-0.3%）（OI 17.3k）
量化解读： 存量 Put 重｜ATM IV 18.4%｜历史 Rank 81%（近端代理）｜IV/RV 0.59×（近似）｜净 delta 敞口 负 102,045 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 1（? put_buy_confirmation）
验证状态: N=125 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=125）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-22/QQQ_morning.json