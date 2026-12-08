# 期权晚报 2026-12-08（快照 16:40 ET）

📊 市场环境

SPY $724.36 ｜ QQQ $649.73
VIX 21.83 ↓6.2%（5D +13.3%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 30.7（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-12-04 01:05） —— 已自动降级 ｜ ΔOI 口径：跨源衔接（LOW，仅作参考，不进 Activity）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-09 10:00　【高】成屋销售　预测 3.65 ｜ 实际 待公布 ｜ 前值 3.75
- 周三 12-09 14:00　【高】美联储利率决议　预测 4.25 ｜ 实际 待公布
- 周四 12-10 08:30　【高】Core Inflation Rate MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周四 12-10 08:30　【高】Core Inflation Rate YoY　预测 2.9 ｜ 实际 待公布 ｜ 前值 2.6
- 周四 12-10 08:30　【高】Inflation Rate MoM　预测 -0.1 ｜ 实际 待公布 ｜ 前值 0.4
- 周四 12-10 08:30　【高】Inflation Rate YoY　预测 3.7 ｜ 实际 待公布 ｜ 前值 3.7

🔍 重点速览: 今日无重点项（机械检查 highlight_v1）


## USAR

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
USAR: 今开 6.70 → 收盘 6.38（-4.9%） ｜ 今日高 6.72 ｜ 低 6.20 ｜ 昨收 6.70 → 收盘 6.38（-4.9%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.30 | OI比 0.21 | ATM IV 64.8% | Skew 101.6pp | Term 2.01 | ExpMove ±5.5%（近端） | Rank 3%
量化视角： IV 历史低位（Rank 3%，期权偏便宜）｜期限结构正常偏陡（Term 2.01）｜保护溢价显著（Skew 101.6pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.21）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.30×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.21×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-11（3D）±5.5% ｜ 12-18（10D）±9.6% ｜ 12-24（16D）±12.4% ｜ 12-31（23D）±14.9%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 5,297,572 | GEX Change vs 上次快照 4,771,040 | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 216 / LOW 105 / INVALID 45
结构观察区: NO_CROSS
量化视角： 正 Gamma（530万，无历史分位）｜正 Gamma 增强（+477万）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 7（MaxPain，仅结算参考）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-11  C +3.6k / P +1.3k ｜ Activity HIGH ｜ 3D
12-18  C +1.6k / P -0.5k ｜ Activity MEDIUM △ ｜ 10D
12-24  C +0.3k / P +27 ｜ Activity HIGH ｜ 16D
12-31  C +0.6k / P +74 ｜ Activity HIGH ｜ 23D
※ ΔOI 口径：跨源衔接（LOW，仅作参考，不进 Activity） —— 跨源衔接（CBOE → YFINANCE，隔 1 个交易日）：口径同源但含少量合约噪声，仅作参考

📆 12-11 Forward Structure
存量OI: C 17.6k / P 3.7k，今日变化ΔOI: C +3.6k / P +1.3k，平值价格ATM: C $0.25 / P $0.10 ｜ ATM IV 64.8%，净 delta 敞口 -107k shares
Top ΔOI: P 7 +654
仓位参考: Max Pain 7 ｜ Call Wall 7（+9.8%，弱）（OI 1.6k） ｜ Put Wall 7（+9.8%，弱）（OI 0.9k）
量化解读： 存量 Call 重｜ATM IV 64.8%｜历史 Rank 3%（近端代理）｜IV/RV 0.62×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 107,408 股

12-18（MEDIUM △）仓位参考: Max Pain 10 ｜ Put Wall 7（+9.8%，弱）（OI 4.3k）

📆 12-24 Forward Structure
存量OI: C 4.5k / P 1.0k，今日变化ΔOI: C +0.3k / P +27，平值价格ATM: C $0.52 / P $0.27 ｜ ATM IV 89.1%，净 delta 敞口 2k shares
仓位参考: Max Pain 8 ｜ Put Wall 7（+9.8%）（OI 0.2k）
量化解读： 存量 Call 重｜ATM IV 89.1%｜历史 Rank 3%（近端代理）｜IV/RV 0.85×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 1,839 股

📆 12-31 Forward Structure
存量OI: C 5.6k / P 1.1k，今日变化ΔOI: C +0.6k / P +74，平值价格ATM: C $0.60 / P $0.35 ｜ ATM IV 71.1%，净 delta 敞口 11k shares
仓位参考: Max Pain 8 ｜ Put Wall 6（-5.9%，弱）（OI 0.1k）
量化解读： 存量 Call 重｜ATM IV 71.1%｜历史 Rank 3%（近端代理）｜IV/RV 0.68×（近似）｜净 delta 敞口 正 10,545 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-08/USAR_evening.json