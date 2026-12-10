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
🔴 **事件差分**: 12-11（1D）ATM IV 68.8% vs 12-14 51.4%（差 +17.4pp），覆盖 Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-14 42C ΔOI +814（距现价 +4.3%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SLV---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SLV  昨收 42.51 → 今开 40.93（-3.7%） | 较昨收变动（含盘初走势） ｜ 今日高 41.14 ｜ 低 40.17

Options: P/C成交量 0.55 | OI比 0.46 | ATM IV 68.8% | Skew 0.5pp | Term 0.72 | ExpMove ±3.3%（近端） | Rank 94%
量化视角： IV 历史高位（Rank 94%，期权偏贵）｜期限结构倒挂（Term 0.72，近月 IV 高于远月）｜保护溢价薄（Skew 0.5pp）｜存量 Call 偏重（OI比 0.46）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.55×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.46×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-11（1D）±3.3% ｜ 12-14（4D）±4.5% ｜ 12-16（6D）±6.0% ｜ 12-18（8D）±7.5%
   ⇒ IV–VIX Spread: +47.2pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 47,797,444 | GEX Change vs 上次快照 -40,922,702 | Flip: Primary Flip: 38.42（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 902 / LOW 294 / INVALID 740
结构观察区: Primary Flip 38.42（全链重定价，覆盖 99%）
最近结构参考: Flip 38（现价高于该位 4.8%）
量化视角： 正 Gamma（4780万，无历史分位）｜正 Gamma 减弱（4092万）｜现价位于 Flip 上方 4.78%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 40（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 38（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 100.0C — Vol 4,713（Yahoo补） | 最新价 $0.01 | OI 23903→28616 (ΔOI +4713张) | ΔOI/Volume 100.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4713张（+19.7% vs前日OI），连续性待观察（方向未知）
12-11 54.0C — Vol 260 | 最新价 $0.01 | OI 5530→8416 (ΔOI +2886张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2886张（+52.2% vs前日OI），连续性待观察（方向未知）
01-08 48.0C — Vol 2,614 | 最新价 $0.82 | OI 811→3116 (ΔOI +2305张) | ΔOI/Volume 88.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2305张（+284.2% vs前日OI），连续性待观察（方向未知）
12-21 42.0C — Vol 2,115 | 最新价 $1.96 | OI 32→1904 (ΔOI +1872张) | ΔOI/Volume 88.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1872张（+5850.0% vs前日OI），连续性待观察（方向未知）
12-31 45.0C — Vol 3,242 | 最新价 $1.29 | OI 2924→4653 (ΔOI +1729张) | ΔOI/Volume 53.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1729张（+59.1% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 13,505 张（Put 0 / Call 13,505），跨 5 个期限——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-11  C +14.1k / P +4.1k ｜ Activity HIGH ｜ 1D
12-14  C +2.6k / P +0.8k ｜ Activity HIGH ｜ 4D
12-16  C +1.8k / P +1.7k ｜ Activity HIGH ｜ 6D
12-18  C -4.6k / P +3.2k ｜ Activity HIGH ｜ 8D

📆 12-11 Forward Structure
存量OI: C 119.6k / P 55.3k，今日变化ΔOI: C +14.1k / P +4.1k，平值价格ATM: C $0.54 / P $0.80 ｜ ATM IV 68.8%，净 delta 敞口 -110k shares
仓位参考: Max Pain 40 ｜ Call Wall 44（+9.3%，弱）（OI 8.1k） ｜ Put Wall 40（-0.6%）（OI 12.1k）
量化解读： 存量 Call 重｜ATM IV 68.8%｜历史 Rank 94%（近端代理）｜IV/RV 1.29×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 110,337 股

📆 12-14 Forward Structure
存量OI: C 10.5k / P 8.5k，今日变化ΔOI: C +2.6k / P +0.8k，平值价格ATM: C $0.79 / P $1.00 ｜ ATM IV 51.4%，净 delta 敞口 10k shares
Top ΔOI: C 42 +814 ｜ C 43 +569 ｜ P 40 +440
仓位参考: Max Pain 40 ｜ Call Wall 42（+4.3%）（OI 2.3k） ｜ Put Wall 40（-0.6%，弱）（OI 0.8k）
量化解读： 存量 Call 重｜ATM IV 51.4%｜历史 Rank 94%（近端代理）｜IV/RV 0.96×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 9,533 股

📆 12-16 Forward Structure
存量OI: C 5.7k / P 5.5k，今日变化ΔOI: C +1.8k / P +1.7k，平值价格ATM: C $1.06 / P $1.34 ｜ ATM IV 56.1%，净 delta 敞口 -9k shares
Top ΔOI: P 37 +336
仓位参考: Max Pain 40 ｜ Call Wall 40（-0.6%，弱）（OI 0.7k） ｜ Put Wall 39.5（-1.9%，弱）（OI 0.7k）
量化解读： 存量两侧均衡｜ATM IV 56.1%｜历史 Rank 94%（近端代理）｜IV/RV 1.05×（近似）｜净 delta 敞口 负 9,118 股

📆 12-18 Forward Structure
存量OI: C 564.9k / P 242.8k，今日变化ΔOI: C -4.6k / P +3.2k，平值价格ATM: C $1.45 / P $1.55 ｜ ATM IV 57.7%，净 delta 敞口 -53k shares
仓位参考: Max Pain 45 ｜ Call Wall 40（-0.6%，弱）（OI 11.4k） ｜ Put Wall 43（+6.8%，弱）（OI 12.8k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 57.7%｜历史 Rank 94%（近端代理）｜IV/RV 1.08×（近似）｜净 delta 敞口 负 52,662 股

📅 事件差分（观察，非因果）: 12-11（1D）ATM IV 68.8% vs 12-14 51.4%（差 +17.4pp）——覆盖 Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime DOWN | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 3 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-10/SLV_morning.json