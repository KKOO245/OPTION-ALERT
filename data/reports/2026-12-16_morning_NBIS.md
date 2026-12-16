# 期权晨报 2026-12-16（快照 09:08 ET）

📊 市场环境

SPY $697.02 ｜ QQQ $638.94
VIX 24.38 ↓4.0%（5D +17.6%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 22.6（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-16 14:08） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-16 08:30　【高】零售销售 MoM　预测 0 ｜ 实际 0 ｜ 前值 0.3　✅ 今日已公布
- 周四 12-17 08:30　【高】新屋开工　预测 1.254 ｜ 实际 待公布 ｜ 前值 1.309
- 周四 12-17 08:30　【高】建筑许可 Prel　预测 1.31 ｜ 实际 待公布 ｜ 前值 1.295

🔍 重点速览
🔴 **事件差分**: 12-18（2D）ATM IV 138.4% vs 12-24 117.0%（差 +21.4pp），覆盖 零售销售 MoM、新屋开工、建筑许可 Prel
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-24 90C ΔOI +511（距现价 +2.0%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## NBIS---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
NBIS  昨收 85.57 → 今开 86.90（+1.6%） | 较昨收变动（含盘初走势） ｜ 今日高 91.29 ｜ 低 84.10

Options: P/C成交量 0.86 | OI比 0.53 | ATM IV 138.4% | Skew 6.9pp | Term 0.80 | ExpMove ±9.9%（近端） | Rank 81%
量化视角： IV 历史高位（Rank 81%，期权偏贵）｜期限结构倒挂（Term 0.80，近月 IV 高于远月）｜保护溢价显著（Skew 6.9pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.53）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.86×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.53×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-18（2D）±9.9% ｜ 12-24（8D）±14.2% ｜ 12-31（15D）±18.8% ｜ 01-08（23D）±22.7%
   ⇒ IV–VIX Spread: +114.0pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -4,691,428 | GEX Change vs 上次快照 5,658,792 | Flip: Primary Flip: 91.07（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 507 / LOW 126 / INVALID 191
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 91.07（全链重定价，覆盖 100%）
最近结构参考: Flip 91（现价低于该位 3.1%）
量化视角： 负 Gamma（469万，无历史分位）｜负 Gamma 缓解（+566万）｜现价位于 Flip 下方 3.10%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 95（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 91（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 440.0C — Vol 1,109 | 最新价 $0.01 | OI 4530→5637 (ΔOI +1107张) | ΔOI/Volume 99.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1107张（+24.4% vs前日OI），连续性待观察（方向未知）
12-18 95.0C — Vol 2,868 | 最新价 $1.25 | OI 4450→5317 (ΔOI +867张) | ΔOI/Volume 30.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增867张（+19.5% vs前日OI），连续性待观察（方向未知）
12-18 70.0P — Vol 2,948 | 最新价 $0.33 | OI 5129→5992 (ΔOI +863张) | ΔOI/Volume 29.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增863张（+16.8% vs前日OI），连续性待观察（方向未知）
12-18 100.0C — Vol 5,463 | 最新价 $0.58 | OI 8893→9755 (ΔOI +862张) | ΔOI/Volume 15.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增862张（+9.7% vs前日OI），连续性待观察（方向未知）
12-18 102.0C — Vol 1,057 | 最新价 $0.47 | OI 411→1028 (ΔOI +617张) | ΔOI/Volume 58.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增617张（+150.1% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 4,316 张（Put 863 / Call 3,453），跨 2 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-18  C +6.5k / P -2.3k ｜ Activity HIGH ｜ 2D
12-24  C +2.3k / P +1.4k ｜ Activity HIGH ｜ 8D
12-31  C +0.4k / P +0.3k ｜ Activity MEDIUM △ ｜ 15D
01-08  C +0.7k / P +0.3k ｜ Activity HIGH ｜ 23D

📆 12-18 Forward Structure
存量OI: C 201.2k / P 107.3k，今日变化ΔOI: C +6.5k / P -2.3k，平值价格ATM: C $3.25 / P $5.46 ｜ ATM IV 138.4%，净 delta 敞口 491k shares
Top ΔOI: P 125 -2,542 ｜ C 95 +867
仓位参考: Max Pain 95 ｜ Call Wall 95（+7.6%，弱）（OI 5.3k） ｜ Put Wall 80（-9.3%，弱）（OI 8.8k）
量化解读： 存量 Call 重｜ATM IV 138.4%｜历史 Rank 81%（近端代理）｜IV/RV 1.32×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 490,640 股

📆 12-24 Forward Structure
存量OI: C 23.4k / P 13.8k，今日变化ΔOI: C +2.3k / P +1.4k，平值价格ATM: C $5.32 / P $7.20 ｜ ATM IV 117.0%，净 delta 敞口 30k shares
Top ΔOI: C 90 +511 ｜ P 85 +356
仓位参考: Max Pain 95 ｜ Call Wall 90（+2.0%，弱）（OI 0.9k） ｜ Put Wall 87（-1.4%，弱）（OI 1.4k）
量化解读： 存量 Call 重｜ATM IV 117.0%｜历史 Rank 81%（近端代理）｜IV/RV 1.11×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 30,220 股

12-31（MEDIUM △）Top ΔOI: 85P +112
12-31（MEDIUM △）仓位参考: Max Pain 95 ｜ Call Wall 95（+7.6%，弱）（OI 0.5k） ｜ Put Wall 85（-3.7%，弱）（OI 0.8k）

📆 01-08 Forward Structure
存量OI: C 5.0k / P 4.3k，今日变化ΔOI: C +0.7k / P +0.3k，平值价格ATM: C $8.11 / P $11.95 ｜ ATM IV 108.6%，净 delta 敞口 5k shares
Top ΔOI: C 105 +551 ｜ P 85 +112 ｜ P 80 +76
仓位参考: Max Pain 95 ｜ Put Wall 90（+2.0%）（OI 1.2k）
量化解读： 存量两侧均衡｜ATM IV 108.6%｜历史 Rank 81%（近端代理）｜IV/RV 1.03×（近似）｜净 delta 敞口 正 5,361 股

📅 事件差分（观察，非因果）: 12-18（2D）ATM IV 138.4% vs 12-24 117.0%（差 +21.4pp）——覆盖 零售销售 MoM、新屋开工、建筑许可 Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 3 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-16/NBIS_morning.json