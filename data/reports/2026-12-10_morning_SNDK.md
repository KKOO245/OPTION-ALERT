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
🔴 **事件差分**: 12-11（1D）ATM IV 145.0% vs 12-18 117.7%（差 +27.3pp），覆盖 Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-11 90C ΔOI +3,823（距现价 -2.9%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SNDK---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SNDK  昨收 93.42 → 今开 91.34（-2.2%） | 较昨收变动（含盘初走势） ｜ 今日高 96.30 ｜ 低 88.76

Options: P/C成交量 0.40 | OI比 0.62 | ATM IV 145.0% | Skew 4.7pp | Term 0.68 | ExpMove ±6.7%（近端） | Rank 88%
量化视角： IV 历史高位（Rank 88%，期权偏贵）｜期限结构倒挂（Term 0.68，近月 IV 高于远月）｜保护溢价中性（Skew 4.7pp）｜存量 Call 偏重（OI比 0.62）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.40×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.62×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-11（1D）±6.7% ｜ 12-18（8D）±14.0% ｜ 12-24（14D）±15.8% ｜ 12-31（21D）±18.2%
   ⇒ IV–VIX Spread: +123.4pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 21,635,073 | GEX Change vs 上次快照 14,871,870 | Flip: Primary Flip: 88.54（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 947 / LOW 829 / INVALID 856
结构观察区: Primary Flip 88.54（全链重定价，覆盖 99%）
Call Wall 100（弱结构｜现价低于该位 7.4%）
最近结构参考: Flip 89（现价高于该位 4.6%）
量化视角： 正 Gamma（2164万，无历史分位）｜正 Gamma 增强（+1487万）｜现价位于 Flip 上方 4.64%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 92（MaxPain，仅结算参考）；上方 100（Call Wall，弱结构）。
• Gamma 区域：切换参考 89（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 105.0C — Vol 8,146 | 最新价 $3.42 | OI 6272→10837 (ΔOI +4565张) | ΔOI/Volume 56.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4565张（+72.8% vs前日OI），连续性待观察（方向未知）
12-11 90.0C — Vol 16,364 | 最新价 $6.32 | OI 6304→10127 (ΔOI +3823张) | ΔOI/Volume 23.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3823张（+60.6% vs前日OI），连续性待观察（方向未知）
01-08 135.0C — Vol 4,115 | 最新价 $1.75 | OI 715→3729 (ΔOI +3014张) | ΔOI/Volume 73.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3014张（+421.5% vs前日OI），连续性待观察（方向未知）
12-11 92.5C — Vol 9,401 | 最新价 $5.00 | OI 2091→4899 (ΔOI +2808张) | ΔOI/Volume 29.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2808张（+134.3% vs前日OI），连续性待观察（方向未知）
12-11 122.5C — Vol 2,721 | 最新价 $0.10 | OI 570→3196 (ΔOI +2626张) | ΔOI/Volume 96.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2626张（+460.7% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 16,836 张（Put 0 / Call 16,836），跨 3 个期限——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-11  C +23.7k / P +8.8k ｜ Activity HIGH ｜ 1D
12-18  C +7.8k / P +4.5k ｜ Activity HIGH ｜ 8D
12-24  C +1.9k / P +3.2k ｜ Activity MEDIUM △ ｜ 14D
12-31  C +1.6k / P +0.5k ｜ Activity MEDIUM △ ｜ 21D

📆 12-11 Forward Structure
存量OI: C 187.8k / P 116.7k，今日变化ΔOI: C +23.7k / P +8.8k，平值价格ATM: C $2.94 / P $3.29 ｜ ATM IV 145.0%，净 delta 敞口 447k shares
Top ΔOI: C 90 +3,823 ｜ C 92 +2,808
仓位参考: Max Pain 92 ｜ Call Wall 95（+2.5%，弱）（OI 12.2k） ｜ Put Wall 85（-8.3%，弱）（OI 7.8k）
量化解读： 存量 Call 重｜ATM IV 145.0%｜历史 Rank 88%（近端代理）｜IV/RV 0.18×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 446,817 股

📆 12-18 Forward Structure
存量OI: C 609.6k / P 498.0k，今日变化ΔOI: C +7.8k / P +4.5k，平值价格ATM: C $6.47 / P $6.50 ｜ ATM IV 117.7%，净 delta 敞口 139k shares
Top ΔOI: C 105 +4,565 ｜ P 85 +1,578 ｜ C 100 +1,481
仓位参考: Max Pain 100 ｜ Call Wall 100（+7.9%，弱）（OI 14.0k） ｜ Put Wall 87.5（-5.6%，弱）（OI 19.0k）
量化解读： 存量 Call 重｜ATM IV 117.7%｜历史 Rank 88%（近端代理）｜IV/RV 0.15×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 139,048 股

12-24（MEDIUM △）Top ΔOI: 115C +449
12-24（MEDIUM △）仓位参考: Max Pain 100 ｜ Call Wall 100（+7.9%，弱）（OI 1.9k） ｜ Put Wall 87.5（-5.6%，弱）（OI 1.6k）

12-31（MEDIUM △）Top ΔOI: 120C -788 ｜ 85P +507
12-31（MEDIUM △）仓位参考: Max Pain 95 ｜ Put Wall 85（-8.3%，弱）（OI 1.4k）

📅 事件差分（观察，非因果）: 12-11（1D）ATM IV 145.0% vs 12-18 117.7%（差 +27.3pp）——覆盖 Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-10/SNDK_morning.json