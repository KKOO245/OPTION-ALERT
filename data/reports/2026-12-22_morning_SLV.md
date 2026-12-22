# 期权晨报 2026-12-22（快照 10:20 ET）

📊 市场环境

SPY $728.78 ｜ QQQ $669.19
VIX 17.99 ↑5.8%（5D -29.2%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 44.1（fear）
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
🟡 **近现价集中开仓**: 12-23 36P ΔOI +2,172（距现价 -3.5%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-28 37P ΔOI +4,874 占该期限总 OI 26.6%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## SLV---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SLV  昨收 37.90 → 今开 37.13（-2.0%） | 较昨收变动（含盘初走势） ｜ 今日高 37.64 ｜ 低 37.10

Options: P/C成交量 0.38 | OI比 0.62 | ATM IV 48.7% | Skew -0.1pp | Term 0.91 | ExpMove ±2.4%（近端） | Rank 78%
量化视角： IV 历史高位（Rank 78%，期权偏贵）｜期限结构正常（Term 0.91）｜Put 保护异常便宜（Skew -0.1pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.62）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.38×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.62×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-23（1D）±2.4% ｜ 12-24（2D）±3.0% ｜ 12-28（6D）±4.2% ｜ 12-30（8D）±4.5%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 15,596,629 | GEX Change vs 上次快照 -10,681,034 | Flip: Primary Flip: 36.86（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 730 / LOW 306 / INVALID 844
结构观察区: Primary Flip 36.86（全链重定价，覆盖 99%）
Put Wall 35（弱结构｜现价高于该位 6.6%）
最近结构参考: Flip 37（现价高于该位 1.2%）
量化视角： 正 Gamma（1560万，无历史分位）｜正 Gamma 减弱（1068万）｜现价位于 Flip 上方 1.19%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 35（Put Wall，弱结构）；上方 38（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 37（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 43.0C — Vol 10,709 | 最新价 $0.10 | OI 4013→13685 (ΔOI +9672张) | ΔOI/Volume 90.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9672张（+241.0% vs前日OI），连续性待观察（方向未知）
12-28 37.0P — Vol 4,939 | 最新价 $0.46 | OI 86→4960 (ΔOI +4874张) | ΔOI/Volume 98.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4874张（+5667.4% vs前日OI），连续性待观察（方向未知）
01-15 30.0P — Vol 7,238 | 最新价 $0.11 | OI 25905→29031 (ΔOI +3126张) | ΔOI/Volume 43.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3126张（+12.1% vs前日OI），连续性待观察（方向未知）
12-24 40.0C — Vol 3,786 | 最新价 $0.13 | OI 7587→10486 (ΔOI +2899张) | ΔOI/Volume 76.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2899张（+38.2% vs前日OI），连续性待观察（方向未知）
12-23 43.0C — Vol 3,323 | 最新价 $0.01 | OI 308→2709 (ΔOI +2401张) | ΔOI/Volume 72.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2401张（+779.5% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 22,972 张（Put 8,000 / Call 14,972），跨 5 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-23  C +9.9k / P +7.6k ｜ Activity HIGH ｜ 1D
12-24  C +8.9k / P +2.2k ｜ Activity MEDIUM △ ｜ 2D
12-28  C +4.3k / P +6.2k ｜ Activity HIGH ｜ 6D
12-30  C +0.8k / P +0.7k ｜ Activity HIGH ｜ 8D

📆 12-23 Forward Structure
存量OI: C 22.4k / P 14.0k，今日变化ΔOI: C +9.9k / P +7.6k，平值价格ATM: C $0.37 / P $0.53 ｜ ATM IV 48.7%，净 delta 敞口 -62k shares
Top ΔOI: P 36 +2,172 ｜ P 34 +1,512
仓位参考: Max Pain 38 ｜ Call Wall 40（+7.2%）（OI 4.7k） ｜ Put Wall 36（-3.5%，弱）（OI 2.5k）
量化解读： 存量 Call 重｜ATM IV 48.7%｜历史 Rank 78%（近端代理）｜IV/RV 1.16×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 61,867 股

12-24（MEDIUM △）Top ΔOI: 40C +2,899
12-24（MEDIUM △）仓位参考: Max Pain 39 ｜ Call Wall 40（+7.2%，弱）（OI 10.5k） ｜ Put Wall 35（-6.2%）（OI 7.2k）

📆 12-28 Forward Structure
存量OI: C 9.6k / P 8.7k，今日变化ΔOI: C +4.3k / P +6.2k，平值价格ATM: C $0.76 / P $0.79 ｜ ATM IV 37.9%，净 delta 敞口 -215k shares
Top ΔOI: P 37 +4,874 ｜ C 40 +1,091
仓位参考: Max Pain 38 ｜ Call Wall 40（+7.2%，弱）（OI 1.6k） ｜ Put Wall 37（-0.8%）（OI 5.0k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 37.9%｜历史 Rank 78%（近端代理）｜IV/RV 0.91×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 215,445 股

📆 12-30 Forward Structure
存量OI: C 2.6k / P 1.7k，今日变化ΔOI: C +0.8k / P +0.7k，平值价格ATM: C $0.84 / P $0.84 ｜ ATM IV 42.3%，净 delta 敞口 7k shares
Top ΔOI: C 40 +512 ｜ P 38 +76
仓位参考: Max Pain 38 ｜ Call Wall 40（+7.2%）（OI 0.9k） ｜ Put Wall 36.5（-2.1%，弱）（OI 0.1k）
量化解读： 存量 Call 重｜ATM IV 42.3%｜历史 Rank 78%（近端代理）｜IV/RV 1.01×（近似）｜净 delta 敞口 正 6,567 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-22/SLV_morning.json