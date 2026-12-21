# 期权晨报 2026-12-21（快照 10:21 ET）

📊 市场环境

SPY $730.60 ｜ QQQ $675.47
VIX 17.79 ↑2.3%（5D -27.7%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 40.3（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-21 15:21） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-23 08:30　【高】Personal Spending MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】PCE 物价 Price Index MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】Personal Income MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.7
- 周三 12-23 08:30　【高】GDP 增速 Rate QoQ Final　预测 4.3 ｜ 实际 待公布 ｜ 前值 2.2
- 周三 12-23 08:30　【高】耐用品订单 Orders MoM　预测 -0.6 ｜ 实际 待公布 ｜ 前值 0.2

🔍 重点速览
🟡 **近现价集中开仓**: 12-24 212C ΔOI +5,426（距现价 +2.7%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 01-08 120P ΔOI +4,208 占该期限总 OI 16.2%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## PLTR---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
PLTR  昨收 204.26 → 今开 206.42（+1.1%） | 较昨收变动（含盘初走势） ｜ 今日高 210.97 ｜ 低 205.55

Options: P/C成交量 0.35 | OI比 0.40 | ATM IV 47.3% | Skew 3.6pp | Term 0.93 | ExpMove ±3.6%（近端） | Rank 17%
量化视角： IV 历史低位（Rank 17%，期权偏便宜）｜期限结构正常（Term 0.93）｜保护溢价中性（Skew 3.6pp）｜存量 Call 偏重（OI比 0.40）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.35×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.40×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-24（3D）±3.6% ｜ 12-31（10D）±5.7% ｜ 01-08（18D）±8.2% ｜ 01-15（25D）±9.2%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 83,115,338 | GEX Change vs 上次快照 18,428,510 | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 390 / LOW 104 / INVALID 166
结构观察区: NO_CROSS
Call Wall 200（现价高于该位 3.5%）
最近结构参考: Call Wall 200（现价高于该位 3.5%）
量化视角： 正 Gamma（8312万，无历史分位）｜正 Gamma 增强（+1843万）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 185（MaxPain，仅结算参考） / 200（Call Wall）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-24 212.5C — Vol 7,780 | 最新价 $1.25 | OI 165→5591 (ΔOI +5426张) | ΔOI/Volume 69.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5426张（+3288.5% vs前日OI），连续性待观察（方向未知）
12-24 207.5C — Vol 10,332 | 最新价 $2.71 | OI 384→5772 (ΔOI +5388张) | ΔOI/Volume 52.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5388张（+1403.1% vs前日OI），连续性待观察（方向未知）
12-24 200.0C — Vol 10,792 | 最新价 $6.75 | OI 15394→20173 (ΔOI +4779张) | ΔOI/Volume 44.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4779张（+31.0% vs前日OI），连续性待观察（方向未知）
01-08 120.0P — Vol 4,278 | 最新价 $0.07 | OI 172→4380 (ΔOI +4208张) | ΔOI/Volume 98.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4208张（+2446.5% vs前日OI），连续性待观察（方向未知）
12-31 135.0P — Vol 5,421 | 最新价 $0.05 | OI 1309→4668 (ΔOI +3359张) | ΔOI/Volume 62.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3359张（+256.6% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 23,160 张（Put 7,567 / Call 15,593），跨 3 个期限｜远端彩票/名义（2 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +29.5k / P +9.1k ｜ Activity HIGH ｜ 3D
12-31  C +3.1k / P +6.2k ｜ Activity HIGH ｜ 10D
01-08  C +2.2k / P +5.6k ｜ Activity HIGH ｜ 18D
01-15  C +2.9k / P +2.4k ｜ Activity HIGH ｜ 25D

📆 12-24 Forward Structure
存量OI: C 92.0k / P 36.7k，今日变化ΔOI: C +29.5k / P +9.1k，平值价格ATM: C $3.61 / P $3.80 ｜ ATM IV 47.3%，净 delta 敞口 998k shares
Top ΔOI: C 212 +5,426 ｜ C 207 +5,388 ｜ C 200 +4,779
仓位参考: Max Pain 185 ｜ Call Wall 200（-3.3%）（OI 20.2k） ｜ Put Wall 190（-8.2%，弱）（OI 1.5k）
量化解读： 存量 Call 重｜ATM IV 47.3%｜历史 Rank 17%（近端代理）｜IV/RV 0.90×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 998,228 股

📆 12-31 Forward Structure
存量OI: C 25.3k / P 20.0k，今日变化ΔOI: C +3.1k / P +6.2k，平值价格ATM: C $5.79 / P $6.00 ｜ ATM IV 41.5%，净 delta 敞口 82k shares
Top ΔOI: C 220 +553 ｜ P 200 +452
仓位参考: Max Pain 182 ｜ Call Wall 200（-3.3%，弱）（OI 3.6k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 41.5%｜历史 Rank 17%（近端代理）｜IV/RV 0.79×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 81,640 股

📆 01-08 Forward Structure
存量OI: C 15.8k / P 10.2k，今日变化ΔOI: C +2.2k / P +5.6k，平值价格ATM: C $8.67 / P $8.20 ｜ ATM IV 42.5%，净 delta 敞口 48k shares
Top ΔOI: C 215 +420 ｜ P 200 +409
仓位参考: Max Pain 180 ｜ Call Wall 215（+3.9%，弱）（OI 1.7k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 42.5%｜历史 Rank 17%（近端代理）｜IV/RV 0.81×（近似）｜净 delta 敞口 正 47,719 股

📆 01-15 Forward Structure
存量OI: C 351.0k / P 417.8k，今日变化ΔOI: C +2.9k / P +2.4k，平值价格ATM: C $9.59 / P $9.51 ｜ ATM IV 43.9%，净 delta 敞口 -169k shares
Top ΔOI: C 220 +1,547 ｜ P 200 +1,183 ｜ C 210 +1,135
仓位参考: Max Pain 140 ｜ Call Wall 200（-3.3%，弱）（OI 26.4k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 43.9%｜历史 Rank 17%（近端代理）｜IV/RV 0.83×（近似）｜净 delta 敞口 负 169,193 股

📅 事件差分（观察，非因果）: 12-24（3D）ATM IV 47.3% vs 12-31 41.5%（差 +5.8pp）——覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-21/PLTR_morning.json