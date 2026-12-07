# 期权晚报 2026-12-07（快照 16:40 ET）

📊 市场环境

SPY $721.14 ｜ QQQ $644.16
VIX 23.26 ↑7.3%（5D +5.9%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 32.0（fear）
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
🔴 **事件差分**: 12-09（2D）ATM IV 61.4% vs 12-11 0.0%（差 +61.4pp），覆盖 成屋销售、美联储利率决议
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-09 40P ΔOI +1,530（距现价 -2.2%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SLV

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SLV: 今开 40.67 → 收盘 40.89（+0.5%） ｜ 今日高 41.12 ｜ 低 40.28 ｜ 昨收 41.72 → 收盘 40.89（-2.0%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.32 | OI比 0.51 | ATM IV 38.8% | Skew 49.9pp | Term 1.27 | ExpMove ±3.6%（近端） | Rank 60%
量化视角： IV 中性（Rank 60%）｜期限结构正常偏陡（Term 1.27）｜保护溢价显著（Skew 49.9pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.51）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.32×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.51×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-09（2D）±3.6% ｜ 12-11（4D）±0.0% ｜ 12-14（7D）±6.2% ｜ 12-16（9D）±7.4%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 54,917,732 | GEX Change vs 上次快照 -3,784,994 | Flip: Primary Flip: 38.34（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 98%（带内） ｜ IV 有效性: VALID 992 / LOW 247 / INVALID 771
结构观察区: Primary Flip 38.34（全链重定价，覆盖 98%）
最近结构参考: Flip 38（现价高于该位 6.7%）
量化视角： 正 Gamma（5492万，无历史分位）｜正 Gamma 减弱（378万）｜现价位于 Flip 上方 6.65%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 39（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 38（全链重定价，覆盖 98%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 22.0P — Vol 3,100（Yahoo补） | 最新价 $0.01 | OI 43→3104 (ΔOI +3061张) | ΔOI/Volume 98.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3061张（+7118.6% vs前日OI），连续性待观察（方向未知）
12-18 45.0C — Vol 2,374 | 最新价 $0.38 | OI 19602→22162 (ΔOI +2560张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增2560张（+13.1% vs前日OI），值得跟踪（方向未知）
12-11 45.0C — Vol 2,176 | 最新价 $0.12 | OI 4848→7055 (ΔOI +2207张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2207张（+45.5% vs前日OI），连续性待观察（方向未知）
量化视角： 3 个事件合计 ΔOI ≈ 7,828 张（Put 3,061 / Call 4,767），跨 2 个期限｜远端彩票/名义（1 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-09  C +8.7k / P +3.0k ｜ Activity HIGH ｜ 2D
12-11  C +10.7k / P +4.7k ｜ Activity HIGH ｜ 4D
12-14  C +1.9k / P +0.6k ｜ Activity HIGH ｜ 7D
12-16  C +0.7k / P +0.2k ｜ Activity HIGH ｜ 9D

📆 12-09 Forward Structure
存量OI: C 17.1k / P 9.0k，今日变化ΔOI: C +8.7k / P +3.0k，平值价格ATM: C $0.68 / P $0.80 ｜ ATM IV 61.4%，净 delta 敞口 4k shares
Top ΔOI: P 40 +1,530 ｜ C 43 +1,369
仓位参考: Max Pain 40 ｜ Call Wall 43（+5.2%，弱）（OI 2.1k） ｜ Put Wall 40（-2.2%，弱）（OI 1.7k）
量化解读： 存量 Call 重｜ATM IV 61.4%｜历史 Rank 60%（近端代理）｜IV/RV 1.15×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 4,105 股

📆 12-11 Forward Structure
存量OI: C 95.4k / P 46.4k，今日变化ΔOI: C +10.7k / P +4.7k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 0.0%，净 delta 敞口 56k shares
Top ΔOI: C 43 +1,451
仓位参考: Max Pain 40 ｜ Call Wall 42（+2.7%，弱）（OI 6.3k） ｜ Put Wall 40（-2.2%）（OI 10.9k）
量化解读： 存量 Call 重｜净 delta 敞口 正 55,573 股

📆 12-14 Forward Structure
存量OI: C 5.2k / P 4.4k，今日变化ΔOI: C +1.9k / P +0.6k，平值价格ATM: C $1.14 / P $1.39 ｜ ATM IV 54.8%，净 delta 敞口 28k shares
Top ΔOI: C 42 +455 ｜ C 44 +446 ｜ C 42 +338
仓位参考: Max Pain 40 ｜ Call Wall 42（+2.7%，弱）（OI 0.8k）
量化解读： 存量 Call 重｜ATM IV 54.8%｜历史 Rank 60%（近端代理）｜IV/RV 1.03×（近似）｜净 delta 敞口 正 27,630 股

📆 12-16 Forward Structure
存量OI: C 2.5k / P 0.9k，今日变化ΔOI: C +0.7k / P +0.2k，平值价格ATM: C $1.38 / P $1.63 ｜ ATM IV 55.8%，净 delta 敞口 14k shares
Top ΔOI: C 44 +163 ｜ C 43 +81
仓位参考: Max Pain 39 ｜ Call Wall 40（-2.2%）（OI 0.7k） ｜ Put Wall 40（-2.2%，弱）（OI 79）
量化解读： 存量 Call 重｜ATM IV 55.8%｜历史 Rank 60%（近端代理）｜IV/RV 1.05×（近似）｜净 delta 敞口 正 13,505 股

📅 事件差分（观察，非因果）: 12-09（2D）ATM IV 61.4% vs 12-11 0.0%（差 +61.4pp）——覆盖 成屋销售、美联储利率决议
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-07/SLV_evening.json