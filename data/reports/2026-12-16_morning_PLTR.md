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
🟡 **事件差分**: 12-18 ATM IV 72.8% vs 12-24 58.4%（差 +14.3pp）
   ⇒ 覆盖事件的期限隐含波动相对相邻期限偏高（观察，非因果）
🟡 **近现价集中开仓**: 12-18 175C ΔOI -1,776（距现价 -2.2%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## PLTR---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
PLTR  昨收 177.96 → 今开 179.81（+1.0%） | 较昨收变动（含盘初走势） ｜ 今日高 182.41 ｜ 低 175.50

Options: P/C成交量 0.45 | OI比 0.93 | ATM IV 72.8% | Skew 6.6pp | Term 0.72 | ExpMove ±5.0%（近端） | Rank 80%
量化视角： IV 历史高位（Rank 80%，期权偏贵）｜期限结构倒挂（Term 0.72，近月 IV 高于远月）｜保护溢价显著（Skew 6.6pp，Put 明显贵于 Call）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.45×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.93×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-18（2D）±5.0% ｜ 12-24（8D）±7.2% ｜ 12-31（15D）±9.1% ｜ 01-08（23D）±10.8%
   ⇒ IV–VIX Spread: +48.4pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 52,503,371 | GEX Change vs 上次快照 2,974,322 | Flip: Primary Flip: 168.33（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 357 / LOW 210 / INVALID 161
结构观察区: Primary Flip 168.33（全链重定价，覆盖 99%）
最近结构参考: Flip 168（现价高于该位 6.3%）
量化视角： 正 Gamma（5250万，无历史分位）｜正 Gamma 增强（+297万）｜现价位于 Flip 上方 6.28%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 145（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 168（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 220.0C — Vol 6,180 | 最新价 $0.88 | OI 10109→14671 (ΔOI +4562张) | ΔOI/Volume 73.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4562张（+45.1% vs前日OI），连续性待观察（方向未知）
01-15 200.0C — Vol 5,649 | 最新价 $3.40 | OI 22571→26480 (ΔOI +3909张) | ΔOI/Volume 69.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3909张（+17.3% vs前日OI），连续性待观察（方向未知）
01-15 170.0P — Vol 3,426 | 最新价 $7.40 | OI 8368→10204 (ΔOI +1836张) | ΔOI/Volume 53.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1836张（+21.9% vs前日OI），连续性待观察（方向未知）
12-24 190.0C — Vol 2,237 | 最新价 $2.10 | OI 4651→6391 (ΔOI +1740张) | ΔOI/Volume 77.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1740张（+37.4% vs前日OI），连续性待观察（方向未知）
12-18 190.0C — Vol 9,117 | 最新价 $0.75 | OI 17229→18778 (ΔOI +1549张) | ΔOI/Volume 17.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1549张（+9.0% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 13,596 张（Put 1,836 / Call 11,760），跨 3 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $1M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-18  C +3.5k / P +1.6k ｜ Activity MEDIUM △ ｜ 2D
12-24  C +3.9k / P +0.9k ｜ Activity HIGH ｜ 8D
12-31  C +0.9k / P +0.3k ｜ Activity HIGH ｜ 15D
01-08  C +0.5k / P +0.2k ｜ Activity HIGH ｜ 23D

📆 12-18 Forward Structure
存量OI: C 322.1k / P 299.2k，今日变化ΔOI: C +3.5k / P +1.6k，平值价格ATM: C $3.55 / P $5.45 ｜ ATM IV 72.8%，净 delta 敞口 -105k shares
Top ΔOI: C 175 -1,776 ｜ C 190 +1,549 ｜ C 185 +1,461
仓位参考: Max Pain 145 ｜ Call Wall 190（+6.2%，弱）（OI 18.8k） ｜ Put Wall 170（-5.0%，弱）（OI 7.9k）
量化解读： 存量两侧均衡｜ATM IV 72.8%｜历史 Rank 80%（近端代理）｜IV/RV 1.76×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 104,947 股

📆 12-24 Forward Structure
存量OI: C 32.4k / P 17.4k，今日变化ΔOI: C +3.9k / P +0.9k，平值价格ATM: C $5.60 / P $7.25 ｜ ATM IV 58.4%，净 delta 敞口 45k shares
Top ΔOI: C 190 +1,740 ｜ C 195 +725
仓位参考: Max Pain 172 ｜ Call Wall 190（+6.2%，弱）（OI 6.4k） ｜ Put Wall 170（-5.0%，弱）（OI 1.4k）
量化解读： 存量 Call 重｜ATM IV 58.4%｜历史 Rank 80%（近端代理）｜IV/RV 1.41×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 45,048 股

📆 12-31 Forward Structure
存量OI: C 17.9k / P 11.6k，今日变化ΔOI: C +0.9k / P +0.3k，平值价格ATM: C $7.50 / P $8.72 ｜ ATM IV 53.8%，净 delta 敞口 9k shares
Top ΔOI: C 190 +206
仓位参考: Max Pain 175 ｜ Call Wall 190（+6.2%，弱）（OI 1.6k） ｜ Put Wall 170（-5.0%，弱）（OI 1.4k）
量化解读： 存量 Call 重｜ATM IV 53.8%｜历史 Rank 80%（近端代理）｜IV/RV 1.30×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 8,879 股

📆 01-08 Forward Structure
存量OI: C 10.6k / P 4.2k，今日变化ΔOI: C +0.5k / P +0.2k，平值价格ATM: C $9.00 / P $10.24 ｜ ATM IV 52.7%，净 delta 敞口 8k shares
仓位参考: Max Pain 175 ｜ Call Wall 180（+0.6%）（OI 2.5k） ｜ Put Wall 180（+0.6%，弱）（OI 0.4k）
量化解读： 存量 Call 重｜ATM IV 52.7%｜历史 Rank 80%（近端代理）｜IV/RV 1.28×（近似）｜净 delta 敞口 正 7,691 股

📅 事件差分（观察，非因果）: 12-18（2D）ATM IV 72.8% vs 12-24 58.4%（差 +14.3pp）——覆盖 零售销售 MoM、新屋开工、建筑许可 Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-16/PLTR_morning.json