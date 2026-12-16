# 期权晚报 2026-12-16（快照 16:40 ET）

📊 市场环境

SPY $696.15 ｜ QQQ $638.94
VIX 23.77 ↓6.4%（5D +14.7%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 22.6（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-16 21:40） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-16 08:30　【高】零售销售 MoM　预测 0 ｜ 实际 0 ｜ 前值 0.3　✅ 今日已公布
- 周四 12-17 08:30　【高】新屋开工　预测 1.254 ｜ 实际 待公布 ｜ 前值 1.309
- 周四 12-17 08:30　【高】建筑许可 Prel　预测 1.31 ｜ 实际 待公布 ｜ 前值 1.295

🔍 重点速览
🟡 **近现价集中开仓**: 12-18 40C ΔOI +4,352（距现价 +4.6%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SLV---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SLV: 今开 38.36 → 收盘 38.25（-0.3%） ｜ 今日高 38.26 ｜ 低 37.31 ｜ 昨收 38.58 → 收盘 38.25（-0.9%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-23，窗口结束前不做对错判定）

Options: P/C成交量 0.86 | OI比 0.68 | ATM IV 57.4% | Skew -40.9pp | Term 0.88 | ExpMove ±0.0%（近端） | Rank 87%
量化视角： IV 历史高位（Rank 87%，期权偏贵）｜期限结构倒挂（Term 0.88，近月 IV 高于远月）｜Put 保护异常便宜（Skew -40.9pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.68）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.86×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.68×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-18（2D）±0.0% ｜ 12-21（5D）±4.5% ｜ 12-23（7D）±5.8% ｜ 12-24（8D）±0.0%
   ⇒ IV–VIX Spread: +33.6pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 28,425,502 | GEX Change vs 上次快照 8,681,303 | Flip: Primary Flip: 37.38（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 97%（带内） ｜ IV 有效性: VALID 886 / LOW 280 / INVALID 792
结构观察区: Primary Flip 37.38（全链重定价，覆盖 97%）
Put Wall 35（弱结构｜现价高于该位 9.3%）
最近结构参考: Flip 37（现价高于该位 2.3%）
量化视角： 正 Gamma（2843万，无历史分位）｜正 Gamma 增强（+868万）｜现价位于 Flip 上方 2.31%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 35（Put Wall，弱结构）；上方 38（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 37（全链重定价，覆盖 97%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 43.5C — Vol 255 | 最新价 $0.73 | OI 50184→60964 (ΔOI +10780张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增10780张（+21.5% vs前日OI），连续性待观察（方向未知）
01-08 50.0C — Vol 2,698 | 最新价 $0.10 | OI 382→7287 (ΔOI +6905张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6905张（+1807.6% vs前日OI），连续性待观察（方向未知）
12-18 39.0C — Vol 2,333 | 最新价 $0.70 | OI 6108→10514 (ΔOI +4406张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4406张（+72.1% vs前日OI），连续性待观察（方向未知）
12-18 35.0P — Vol 620 | 最新价 $0.07 | OI 17789→21148 (ΔOI +3359张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增3359张（+18.9% vs前日OI），值得跟踪（方向未知）
量化视角： 4 个事件合计 ΔOI ≈ 25,450 张（Put 3,359 / Call 22,091），跨 3 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-18  C +7.3k / P +19 ｜ Activity HIGH ｜ 2D
12-21  C +0.8k / P +0.6k ｜ Activity HIGH ｜ 5D
12-23  C +0.5k / P +0.4k ｜ Activity HIGH ｜ 7D
12-24  C +1.2k / P +0.3k ｜ Activity MEDIUM △ ｜ 8D

📆 12-18 Forward Structure
存量OI: C 588.8k / P 228.9k，今日变化ΔOI: C +7.3k / P +19，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 0.0%，净 delta 敞口 280k shares
Top ΔOI: C 40 +4,352 ｜ P 37 +1,792 ｜ P 38 -826
仓位参考: Max Pain 42 ｜ Call Wall 40（+4.6%，弱）（OI 17.4k） ｜ Put Wall 35（-8.5%，弱）（OI 20.9k）
量化解读： 存量 Call 重｜净 delta 敞口 正 280,401 股

📆 12-21 Forward Structure
存量OI: C 10.8k / P 6.3k，今日变化ΔOI: C +0.8k / P +0.6k，平值价格ATM: C $0.94 / P $0.80 ｜ ATM IV 48.9%，净 delta 敞口 -3k shares
Top ΔOI: C 41 +375 ｜ P 35 +320 ｜ C 41 +85
仓位参考: Max Pain 40 ｜ Call Wall 42（+9.8%，弱）（OI 1.9k） ｜ Put Wall 35.5（-7.2%，弱）（OI 1.5k）
量化解读： 存量 Call 重｜ATM IV 48.9%｜历史 Rank 87%（近端代理）｜IV/RV 0.97×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 2,562 股

📆 12-23 Forward Structure
存量OI: C 4.2k / P 1.6k，今日变化ΔOI: C +0.5k / P +0.4k，平值价格ATM: C $1.25 / P $0.98 ｜ ATM IV 52.2%，净 delta 敞口 -1k shares
Top ΔOI: C 42 +111 ｜ C 41 +101
仓位参考: Max Pain 39 ｜ Call Wall 40（+4.6%）（OI 2.1k） ｜ Put Wall 38.5（+0.7%）（OI 0.5k）
量化解读： 存量 Call 重｜ATM IV 52.2%｜历史 Rank 87%（近端代理）｜IV/RV 1.04×（近似）｜净 delta 敞口 负 1,141 股

12-24（MEDIUM △）Top ΔOI: 42C +299 ｜ 37P +286
12-24（MEDIUM △）仓位参考: Max Pain 40 ｜ Call Wall 42（+9.8%，弱）（OI 2.8k） ｜ Put Wall 35（-8.5%）（OI 7.8k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime RANGE | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 3 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-16/SLV_evening.json