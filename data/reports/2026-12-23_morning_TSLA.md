# 期权晨报 2026-12-23（快照 10:21 ET）

📊 市场环境

SPY $734.46 ｜ QQQ $677.26
VIX 16.75 ↓1.5%（5D -34.1%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 48.7（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-23 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-23 08:30　【高】Personal Spending MoM　预测 0.3 ｜ 实际 0.4 ｜ 前值 0.2　✅ 今日已公布
- 周三 12-23 08:30　【高】PCE 物价 Price Index MoM　预测 0.2 ｜ 实际 0.2 ｜ 前值 0.3　✅ 今日已公布
- 周三 12-23 08:30　【高】Personal Income MoM　预测 0.3 ｜ 实际 0.3 ｜ 前值 0.8　✅ 今日已公布
- 周三 12-23 08:30　【高】GDP 增速 Rate QoQ Final　预测 4.3 ｜ 实际 4.3 ｜ 前值 2.2　✅ 今日已公布
- 周三 12-23 08:30　【高】耐用品订单 Orders MoM　预测 -0.6 ｜ 实际 -1.6 ｜ 前值 0.2　✅ 今日已公布

🔍 重点速览
🟡 **事件差分**: 12-24 ATM IV 39.6% vs 12-28 27.0%（差 +12.6pp）
   ⇒ 覆盖事件的期限隐含波动相对相邻期限偏高（观察，非因果）
🟡 **近现价集中开仓**: 12-24 400C ΔOI +3,217（距现价 +3.4%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## TSLA---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
TSLA  昨收 392.16 → 今开 391.62（-0.1%） | 较昨收变动（含盘初走势） ｜ 今日高 391.89 ｜ 低 385.18

Options: P/C成交量 0.87 | OI比 1.09 | ATM IV 43.6% | Skew 1.6pp | Term 1.06 | ExpMove ±1.8%（近端） | Rank 20%
量化视角： IV 历史低位（Rank 20%，期权偏便宜）｜期限结构正常（Term 1.06）｜保护溢价薄（Skew 1.6pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.87×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 1.09×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-24（1D）±1.8% ｜ 12-28（5D）±2.6% ｜ 12-30（7D）±3.6% ｜ 12-31（8D）±4.2%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 84,074,593 | GEX Change vs 上次快照 -28,734,302 | Flip: Primary Flip: 375.36（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 98%（带内） ｜ IV 有效性: VALID 1148 / LOW 467 / INVALID 1501
结构观察区: Primary Flip 375.36（全链重定价，覆盖 98%）
最近结构参考: Flip 375（现价高于该位 3.1%）
量化视角： 正 Gamma（8407万，无历史分位）｜正 Gamma 减弱（2873万）｜现价位于 Flip 上方 3.11%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 390（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 375（全链重定价，覆盖 98%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 240.0P — Vol 10,000 | 最新价 $0.06 | OI 1172→10960 (ΔOI +9788张) | ΔOI/Volume 97.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9788张（+835.1% vs前日OI），连续性待观察（方向未知）
12-23 387.5P — Vol 50,576 | 最新价 $1.57 | OI 1056→6122 (ΔOI +5066张) | ΔOI/Volume 10.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5066张（+479.7% vs前日OI），连续性待观察（方向未知）
12-24 260.0P — Vol 10,654 | 最新价 $0.01 | OI 7798→12521 (ΔOI +4723张) | ΔOI/Volume 44.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4723张（+60.6% vs前日OI），连续性待观察（方向未知）
12-23 400.0C — Vol 40,481 | 最新价 $0.92 | OI 4517→7982 (ΔOI +3465张) | ΔOI/Volume 8.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3465张（+76.7% vs前日OI），连续性待观察（方向未知）
12-24 400.0C — Vol 14,471 | 最新价 $1.82 | OI 9250→12467 (ΔOI +3217张) | ΔOI/Volume 22.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3217张（+34.8% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 26,259 张（Put 19,577 / Call 6,682），跨 3 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $1M，买/卖方向不可观测）｜远端彩票/名义（2 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 58.3k / P 63.6k，今日成交量: C 129.7k / P 112.5k，平值价格ATM: C $1.32 / P $2.45 ｜ ATM IV 43.6%，预期波动 ±1.0%，Max Pain 390
Top ΔOI: P 387 +5,066 ｜ C 400 +3,465 ｜ P 385 +3,196

📆 Forward Expiration Structure

12-24  C +8.2k / P +11.9k ｜ Activity HIGH ｜ 1D
12-28  C +5.8k / P +3.8k ｜ Activity HIGH ｜ 5D
12-30  C +1.5k / P +1.1k ｜ Activity HIGH ｜ 7D
12-31  C +13.2k / P +19.5k ｜ Activity HIGH ｜ 8D

📆 12-24 Forward Structure
存量OI: C 153.2k / P 182.3k，今日变化ΔOI: C +8.2k / P +11.9k，平值价格ATM: C $3.08 / P $3.80 ｜ ATM IV 39.6%，净 delta 敞口 -53k shares
Top ΔOI: C 400 +3,217 ｜ C 402 +1,153
仓位参考: Max Pain 380 ｜ Call Wall 380（-1.8%，弱）（OI 13.5k）
量化解读： 存量 Put 重｜ATM IV 39.6%｜历史 Rank 20%（近端代理）｜IV/RV 0.78×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 52,901 股

📆 12-28 Forward Structure
存量OI: C 16.4k / P 9.6k，今日变化ΔOI: C +5.8k / P +3.8k，平值价格ATM: C $4.65 / P $5.40 ｜ ATM IV 27.0%，净 delta 敞口 11k shares
Top ΔOI: C 400 +1,123 ｜ C 395 +1,005
仓位参考: Max Pain 385 ｜ Call Wall 400（+3.4%）（OI 2.5k） ｜ Put Wall 380（-1.8%，弱）（OI 0.9k）
量化解读： 存量 Call 重｜ATM IV 27.0%｜历史 Rank 20%（近端代理）｜IV/RV 0.53×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 10,740 股

📆 12-30 Forward Structure
存量OI: C 11.4k / P 3.5k，今日变化ΔOI: C +1.5k / P +1.1k，平值价格ATM: C $6.87 / P $7.20 ｜ ATM IV 33.0%，净 delta 敞口 6k shares
Top ΔOI: P 387 +256 ｜ C 400 +253
仓位参考: Max Pain 388 ｜ Call Wall 397.5（+2.7%）（OI 5.1k） ｜ Put Wall 390（+0.8%，弱）（OI 0.4k）
量化解读： 存量 Call 重｜ATM IV 33.0%｜历史 Rank 20%（近端代理）｜IV/RV 0.65×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 5,768 股

📆 12-31 Forward Structure
存量OI: C 101.9k / P 92.6k，今日变化ΔOI: C +13.2k / P +19.5k，平值价格ATM: C $7.70 / P $8.46 ｜ ATM IV 35.0%，净 delta 敞口 233k shares
Top ΔOI: P 240 +9,788 ｜ C 395 +3,151 ｜ C 400 +2,759
仓位参考: Max Pain 380 ｜ Call Wall 400（+3.4%，弱）（OI 9.0k） ｜ Put Wall 390（+0.8%，弱）（OI 4.9k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 35.0%｜历史 Rank 20%（近端代理）｜IV/RV 0.69×（近似）｜净 delta 敞口 正 232,663 股

📅 事件差分（观察，非因果）: 12-24（1D）ATM IV 39.6% vs 12-28 27.0%（差 +12.6pp）——覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-23/TSLA_morning.json