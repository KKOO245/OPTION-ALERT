# 期权晚报 2026-12-08（快照 16:40 ET）

📊 市场环境

SPY $724.36 ｜ QQQ $649.73
VIX 21.83 ↓6.2%（5D +13.3%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 30.7（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-11-23 15:59） —— 已自动降级 ｜ ΔOI 口径：跨源衔接（LOW，仅作参考，不进 Activity）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-09 10:00　【高】成屋销售　预测 3.65 ｜ 实际 待公布 ｜ 前值 3.75
- 周三 12-09 14:00　【高】美联储利率决议　预测 4.25 ｜ 实际 待公布
- 周四 12-10 08:30　【高】Core Inflation Rate MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周四 12-10 08:30　【高】Core Inflation Rate YoY　预测 2.9 ｜ 实际 待公布 ｜ 前值 2.6
- 周四 12-10 08:30　【高】Inflation Rate MoM　预测 -0.1 ｜ 实际 待公布 ｜ 前值 0.4
- 周四 12-10 08:30　【高】Inflation Rate YoY　预测 3.7 ｜ 实际 待公布 ｜ 前值 3.7

🔍 重点速览
🔴 **Gamma Regime 切换**: NEGATIVE → POSITIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）
🔵 **期限 OI 集中**: 12-11 12C ΔOI +285 占该期限总 OI 11.4%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## NNE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
NNE: 今开 7.78 → 收盘 7.67（-1.4%） ｜ 今日高 7.80 ｜ 低 7.17 ｜ 昨收 7.82 → 收盘 7.67（-2.0%）
Target 等待验证: 3D_mdd >= 0.03（3D） — PENDING（评估日 ≈ 2026-12-11，窗口结束前不做对错判定）

Options: P/C成交量 0.24 | OI比 0.31 | ATM IV 116.6% | Skew 10.6pp | Term 0.79 | ExpMove ±9.1%（近端） | Rank 67%
量化视角： IV 中性（Rank 67%）｜期限结构倒挂（Term 0.79，近月 IV 高于远月）｜保护溢价显著（Skew 10.6pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.31）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.24×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.31×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-11（3D）±9.1% ｜ 12-31（23D）±17.2%
   ⇒ IV–VIX Spread: +94.8pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 161,430 | GEX Change vs 上次快照 359,153 | Flip: Primary Flip: 6.92（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 95%（带内） ｜ IV 有效性: VALID 146 / LOW 111 / INVALID 35
结构观察区: Primary Flip 6.92（全链重定价，覆盖 95%）
最近结构参考: Flip 7（现价高于该位 10.8%）
量化视角： 正 Gamma（16万，无历史分位）｜由负转正（+36万）｜现价位于 Flip 上方 10.83%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 9（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 7（全链重定价，覆盖 95%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-11  C +1.5k / P +0.5k ｜ Activity HIGH ｜ 3D（新行权价 C 2）
12-18  C +0.9k / P +0.4k ｜ Activity HIGH ｜ 10D
12-24  C +0.2k / P +67 ｜ Activity MEDIUM △ ｜ 16D
12-31  C +0.7k / P +0.2k ｜ Activity HIGH ｜ 23D
※ ΔOI 口径：跨源衔接（LOW，仅作参考，不进 Activity） —— 跨源衔接（CBOE → YFINANCE，隔 1 个交易日）：口径同源但含少量合约噪声，仅作参考

📆 12-11 Forward Structure
存量OI: C 1.9k / P 0.6k，今日变化ΔOI: C +1.5k / P +0.5k（新行权价 C 2），平值价格ATM: C $0.45 / P $0.25 ｜ ATM IV 116.6%，净 delta 敞口 -31k shares
仓位参考: Max Pain 9 ｜ Call Wall 8（+4.3%，弱）（OI 69） ｜ Put Wall 8（+4.3%，弱）（OI 42）
量化解读： 存量 Call 重｜ATM IV 116.6%｜历史 Rank 67%（近端代理）｜IV/RV 1.34×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 30,684 股

📆 12-18 Forward Structure
存量OI: C 2.0k / P 1.1k，今日变化ΔOI: C +0.9k / P +0.4k，ATM IV 110.9%，净 delta 敞口 -21k shares
仓位参考: Max Pain 10 ｜ Put Wall 8（+4.3%，弱）（OI 0.1k）
量化解读： 存量 Call 重｜ATM IV 110.9%｜历史 Rank 67%（近端代理）｜IV/RV 1.28×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 20,719 股

12-24（MEDIUM △）仓位参考: Max Pain 11

📆 12-31 Forward Structure
存量OI: C 0.8k / P 0.2k，今日变化ΔOI: C +0.7k / P +0.2k，平值价格ATM: C $0.45 / P $0.87 ｜ ATM IV 97.2%，净 delta 敞口 -2k shares
仓位参考: Max Pain 10 ｜ Put Wall 8（+4.3%，弱）（OI 19）
量化解读： 存量 Call 重｜ATM IV 97.2%｜历史 Rank 67%（近端代理）｜IV/RV 1.12×（近似）｜净 delta 敞口 负 2,111 股

📅 事件差分（观察，非因果）: 12-11（3D）ATM IV 116.6% vs 12-18 110.9%（差 +5.7pp）——覆盖 成屋销售、美联储利率决议、Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup C v1 — Core Conditions
Price Regime DOWN | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 1 ｜ ? 1（? put_buy_confirmation）
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_mdd >= 0.03 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-08/NNE_evening.json