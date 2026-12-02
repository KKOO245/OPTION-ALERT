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
🟡 **事件差分**: 12-04 ATM IV 84.2% vs 12-11 74.1%（差 +10.1pp）
   ⇒ 覆盖事件的期限隐含波动相对相邻期限偏高（观察，非因果）
🟡 **近现价集中开仓**: 12-04 107P ΔOI +1,948（距现价 -1.0%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-24 55P ΔOI +1,077 占该期限总 OI 10.3%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## COIN

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
COIN: 今开 107.34 → 收盘 108.10（+0.7%） ｜ 今日高 110.99 ｜ 低 106.82 ｜ 昨收 109.59 → 收盘 108.10（-1.4%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.70 | OI比 0.76 | ATM IV 84.2% | Skew 1.8pp | Term 0.83 | ExpMove ±5.0%（近端） | Rank 70%
量化视角： IV 中性（Rank 70%）｜期限结构倒挂（Term 0.83，近月 IV 高于远月）｜保护溢价薄（Skew 1.8pp）｜存量 Call 偏重（OI比 0.76）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.70×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.76×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-04（2D）±5.0% ｜ 12-11（9D）±9.8% ｜ 12-18（16D）±12.3% ｜ 12-24（22D）±14.1%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 15,531,627 | GEX Change vs 上次快照 -275,975 | Flip: Primary Flip: 100.15（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 403 / LOW 222 / INVALID 301
结构观察区: Primary Flip 100.15（全链重定价，覆盖 100%）
Put Wall 110（弱结构｜现价低于该位 1.7%）
最近结构参考: Put Wall 110（现价低于该位 1.7%）
量化视角： 正 Gamma（1553万，无历史分位）｜正 Gamma 减弱（28万）｜现价位于 Flip 上方 7.93%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 105（MaxPain，仅结算参考）；上方 110（Put Wall，弱结构）。
• Gamma 区域：切换参考 100（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-04  C +1.4k / P +6.2k ｜ Activity HIGH ｜ 2D
12-11  C +5.4k / P +1.4k ｜ Activity HIGH ｜ 9D
12-18  C +2.7k / P +2.7k ｜ Activity HIGH ｜ 16D
12-24  C +0.3k / P +2.1k ｜ Activity HIGH ｜ 22D

📆 12-04 Forward Structure
存量OI: C 67.0k / P 50.6k，今日变化ΔOI: C +1.4k / P +6.2k，平值价格ATM: C $2.78 / P $2.63 ｜ ATM IV 84.2%，净 delta 敞口 -407k shares
Top ΔOI: P 116 +2,787 ｜ P 107 +1,948 ｜ P 105 +735
仓位参考: Max Pain 105 ｜ Call Wall 105（-2.9%，弱）（OI 7.4k） ｜ Put Wall 107（-1.0%，弱）（OI 5.3k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 84.2%｜历史 Rank 70%（近端代理）｜IV/RV 1.42×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 406,734 股

📆 12-11 Forward Structure
存量OI: C 13.3k / P 10.4k，今日变化ΔOI: C +5.4k / P +1.4k，平值价格ATM: C $5.34 / P $5.29 ｜ ATM IV 74.1%，净 delta 敞口 58k shares
Top ΔOI: C 120 +2,216 ｜ C 130 +1,768
仓位参考: Max Pain 110
量化解读： 存量 Call 重｜ATM IV 74.1%｜历史 Rank 70%（近端代理）｜IV/RV 1.25×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 58,292 股

📆 12-18 Forward Structure
存量OI: C 152.0k / P 65.0k，今日变化ΔOI: C +2.7k / P +2.7k，平值价格ATM: C $6.82 / P $6.45 ｜ ATM IV 72.1%，净 delta 敞口 2k shares
Top ΔOI: P 90 +622
仓位参考: Max Pain 130 ｜ Put Wall 110（+1.8%）（OI 8.1k）
量化解读： 存量 Call 重｜ATM IV 72.1%｜历史 Rank 70%（近端代理）｜IV/RV 1.22×（近似）｜净 delta 敞口 正 2,135 股

📆 12-24 Forward Structure
存量OI: C 5.6k / P 4.8k，今日变化ΔOI: C +0.3k / P +2.1k，平值价格ATM: C $6.90 / P $8.36 ｜ ATM IV 73.8%，净 delta 敞口 5k shares
仓位参考: Max Pain 105 ｜ Call Wall 110（+1.8%，弱）（OI 0.6k） ｜ Put Wall 105（-2.9%，弱）（OI 0.6k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 73.8%｜历史 Rank 70%（近端代理）｜IV/RV 1.25×（近似）｜净 delta 敞口 正 5,361 股

📅 事件差分（观察，非因果）: 12-04（2D）ATM IV 84.2% vs 12-11 74.1%（差 +10.1pp）——覆盖 ISM 非制造业 PMI、Non Farm Payrolls、失业率、密歇根消费者信心 Consumer Sentiment Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-02/COIN_evening.json