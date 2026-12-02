# 期权晚报 2026-12-02（快照 16:40 ET）

📊 市场环境

SPY $738.86 ｜ QQQ $666.26
VIX 18.38 ↓4.6%（5D -35.0%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 32.4（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据来源：全部更新自 2026-12-02

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周四 12-03 10:00　【高】ISM 非制造业 PMI　预测 54.5 ｜ 实际 待公布 ｜ 前值 54.5
- 周五 12-04 08:30　【高】Non Farm Payrolls　预测 90 ｜ 实际 待公布 ｜ 前值 165
- 周五 12-04 08:30　【高】失业率　预测 4.1 ｜ 实际 待公布 ｜ 前值 4.1
- 周五 12-04 10:00　【高】密歇根消费者信心 Consumer Sentiment Prel　预测 53 ｜ 实际 待公布 ｜ 前值 51

🔍 重点速览
🔴 **Gamma Regime 切换**: POSITIVE → NEGATIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）
🟡 **近现价集中开仓**: 12-03 661P ΔOI +4,450（距现价 -0.8%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-08 595P ΔOI +7,630 占该期限总 OI 15.4%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## QQQ

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
QQQ: 今开 665.44 → 收盘 666.26（+0.1%） ｜ 今日高 669.61 ｜ 低 662.01 ｜ 昨收 670.01 → 收盘 666.26（-0.6%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.88 | OI比 1.77 | ATM IV 19.9% | Skew -0.9pp | Term 1.14 | ExpMove ±1.1%（近端） | Rank 56%
量化视角： IV 中性（Rank 56%）｜期限结构正常（Term 1.14）｜Put 保护异常便宜（Skew -0.9pp，Put IV < Call IV）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.88×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 1.77×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Put-dominant
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 56% ｜ P/C OI(近端) 61%
量化视角的组合解读： Gamma 处于历史中位（GEX 分位 56%）｜近端持仓结构中性（P/C OI 分位 61%）——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-03（1D）±1.1% ｜ 12-04（2D）±1.6% ｜ 12-07（5D）±1.9% ｜ 12-08（6D）±2.2%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) 45,658,284 | GEX Change vs 上次快照 -27,947,864 | Flip: Primary Flip: 664.99（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 97%（带内） ｜ IV 有效性: VALID 3030 / LOW 519 / INVALID 1637
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 664.99（全链重定价，覆盖 97%）
最近结构参考: Flip 665（现价高于该位 0.2%）
量化视角： 正 Gamma（4566万，历史分位 56%，中性区）｜正 Gamma 减弱（2795万）｜现价位于 Flip 上方 0.19%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 663（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 665（全链重定价，覆盖 97%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-03  C +15.0k / P +29.4k ｜ Activity HIGH ｜ 1D
12-04  C +19.8k / P +54.5k ｜ Activity HIGH ｜ 2D
12-07  C +3.4k / P +14.8k ｜ Activity HIGH ｜ 5D
12-08  C +5.0k / P +18.0k ｜ Activity HIGH ｜ 6D

📆 12-03 Forward Structure
存量OI: C 50.7k / P 150.6k，今日变化ΔOI: C +15.0k / P +29.4k，平值价格ATM: C $3.33 / P $3.79 ｜ ATM IV 25.4%，净 delta 敞口 -380k shares
Top ΔOI: P 661 +4,450 ｜ P 648 -3,769
仓位参考: Max Pain 661 ｜ Call Wall 665（-0.2%，弱）（OI 4.4k） ｜ Put Wall 648（-2.7%，弱）（OI 5.3k）
量化解读： 存量 Put 重｜ATM IV 25.4%｜历史 Rank 56%（近端代理）｜IV/RV 0.65×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 379,928 股

📆 12-04 Forward Structure
存量OI: C 216.6k / P 475.6k，今日变化ΔOI: C +19.8k / P +54.5k，平值价格ATM: C $5.09 / P $5.30 ｜ ATM IV 26.3%，净 delta 敞口 -781k shares
Top ΔOI: P 650 +5,007 ｜ P 660 +4,426
仓位参考: Max Pain 655 ｜ Call Wall 670（+0.6%，弱）（OI 14.7k） ｜ Put Wall 650（-2.4%，弱）（OI 15.4k）
量化解读： 存量 Put 重｜ATM IV 26.3%｜历史 Rank 56%（近端代理）｜IV/RV 0.67×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 781,223 股

📆 12-07 Forward Structure
存量OI: C 27.1k / P 50.4k，今日变化ΔOI: C +3.4k / P +14.8k，平值价格ATM: C $6.21 / P $6.48 ｜ ATM IV 20.4%，净 delta 敞口 -140k shares
Top ΔOI: P 635 +2,042 ｜ P 640 +1,720
仓位参考: Max Pain 653 ｜ Call Wall 670（+0.6%，弱）（OI 1.6k） ｜ Put Wall 650（-2.4%，弱）（OI 2.1k）
量化解读： 存量 Put 重｜ATM IV 20.4%｜历史 Rank 56%（近端代理）｜IV/RV 0.52×（近似）｜净 delta 敞口 负 139,976 股

📆 12-08 Forward Structure
存量OI: C 14.9k / P 34.8k，今日变化ΔOI: C +5.0k / P +18.0k，平值价格ATM: C $7.23 / P $7.28 ｜ ATM IV 21.1%，净 delta 敞口 -82k shares
Top ΔOI: P 595 +7,630 ｜ P 664 +744
仓位参考: Max Pain 656 ｜ Call Wall 670（+0.6%，弱）（OI 1.1k）
量化解读： 存量 Put 重｜ATM IV 21.1%｜历史 Rank 56%（近端代理）｜IV/RV 0.54×（近似）｜净 delta 敞口 负 82,183 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-02/QQQ_evening.json