# 期权晨报 2026-12-10（快照 10:20 ET）

📊 市场环境

SPY $702.45 ｜ QQQ $632.60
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
🔴 **事件差分**: 12-11（1D）ATM IV 130.0% vs 12-14 67.7%（差 +62.3pp），覆盖 Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-16 130P ΔOI +1,443（距现价 -0.2%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-14 230C ΔOI +15,247 占该期限总 OI 10.0%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## NVDA---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
NVDA  昨收 132.82 → 今开 130.77（-1.5%） | 较昨收变动（含盘初走势） ｜ 今日高 132.89 ｜ 低 128.03

Options: P/C成交量 0.50 | OI比 0.59 | ATM IV 108.7% | Skew 6.0pp | Term 0.61 | ExpMove ±0.0%（近端） | Rank 96%
量化视角： IV 历史高位（Rank 96%，期权偏贵）｜期限结构倒挂（Term 0.61，近月 IV 高于远月）｜保护溢价显著（Skew 6.0pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.59）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.50×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.59×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-11（1D）±0.0% ｜ 12-14（4D）±5.8% ｜ 12-16（6D）±7.3% ｜ 12-18（8D）±0.0%
   ⇒ IV–VIX Spread: +87.1pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -61,204,850 | GEX Change vs 上次快照 -40,369,472 | Flip: Primary Flip: 132.23（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 1147 / LOW 295 / INVALID 1630
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 132.23（全链重定价，覆盖 100%）
最近结构参考: Flip 132（现价低于该位 1.5%）
量化视角： 负 Gamma（6120万，无历史分位）｜负 Gamma 加深（4037万）｜现价位于 Flip 下方 1.50%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 135（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 132（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 117.0P — Vol 20,151 | 最新价 $0.65 | OI 1388→18428 (ΔOI +17040张) | ΔOI/Volume 84.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增17040张（+1227.7% vs前日OI），连续性待观察（方向未知）
12-11 150.0C — Vol 49,018 | 最新价 $0.49 | OI 48287→64810 (ΔOI +16523张) | ΔOI/Volume 33.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增16523张（+34.2% vs前日OI），连续性待观察（方向未知）
12-14 230.0C — Vol 15,740 | 最新价 $0.01 | OI 2037→17284 (ΔOI +15247张) | ΔOI/Volume 96.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增15247张（+748.5% vs前日OI），连续性待观察（方向未知）
12-11 140.0C — Vol 60,831 | 最新价 $1.94 | OI 41055→53737 (ΔOI +12682张) | ΔOI/Volume 20.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增12682张（+30.9% vs前日OI），连续性待观察（方向未知）
12-11 155.0C — Vol 19,729 | 最新价 $0.27 | OI 17633→26395 (ΔOI +8762张) | ΔOI/Volume 44.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8762张（+49.7% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 70,254 张（Put 17,040 / Call 53,214），跨 2 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-11  C +123.9k / P +66.0k ｜ Activity HIGH ｜ 1D
12-14  C +48.4k / P +14.3k ｜ Activity HIGH ｜ 4D
12-16  C +9.2k / P +6.7k ｜ Activity HIGH ｜ 6D
12-18  C +22.1k / P +10.2k ｜ Activity HIGH ｜ 8D

📆 12-11 Forward Structure
存量OI: C 728.2k / P 430.5k，今日变化ΔOI: C +123.9k / P +66.0k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 130.0%，净 delta 敞口 1.1M shares
Top ΔOI: P 117 +17,040 ｜ C 150 +16,523 ｜ C 140 +12,682
仓位参考: Max Pain 135 ｜ Call Wall 140（+7.5%，弱）（OI 53.7k） ｜ Put Wall 120（-7.9%，弱）（OI 23.1k）
量化解读： 存量 Call 重｜ATM IV 130.0%｜历史 Rank 96%（近端代理）｜IV/RV 1.05×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 1,062,666 股

📆 12-14 Forward Structure
存量OI: C 105.2k / P 46.5k，今日变化ΔOI: C +48.4k / P +14.3k，平值价格ATM: C $3.85 / P $3.77 ｜ ATM IV 67.7%，净 delta 敞口 23k shares
仓位参考: Max Pain 134 ｜ Call Wall 140（+7.5%，弱）（OI 5.8k） ｜ Put Wall 130（-0.2%，弱）（OI 5.0k）
量化解读： 存量 Call 重｜ATM IV 67.7%｜历史 Rank 96%（近端代理）｜IV/RV 0.55×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 23,250 股

📆 12-16 Forward Structure
存量OI: C 38.3k / P 27.7k，今日变化ΔOI: C +9.2k / P +6.7k，平值价格ATM: C $4.75 / P $4.76 ｜ ATM IV 70.8%，净 delta 敞口 -24k shares
Top ΔOI: P 130 +1,443 ｜ C 135 +1,158
仓位参考: Max Pain 132 ｜ Call Wall 135（+3.7%，弱）（OI 1.9k） ｜ Put Wall 125（-4.0%）（OI 5.7k）
量化解读： 存量 Call 重｜ATM IV 70.8%｜历史 Rank 96%（近端代理）｜IV/RV 0.57×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 23,761 股

📆 12-18 Forward Structure
存量OI: C 1974.5k / P 1624.2k，今日变化ΔOI: C +22.1k / P +10.2k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 81.9%，净 delta 敞口 850k shares
Top ΔOI: C 165 +5,500 ｜ C 145 +4,619
仓位参考: Max Pain 160 ｜ Call Wall 130（-0.2%，弱）（OI 32.3k） ｜ Put Wall 120（-7.9%，弱）（OI 68.3k）
量化解读： 存量 Call 重｜ATM IV 81.9%｜历史 Rank 96%（近端代理）｜IV/RV 0.66×（近似）｜净 delta 敞口 正 849,951 股

📅 事件差分（观察，非因果）: 12-11（1D）ATM IV 130.0% vs 12-14 67.7%（差 +62.3pp）——覆盖 Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime RANGE | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-10/NVDA_morning.json