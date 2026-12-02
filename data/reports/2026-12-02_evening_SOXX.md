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
🟡 **事件差分**: 12-04 ATM IV 68.8% vs 12-11 54.5%（差 +14.3pp）
   ⇒ 覆盖事件的期限隐含波动相对相邻期限偏高（观察，非因果）
🔵 **期限 OI 集中**: 12-11 134P ΔOI +5,002 占该期限总 OI 11.4%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## SOXX

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SOXX: 今开 141.55 → 收盘 141.16（-0.3%） ｜ 今日高 143.68 ｜ 低 139.15 ｜ 昨收 144.86 → 收盘 141.16（-2.6%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-09，窗口结束前不做对错判定）

Options: P/C成交量 1.87 | OI比 2.06 | ATM IV 68.8% | Skew -8.0pp | Term 0.74 | ExpMove ±4.3%（近端） | Rank 93%
量化视角： IV 历史高位（Rank 93%，期权偏贵）｜期限结构倒挂（Term 0.74，近月 IV 高于远月）｜Put 保护异常便宜（Skew -8.0pp，Put IV < Call IV）｜当日成交偏 Put（P/C量 1.87）——观察点，非方向信号
   ⇒ Put/Call Volume: 1.87×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 2.06×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 12-04（2D）±4.3% ｜ 12-11（9D）±7.1% ｜ 12-18（16D）±9.3% ｜ 12-24（22D）±9.8%
   ⇒ IV–VIX Spread: +50.4pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 12,033,681 | GEX Change vs 上次快照 -1,866,051 | Flip: Primary Flip: 138.27（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 97%（带内） ｜ IV 有效性: VALID 555 / LOW 302 / INVALID 567
结构观察区: Primary Flip 138.27（全链重定价，覆盖 97%）
Call Wall 145（弱结构｜现价低于该位 2.6%）
最近结构参考: Flip 138（现价高于该位 2.1%）
量化视角： 正 Gamma（1203万，无历史分位）｜正 Gamma 减弱（187万）｜现价位于 Flip 上方 2.09%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 140（MaxPain，仅结算参考）；上方 145（Call Wall，弱结构）。
• Gamma 区域：切换参考 138（全链重定价，覆盖 97%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-04  C +1.7k / P -1.2k ｜ Activity HIGH ｜ 2D
12-11  C +2.5k / P +6.1k ｜ Activity HIGH ｜ 9D
12-18  C +6.0k / P -3.1k ｜ Activity HIGH ｜ 16D
12-24  C +0.3k / P -5.2k ｜ Activity HIGH ｜ 22D

📆 12-04 Forward Structure
存量OI: C 27.2k / P 55.9k，今日变化ΔOI: C +1.7k / P -1.2k，平值价格ATM: C $3.50 / P $2.56 ｜ ATM IV 68.8%，净 delta 敞口 3k shares
Top ΔOI: P 130 -1,573
仓位参考: Max Pain 140 ｜ Call Wall 140（-0.8%，弱）（OI 2.5k） ｜ Put Wall 140（-0.8%，弱）（OI 4.4k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 68.8%｜历史 Rank 93%（近端代理）｜IV/RV 0.84×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 2,629 股

📆 12-11 Forward Structure
存量OI: C 13.6k / P 30.1k，今日变化ΔOI: C +2.5k / P +6.1k，平值价格ATM: C $5.70 / P $4.29 ｜ ATM IV 54.5%，净 delta 敞口 -160k shares
Top ΔOI: P 134 +5,002 ｜ C 155 +989
仓位参考: Max Pain 135 ｜ Call Wall 135（-4.4%）（OI 2.7k） ｜ Put Wall 134（-5.1%）（OI 10.1k）
量化解读： 存量 Put 重｜ATM IV 54.5%｜历史 Rank 93%（近端代理）｜IV/RV 0.67×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 159,956 股

📆 12-18 Forward Structure
存量OI: C 312.0k / P 212.0k，今日变化ΔOI: C +6.0k / P -3.1k，平值价格ATM: C $7.40 / P $5.80 ｜ ATM IV 55.7%，净 delta 敞口 89k shares
Top ΔOI: C 155 +5,424 ｜ P 105 -1,936 ｜ P 125 -1,528
仓位参考: Max Pain 145 ｜ Call Wall 145（+2.7%，弱）（OI 59.6k） ｜ Put Wall 150（+6.3%，弱）（OI 13.5k）
量化解读： 存量 Call 重｜ATM IV 55.7%｜历史 Rank 93%（近端代理）｜IV/RV 0.68×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 88,783 股

📆 12-24 Forward Structure
存量OI: C 16.5k / P 14.0k，今日变化ΔOI: C +0.3k / P -5.2k，平值价格ATM: C $7.10 / P $6.79 ｜ ATM IV 52.7%，净 delta 敞口 10k shares
Top ΔOI: P 100 -5,324
仓位参考: Max Pain 131
量化解读： 存量 Call 重｜ATM IV 52.7%｜历史 Rank 93%（近端代理）｜IV/RV 0.64×（近似）｜净 delta 敞口 正 10,251 股

📅 事件差分（观察，非因果）: 12-04（2D）ATM IV 68.8% vs 12-11 54.5%（差 +14.3pp）——覆盖 ISM 非制造业 PMI、Non Farm Payrolls、失业率、密歇根消费者信心 Consumer Sentiment Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime RANGE | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 3 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-02/SOXX_evening.json