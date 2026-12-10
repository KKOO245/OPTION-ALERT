# 期权晨报 2026-12-10（快照 10:20 ET）

📊 市场环境

SPY $702.34 ｜ QQQ $632.60
VIX 21.64 ↑4.4%（5D +17.2%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 24.1（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-11-23 15:59） —— 已自动降级 ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周四 12-10 08:30　【高】Core Inflation Rate MoM　预测 0.2 ｜ 实际 0.2 ｜ 前值 0.3　✅ 今日已公布
- 周四 12-10 08:30　【高】Core Inflation Rate YoY　预测 2.9 ｜ 实际 2.9 ｜ 前值 2.6　✅ 今日已公布
- 周四 12-10 08:30　【高】Inflation Rate MoM　预测 -0.1 ｜ 实际 -0.1 ｜ 前值 0.4　✅ 今日已公布
- 周四 12-10 08:30　【高】Inflation Rate YoY　预测 3.7 ｜ 实际 3.7 ｜ 前值 3.7　✅ 今日已公布

🔍 重点速览
🔴 **事件差分**: 12-11（1D）ATM IV 93.0% vs 12-18 71.1%（差 +21.9pp），覆盖 Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）


## NNE---YAHOO

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
NNE  昨收 7.68 → 今开 7.53（-2.0%） | 较昨收变动（含盘初走势） ｜ 今日高 7.69 ｜ 低 7.34

Options: P/C成交量 0.16 | OI比 0.29 | ATM IV 93.0% | Skew -43.8pp | Term 0.88 | ExpMove ±4.0%（近端） | Rank 30%
量化视角： IV 中性（Rank 30%）｜期限结构倒挂（Term 0.88，近月 IV 高于远月）｜Put 保护异常便宜（Skew -43.8pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.29）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.16×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.29×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-11（1D）±4.0% ｜ 12-31（21D）±32.8%
   ⇒ IV–VIX Spread: +71.3pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 201,672 | GEX Change vs 上次快照 8,857 | Flip: Primary Flip: 6.40（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 93%（带内） ｜ IV 有效性: VALID 151 / LOW 111 / INVALID 30
结构观察区: Primary Flip 6.40（全链重定价，覆盖 93%）
最近结构参考: Flip 6（现价高于该位 16.7%）
量化视角： 正 Gamma（20万，无历史分位）｜正 Gamma 增强（+1万）｜现价位于 Flip 上方 16.68%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 9（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 6（全链重定价，覆盖 93%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 9.5P — Vol 75 | 最新价 $1.75 | OI 27→37 (ΔOI +10张) | ΔOI/Volume 13.3% | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增10张（+37.0% vs前日OI），值得跟踪（方向未知）
12-11 7.0C — Vol 9 | 最新价 $0.55 | OI 9→15 (ΔOI +6张) | ΔOI/Volume 66.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6张（+66.7% vs前日OI），连续性待观察（方向未知）
12-31 9.0C — Vol 4 | 最新价 $0.48 | OI 36→40 (ΔOI +4张) | ΔOI/Volume 100.0% | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增4张（+11.1% vs前日OI），值得跟踪（方向未知）
12-31 10.0C — Vol 2 | 最新价 $0.20 | OI 44→45 (ΔOI +1张) | ΔOI/Volume 50.0% | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增1张（+2.3% vs前日OI），值得跟踪（方向未知）
01-08 10.0C — Vol 5 | 最新价 $0.27 | OI 9→10 (ΔOI +1张) | ΔOI/Volume 20.0% | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增1张（+11.1% vs前日OI），值得跟踪（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 22 张（Put 10 / Call 12），跨 4 个期限｜有实质成本保护 1 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-11  C +6 / P +0 ｜ Activity LOW ｜ 1D
12-18  C +0 / P +10 ｜ Activity LOW ｜ 8D
12-24  C +0 / P +0 ｜ Activity LOW ｜ 14D
12-31  C +4 / P +0 ｜ Activity LOW ｜ 21D

📆 12-11 Forward Structure
存量OI: C 2.1k / P 0.6k，今日变化ΔOI: C +6 / P +0，平值价格ATM: C $0.25 / P $0.05 ｜ ATM IV 93.0%，净 delta 敞口 459 shares
Top ΔOI: C 7 +6
仓位参考: Max Pain 9 ｜ Call Wall 8（+7.2%，弱）（OI 0.1k） ｜ Put Wall 8（+7.2%，弱）（OI 40）
量化解读： 存量 Call 重｜ATM IV 93.0%｜历史 Rank 30%（近端代理）｜IV/RV 1.07×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 459 股

12-18（Activity LOW）仓位参考: Max Pain 10 ｜ Put Wall 8（+7.2%，弱）（OI 0.1k）

12-24（Activity LOW）仓位参考: Max Pain 11 ｜ Call Wall 8（+7.2%，弱）（OI 20） ｜ Put Wall 8（+7.2%，弱）（OI 30）

12-31（Activity LOW）仓位参考: Max Pain 10 ｜ Put Wall 8（+7.2%，弱）（OI 19）

📅 事件差分（观察，非因果）: 12-11（1D）ATM IV 93.0% vs 12-18 71.1%（差 +21.9pp）——覆盖 Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup C v1 — Core Conditions
Price Regime DOWN | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 1 ｜ ? 1（? put_buy_confirmation）
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_mdd >= 0.03 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-10/NNE_morning.json