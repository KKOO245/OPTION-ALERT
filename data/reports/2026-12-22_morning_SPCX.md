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
🟡 **近现价集中开仓**: 12-23 145P ΔOI +5,463（距现价 -3.0%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-23 160C ΔOI +13,212 占该期限总 OI 17.1%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## SPCX---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SPCX  昨收 151.77 → 今开 151.04（-0.5%） | 较昨收变动（含盘初走势） ｜ 今日高 152.60 ｜ 低 148.68

Options: P/C成交量 0.88 | OI比 0.80 | ATM IV 49.9% | Skew 1.3pp | Term 1.11 | ExpMove ±2.3%（近端） | Rank 24%
量化视角： IV 历史低位（Rank 24%，期权偏便宜）｜期限结构正常（Term 1.11）｜保护溢价薄（Skew 1.3pp）｜存量 Call 偏重（OI比 0.80）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.88×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.80×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-23（1D）±2.3% ｜ 12-24（2D）±0.0% ｜ 12-28（6D）±3.6% ｜ 12-30（8D）±4.3%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 75,053,305 | GEX Change vs 上次快照 -43,220,278 | Flip: Primary Flip: 145.43（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 654 / LOW 229 / INVALID 1515
结构观察区: Primary Flip 145.43（全链重定价，覆盖 99%）
Call Wall 160（弱结构｜现价低于该位 6.6%）
最近结构参考: Flip 145（现价高于该位 2.8%）
量化视角： 正 Gamma（7505万，无历史分位）｜正 Gamma 减弱（4322万）｜现价位于 Flip 上方 2.77%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 150（MaxPain，仅结算参考） / 160（Call Wall，弱结构）。
• Gamma 区域：切换参考 145（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-23 160.0C — Vol 22,205 | 最新价 $0.20 | OI 1417→14629 (ΔOI +13212张) | ΔOI/Volume 59.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增13212张（+932.4% vs前日OI），连续性待观察（方向未知）
01-15 138.0P — Vol 10,346 | 最新价 $1.90 | OI 0→10299 (ΔOI +10299张) | ΔOI/Volume 99.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增10299张（前日OI缺失），连续性待观察（方向未知）
12-31 143.0P — Vol 6,092 | 最新价 $1.00 | OI 205→5978 (ΔOI +5773张) | ΔOI/Volume 94.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5773张（+2816.1% vs前日OI），连续性待观察（方向未知）
12-24 160.0C — Vol 17,649 | 最新价 $0.31 | OI 17241→22851 (ΔOI +5610张) | ΔOI/Volume 31.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5610张（+32.5% vs前日OI），连续性待观察（方向未知）
12-23 145.0P — Vol 10,245 | 最新价 $0.30 | OI 5566→11029 (ΔOI +5463张) | ΔOI/Volume 53.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5463张（+98.2% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 40,357 张（Put 21,535 / Call 18,822），跨 4 个期限｜近端保护（2 档，距现价 ≤5%，权利金合计约 $2M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-23  C +28.3k / P +16.2k ｜ Activity HIGH ｜ 1D
12-24  C +15.5k / P +10.2k ｜ Activity HIGH ｜ 2D
12-28  C +5.2k / P +1.8k ｜ Activity HIGH ｜ 6D
12-30  C +1.7k / P +0.6k ｜ Activity HIGH ｜ 8D

📆 12-23 Forward Structure
存量OI: C 42.9k / P 34.2k，今日变化ΔOI: C +28.3k / P +16.2k，平值价格ATM: C $1.90 / P $1.59 ｜ ATM IV 49.9%，净 delta 敞口 -155k shares
Top ΔOI: C 160 +13,212 ｜ P 145 +5,463 ｜ C 155 +3,846
仓位参考: Max Pain 150 ｜ Call Wall 160（+7.0%）（OI 14.6k） ｜ Put Wall 145（-3.0%）（OI 11.0k）
量化解读： 存量 Call 重｜ATM IV 49.9%｜历史 Rank 24%（近端代理）｜IV/RV 1.37×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 154,834 股

📆 12-24 Forward Structure
存量OI: C 122.5k / P 79.9k，今日变化ΔOI: C +15.5k / P +10.2k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 55.8%，净 delta 敞口 -373k shares
Top ΔOI: C 160 +5,610 ｜ C 155 +3,726 ｜ C 157 +2,232
仓位参考: Max Pain 145 ｜ Call Wall 160（+7.0%，弱）（OI 22.9k） ｜ Put Wall 140（-6.3%）（OI 9.3k）
量化解读： 存量 Call 重｜ATM IV 55.8%｜历史 Rank 24%（近端代理）｜IV/RV 1.54×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 373,219 股

📆 12-28 Forward Structure
存量OI: C 15.6k / P 5.1k，今日变化ΔOI: C +5.2k / P +1.8k，平值价格ATM: C $2.98 / P $2.35 ｜ ATM IV 33.8%，净 delta 敞口 4k shares
Top ΔOI: C 160 +1,535 ｜ C 155 +777
仓位参考: Max Pain 143 ｜ Call Wall 140（-6.3%，弱）（OI 3.0k） ｜ Put Wall 147（-1.6%，弱）（OI 0.7k）
量化解读： 存量 Call 重｜ATM IV 33.8%｜历史 Rank 24%（近端代理）｜IV/RV 0.93×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 4,404 股

📆 12-30 Forward Structure
存量OI: C 4.0k / P 2.0k，今日变化ΔOI: C +1.7k / P +0.6k，平值价格ATM: C $3.61 / P $2.85 ｜ ATM IV 37.7%，净 delta 敞口 37k shares
Top ΔOI: C 147 +482 ｜ C 160 +277 ｜ C 155 +229
仓位参考: Max Pain 147 ｜ Call Wall 160（+7.0%，弱）（OI 0.7k） ｜ Put Wall 137（-8.3%，弱）（OI 0.3k）
量化解读： 存量 Call 重｜ATM IV 37.7%｜历史 Rank 24%（近端代理）｜IV/RV 1.04×（近似）｜净 delta 敞口 正 36,925 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-22/SPCX_morning.json