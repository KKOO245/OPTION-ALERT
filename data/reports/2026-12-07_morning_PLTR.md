# 期权晨报 2026-12-07（快照 10:20 ET）

📊 市场环境

SPY $723.28 ｜ QQQ $647.18
VIX 22.86 ↑5.5%（5D +4.1%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 33.3（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据来源：全部更新自 2026-12-07

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-09 10:00　【高】成屋销售　预测 3.65 ｜ 实际 待公布 ｜ 前值 3.75
- 周三 12-09 14:00　【高】美联储利率决议　预测 4.25 ｜ 实际 待公布
- 周四 12-10 08:30　【高】Core Inflation Rate MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周四 12-10 08:30　【高】Core Inflation Rate YoY　预测 2.9 ｜ 实际 待公布 ｜ 前值 2.6
- 周四 12-10 08:30　【高】Inflation Rate MoM　预测 -0.1 ｜ 实际 待公布 ｜ 前值 0.4
- 周四 12-10 08:30　【高】Inflation Rate YoY　预测 3.7 ｜ 实际 待公布 ｜ 前值 3.7

🔍 重点速览
🟡 **近现价集中开仓**: 12-11 185C ΔOI +5,801（距现价 +2.7%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## PLTR

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
PLTR  昨收 177.92 → 今开 176.24（-0.9%） | 较昨收变动（含盘初走势） ｜ 今日高 181.09 ｜ 低 174.36

Options: P/C成交量 0.39 | OI比 0.65 | ATM IV 67.7% | Skew 7.0pp | Term 0.77 | ExpMove ±5.8%（近端） | Rank 76%
量化视角： IV 历史高位（Rank 76%，期权偏贵）｜期限结构倒挂（Term 0.77，近月 IV 高于远月）｜保护溢价显著（Skew 7.0pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.65）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.39×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.65×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-11（4D）±5.8% ｜ 12-18（11D）±8.6% ｜ 12-24（17D）±10.3% ｜ 12-31（24D）±10.7%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 47,551,411 | GEX Change vs 上次快照 21,125,022 | Flip: Primary Flip: 164.42（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 370 / LOW 139 / INVALID 349
结构观察区: Primary Flip 164.42（全链重定价，覆盖 100%）
最近结构参考: Flip 164（现价高于该位 9.6%）
量化视角： 正 Gamma（4755万，无历史分位）｜正 Gamma 增强（+2113万）｜现价位于 Flip 上方 9.56%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 172（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 164（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 185.0C — Vol 12,174 | 最新价 $2.61 | OI 3927→9728 (ΔOI +5801张) | ΔOI/Volume 47.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5801张（+147.7% vs前日OI），连续性待观察（方向未知）
12-11 187.5C — Vol 10,022 | 最新价 $1.91 | OI 2944→8473 (ΔOI +5529张) | ΔOI/Volume 55.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5529张（+187.8% vs前日OI），连续性待观察（方向未知）
12-18 105.0P — Vol 6,143 | 最新价 $0.07 | OI 6976→11011 (ΔOI +4035张) | ΔOI/Volume 65.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4035张（+57.8% vs前日OI），连续性待观察（方向未知）
12-11 182.5C — Vol 3,804 | 最新价 $3.53 | OI 953→3587 (ΔOI +2634张) | ΔOI/Volume 69.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2634张（+276.4% vs前日OI），连续性待观察（方向未知）
01-08 180.0C — Vol 2,470 | 最新价 $10.45 | OI 254→2468 (ΔOI +2214张) | ΔOI/Volume 89.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2214张（+871.6% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 20,213 张（Put 4,035 / Call 16,178），跨 3 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-11  C +17.8k / P +5.9k ｜ Activity HIGH ｜ 4D
12-18  C +1.0k / P +8.1k ｜ Activity HIGH ｜ 11D
12-24  C +0.3k / P +0.2k ｜ Activity MEDIUM △ ｜ 17D
12-31  C +0.5k / P +0.8k ｜ Activity MEDIUM △ ｜ 24D

📆 12-11 Forward Structure
存量OI: C 66.1k / P 43.1k，今日变化ΔOI: C +17.8k / P +5.9k，平值价格ATM: C $5.65 / P $4.88 ｜ ATM IV 67.7%，净 delta 敞口 570k shares
Top ΔOI: C 185 +5,801 ｜ C 187 +5,529 ｜ C 182 +2,634
仓位参考: Max Pain 172 ｜ Call Wall 185（+2.7%，弱）（OI 9.7k） ｜ Put Wall 170（-5.6%，弱）（OI 4.5k）
量化解读： 存量 Call 重｜ATM IV 67.7%｜历史 Rank 76%（近端代理）｜IV/RV 1.10×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 569,505 股

📆 12-18 Forward Structure
存量OI: C 273.7k / P 277.1k，今日变化ΔOI: C +1.0k / P +8.1k，平值价格ATM: C $8.05 / P $7.42 ｜ ATM IV 59.9%，净 delta 敞口 -24k shares
Top ΔOI: P 160 +661
仓位参考: Max Pain 140 ｜ Call Wall 185（+2.7%，弱）（OI 16.7k） ｜ Put Wall 170（-5.6%，弱）（OI 6.3k）
量化解读： 存量两侧均衡｜ATM IV 59.9%｜历史 Rank 76%（近端代理）｜IV/RV 0.97×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 23,514 股

12-24（MEDIUM △）Top ΔOI: 180P +58
12-24（MEDIUM △）仓位参考: Max Pain 165 ｜ Call Wall 190（+5.5%，弱）（OI 1.4k） ｜ Put Wall 165（-8.4%，弱）（OI 0.4k）

12-31（MEDIUM △）Top ΔOI: 165P +284 ｜ 175C +158
12-31（MEDIUM △）仓位参考: Max Pain 170 ｜ Call Wall 180（-0.1%，弱）（OI 1.3k） ｜ Put Wall 170（-5.6%，弱）（OI 1.3k）

📅 事件差分（观察，非因果）: 12-11（4D）ATM IV 67.7% vs 12-18 59.9%（差 +7.7pp）——覆盖 成屋销售、美联储利率决议、Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-07/PLTR_morning.json