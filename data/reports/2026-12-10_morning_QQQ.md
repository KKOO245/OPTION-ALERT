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
🟡 **事件差分**: 12-11 ATM IV 40.4% vs 12-14 28.9%（差 +11.5pp）
   ⇒ 覆盖事件的期限隐含波动相对相邻期限偏高（观察，非因果）
🟡 **近现价集中开仓**: 12-11 640P ΔOI +31,498（距现价 -1.7%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## QQQ---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
QQQ  昨收 653.69 → 今开 646.87（-1.0%） | 较昨收变动（含盘初走势） ｜ 今日高 657.43 ｜ 低 645.23

Options: P/C成交量 1.14 | OI比 1.67 | ATM IV 51.9% | Skew 5.8pp | Term 0.51 | ExpMove ±1.9%（近端） | Rank 98%
量化视角： IV 历史高位（Rank 98%，期权偏贵）｜期限结构倒挂（Term 0.51，近月 IV 高于远月）｜保护溢价中性（Skew 5.8pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 1.14×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 1.67×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Put-dominant
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 22% ｜ P/C OI(近端) 54%
量化视角的组合解读： Gamma 异常偏负（GEX 分位 22%）｜近端持仓结构中性（P/C OI 分位 54%）——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-11（1D）±1.9% ｜ 12-14（4D）±2.5% ｜ 12-15（5D）±2.8% ｜ 12-16（6D）±3.2%
   ⇒ IV–VIX Spread: +30.2pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -454,648,098 | GEX Change vs 上次快照 -121,128,779 | Flip: Primary Flip: 660.98（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 98%（带内） ｜ IV 有效性: VALID 3258 / LOW 579 / INVALID 2669
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 660.98（全链重定价，覆盖 98%）
Put Wall 640（弱结构｜现价高于该位 1.7%）
最近结构参考: Flip 661（现价低于该位 1.5%）
量化视角： 负 Gamma（4.55亿，历史分位偏负区，比 78% 的交易日更负）｜负 Gamma 加深（1.21亿）｜现价位于 Flip 下方 1.48%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 640（Put Wall，弱结构） / 650（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 661（全链重定价，覆盖 98%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 640.0P — Vol 66,296 | 最新价 $3.21 | OI 14190→45688 (ΔOI +31498张) | ΔOI/Volume 47.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增31498张（+222.0% vs前日OI），连续性待观察（方向未知）
12-18 640.0P — Vol 40,694 | 最新价 $7.63 | OI 46599→67152 (ΔOI +20553张) | ΔOI/Volume 50.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增20553张（+44.1% vs前日OI），连续性待观察（方向未知）
12-10 610.0P — Vol 29,769 | 最新价 $0.07 | OI 2797→22168 (ΔOI +19371张) | ΔOI/Volume 65.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增19371张（+692.6% vs前日OI），连续性待观察（方向未知）
12-10 650.0P — Vol 33,012 | 最新价 $4.45 | OI 1474→11666 (ΔOI +10192张) | ΔOI/Volume 30.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增10192张（+691.5% vs前日OI），连续性待观察（方向未知）
12-18 610.0P — Vol 18,005 | 最新价 $2.20 | OI 55591→65612 (ΔOI +10021张) | ΔOI/Volume 55.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增10021张（+18.0% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 91,635 张（Put 91,635 / Call 0），跨 3 个期限｜近端保护（3 档，距现价 ≤5%，权利金合计约 $33M，买/卖方向不可观测）｜多期限 Put 集中加仓呈尾部对冲特征（买/卖方向不可观测）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 122.6k / P 205.2k，今日成交量: C 504.6k / P 573.7k，平值价格ATM: C $3.63 / P $3.62 ｜ ATM IV 51.9%，预期波动 ±1.1%，Max Pain 650
Top ΔOI: P 610 +19,371 ｜ P 650 +10,192 ｜ C 660 +6,699

📆 Forward Expiration Structure

12-11  C +40.8k / P +74.9k ｜ Activity HIGH ｜ 1D
12-14  C +9.7k / P +23.3k ｜ Activity HIGH ｜ 4D
12-15  C +5.3k / P +3.8k ｜ Activity HIGH ｜ 5D
12-16  C +5.2k / P +9.1k ｜ Activity HIGH ｜ 6D

📆 12-11 Forward Structure
存量OI: C 236.3k / P 423.9k，今日变化ΔOI: C +40.8k / P +74.9k，平值价格ATM: C $6.21 / P $6.40 ｜ ATM IV 40.4%，净 delta 敞口 -285k shares
Top ΔOI: P 640 +31,498 ｜ C 660 +9,400
仓位参考: Max Pain 655 ｜ Call Wall 660（+1.4%，弱）（OI 15.7k） ｜ Put Wall 640（-1.7%，弱）（OI 45.7k）
量化解读： 存量 Put 重｜ATM IV 40.4%｜历史 Rank 98%（近端代理）｜IV/RV 1.04×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 284,785 股

📆 12-14 Forward Structure
存量OI: C 39.6k / P 60.2k，今日变化ΔOI: C +9.7k / P +23.3k，平值价格ATM: C $7.96 / P $8.05 ｜ ATM IV 28.9%，净 delta 敞口 122k shares
Top ΔOI: C 660 +3,511
仓位参考: Max Pain 654 ｜ Call Wall 660（+1.4%）（OI 5.0k） ｜ Put Wall 640（-1.7%，弱）（OI 1.6k）
量化解读： 存量 Put 重｜ATM IV 28.9%｜历史 Rank 98%（近端代理）｜IV/RV 0.75×（近似）｜净 delta 敞口 正 122,115 股

📆 12-15 Forward Structure
存量OI: C 21.8k / P 34.1k，今日变化ΔOI: C +5.3k / P +3.8k，平值价格ATM: C $9.15 / P $9.33 ｜ ATM IV 29.8%，净 delta 敞口 -12k shares
Top ΔOI: C 681 +1,176 ｜ C 677 +623
仓位参考: Max Pain 653 ｜ Call Wall 669（+2.7%）（OI 2.3k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 29.8%｜历史 Rank 98%（近端代理）｜IV/RV 0.77×（近似）｜净 delta 敞口 负 12,029 股

📆 12-16 Forward Structure
存量OI: C 17.4k / P 25.4k，今日变化ΔOI: C +5.2k / P +9.1k，平值价格ATM: C $10.50 / P $10.22 ｜ ATM IV 30.3%，净 delta 敞口 -21k shares
Top ΔOI: P 615 +786 ｜ C 650 +699
仓位参考: Max Pain 651 ｜ Call Wall 670（+2.9%，弱）（OI 1.2k） ｜ Put Wall 640（-1.7%，弱）（OI 1.6k）
量化解读： 存量 Put 重｜ATM IV 30.3%｜历史 Rank 98%（近端代理）｜IV/RV 0.78×（近似）｜净 delta 敞口 负 20,730 股

📅 事件差分（观察，非因果）: 12-11（1D）ATM IV 40.4% vs 12-14 28.9%（差 +11.5pp）——覆盖 Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime RANGE | Location near_put_concentration | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-10/QQQ_morning.json