# 期权晚报 2026-12-17（快照 16:40 ET）

📊 市场环境

SPY $719.14 ｜ QQQ $667.39
VIX 20.38 ↓14.3%（5D -22.3%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 32.0（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-17 21:40） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周四 12-17 08:30　【高】新屋开工　预测 1.254 ｜ 实际 1.191 ｜ 前值 1.282　✅ 今日已公布
- 周四 12-17 08:30　【高】建筑许可 Prel　预测 1.31 ｜ 实际 1.191 ｜ 前值 1.295　✅ 今日已公布

🔍 重点速览
🔴 **事件差分**: 12-18（1D）ATM IV 149.3% vs 12-24 102.1%（差 +47.2pp），覆盖 新屋开工、建筑许可 Prel
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-18 95C ΔOI +2,619（距现价 -1.6%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SNDK---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SNDK: 今开 96.13 → 收盘 96.55（+0.4%） ｜ 今日高 98.44 ｜ 低 93.10 ｜ 昨收 92.01 → 收盘 96.55（+4.9%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-24，窗口结束前不做对错判定）

Options: P/C成交量 0.80 | OI比 0.72 | ATM IV 149.3% | Skew -0.1pp | Term 0.62 | ExpMove ±6.3%（近端） | Rank 89%
量化视角： IV 历史高位（Rank 89%，期权偏贵）｜期限结构倒挂（Term 0.62，近月 IV 高于远月）｜Put 保护异常便宜（Skew -0.1pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.72）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.80×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.72×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-18（1D）±6.3% ｜ 12-24（7D）±11.1% ｜ 12-31（14D）±14.8% ｜ 01-08（22D）±18.0%
   ⇒ IV–VIX Spread: +128.9pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 30,336,724 | GEX Change vs 上次快照 3,857,369 | Flip: Primary Flip: 90.20（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 98%（带内） ｜ IV 有效性: VALID 919 / LOW 576 / INVALID 617
结构观察区: Primary Flip 90.20（全链重定价，覆盖 98%）
Call Wall 100（弱结构｜现价低于该位 3.4%）
最近结构参考: Call Wall 100（现价低于该位 3.4%）
量化视角： 正 Gamma（3034万，无历史分位）｜正 Gamma 增强（+386万）｜现价位于 Flip 上方 7.04%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 90（MaxPain，仅结算参考）；上方 100（Call Wall，弱结构）。
• Gamma 区域：切换参考 90（全链重定价，覆盖 98%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 95.0C — Vol 17,684 | 最新价 $3.84 | OI 9805→12424 (ΔOI +2619张) | ΔOI/Volume 14.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2619张（+26.7% vs前日OI），连续性待观察（方向未知）
12-18 100.0C — Vol 45,078 | 最新价 $1.69 | OI 16454→18981 (ΔOI +2527张) | ΔOI/Volume 5.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2527张（+15.4% vs前日OI），连续性待观察（方向未知）
12-18 88.75P — Vol 3,773 | 最新价 $0.57 | OI 3568→5715 (ΔOI +2147张) | ΔOI/Volume 56.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2147张（+60.2% vs前日OI），连续性待观察（方向未知）
01-15 115.0C — Vol 1,429 | 最新价 $4.18 | OI 3393→5105 (ΔOI +1712张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1712张（+50.5% vs前日OI），连续性待观察（方向未知）
12-18 75.0P — Vol 1,094 | 最新价 $0.03 | OI 45733→47207 (ΔOI +1474张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增1474张（+3.2% vs前日OI），值得跟踪（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 10,479 张（Put 3,621 / Call 6,858），跨 2 个期限｜远端彩票/名义（1 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-18  C +8.3k / P +0.9k ｜ Activity MEDIUM △ ｜ 1D
12-24  C +5.1k / P +3.4k ｜ Activity HIGH ｜ 7D
12-31  C +2.2k / P -0.1k ｜ Activity MEDIUM △ ｜ 14D
01-08  C +1.1k / P +0.4k ｜ Activity HIGH ｜ 22D

📆 12-18 Forward Structure
存量OI: C 662.1k / P 479.7k，今日变化ΔOI: C +8.3k / P +0.9k，平值价格ATM: C $3.20 / P $2.90 ｜ ATM IV 149.3%，净 delta 敞口 304k shares
Top ΔOI: C 95 +2,619 ｜ C 100 +2,527 ｜ P 88 +2,147
仓位参考: Max Pain 90 ｜ Call Wall 100（+3.6%，弱）（OI 19.0k） ｜ Put Wall 87.5（-9.4%，弱）（OI 17.5k）
量化解读： 存量 Call 重｜ATM IV 149.3%｜历史 Rank 89%（近端代理）｜IV/RV 1.26×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 303,535 股

📆 12-24 Forward Structure
存量OI: C 67.8k / P 43.3k，今日变化ΔOI: C +5.1k / P +3.4k，平值价格ATM: C $5.44 / P $5.30 ｜ ATM IV 102.1%，净 delta 敞口 155k shares
Top ΔOI: C 105 +934 ｜ C 92 +485 ｜ P 90 +452
仓位参考: Max Pain 91 ｜ Call Wall 95（-1.6%，弱）（OI 3.5k） ｜ Put Wall 87.5（-9.4%，弱）（OI 1.8k）
量化解读： 存量 Call 重｜ATM IV 102.1%｜历史 Rank 89%（近端代理）｜IV/RV 0.86×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 154,712 股

12-31（MEDIUM △）Top ΔOI: 80P -1,384 ｜ 95C +703
12-31（MEDIUM △）仓位参考: Max Pain 91 ｜ Call Wall 100（+3.6%，弱）（OI 3.2k） ｜ Put Wall 90（-6.8%，弱）（OI 1.4k）

📆 01-08 Forward Structure
存量OI: C 16.7k / P 10.0k，今日变化ΔOI: C +1.1k / P +0.4k，平值价格ATM: C $9.51 / P $7.90 ｜ ATM IV 94.0%，净 delta 敞口 33k shares
Top ΔOI: C 115 +428 ｜ C 105 +422 ｜ P 90 +140
仓位参考: Max Pain 90 ｜ Call Wall 100（+3.6%，弱）（OI 3.2k） ｜ Put Wall 90（-6.8%，弱）（OI 1.4k）
量化解读： 存量 Call 重｜ATM IV 94.0%｜历史 Rank 89%（近端代理）｜IV/RV 0.79×（近似）｜净 delta 敞口 正 33,337 股

📅 事件差分（观察，非因果）: 12-18（1D）ATM IV 149.3% vs 12-24 102.1%（差 +47.2pp）——覆盖 新屋开工、建筑许可 Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-17/SNDK_evening.json