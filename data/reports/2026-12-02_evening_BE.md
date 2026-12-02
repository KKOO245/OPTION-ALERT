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
🔴 **事件差分**: 12-04（2D）ATM IV 112.8% vs 12-11 97.2%（差 +15.6pp），覆盖 ISM 非制造业 PMI、Non Farm Payrolls、失业率、密歇根消费者信心 Consumer Sentiment Prel
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-11 225P ΔOI +654（距现价 -0.3%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## BE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
BE: 今开 219.20 → 收盘 225.79（+3.0%） ｜ 今日高 229.70 ｜ 低 214.55 ｜ 昨收 227.22 → 收盘 225.79（-0.6%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.72 | OI比 0.96 | ATM IV 112.8% | Skew 2.2pp | Term 0.77 | ExpMove ±6.7%（近端） | Rank 70%
量化视角： IV 中性（Rank 70%）｜期限结构倒挂（Term 0.77，近月 IV 高于远月）｜保护溢价中性（Skew 2.2pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.72×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.96×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-04（2D）±6.7% ｜ 12-11（9D）±12.2% ｜ 12-18（16D）±16.1% ｜ 12-24（22D）±18.1%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 7,380,036 | GEX Change vs 上次快照 1,044,114 | Flip: Primary Flip: 196.53（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 567 / LOW 170 / INVALID 245
结构观察区: Primary Flip 196.53（全链重定价，覆盖 100%）
最近结构参考: Flip 197（现价高于该位 14.9%）
量化视角： 正 Gamma（738万，无历史分位）｜正 Gamma 增强（+104万）｜现价位于 Flip 上方 14.89%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 195（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 197（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-04  C +10.8k / P +16.3k ｜ Activity HIGH ｜ 2D
12-11  C +3.7k / P +4.5k ｜ Activity HIGH ｜ 9D
12-18  C +3.8k / P +2.1k ｜ Activity HIGH ｜ 16D
12-24  C +0.9k / P +2.1k ｜ Activity HIGH ｜ 22D

📆 12-04 Forward Structure
存量OI: C 49.9k / P 48.1k，今日变化ΔOI: C +10.8k / P +16.3k，平值价格ATM: C $8.02 / P $7.15 ｜ ATM IV 112.8%，净 delta 敞口 -485k shares
Top ΔOI: C 250 +1,780 ｜ C 240 +1,699 ｜ C 260 +1,578
仓位参考: Max Pain 195 ｜ Call Wall 230（+1.9%，弱）（OI 2.5k） ｜ Put Wall 225（-0.3%，弱）（OI 1.3k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 112.8%｜历史 Rank 70%（近端代理）｜IV/RV 0.81×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 485,166 股

📆 12-11 Forward Structure
存量OI: C 15.1k / P 12.7k，今日变化ΔOI: C +3.7k / P +4.5k，平值价格ATM: C $14.20 / P $13.40 ｜ ATM IV 97.2%，净 delta 敞口 -95k shares
Top ΔOI: P 225 +654 ｜ P 215 +555
仓位参考: Max Pain 190 ｜ Call Wall 230（+1.9%，弱）（OI 0.9k） ｜ Put Wall 225（-0.3%，弱）（OI 0.7k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 97.2%｜历史 Rank 70%（近端代理）｜IV/RV 0.70×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 94,668 股

📆 12-18 Forward Structure
存量OI: C 73.8k / P 84.6k，今日变化ΔOI: C +3.8k / P +2.1k，平值价格ATM: C $16.15 / P $20.08 ｜ ATM IV 94.8%，净 delta 敞口 -64k shares
Top ΔOI: C 230 +1,763 ｜ C 290 +1,411 ｜ C 270 +1,073
仓位参考: Max Pain 200 ｜ Call Wall 230（+1.9%，弱）（OI 4.7k） ｜ Put Wall 210（-7.0%，弱）（OI 4.3k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 94.8%｜历史 Rank 70%（近端代理）｜IV/RV 0.68×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 63,758 股

📆 12-24 Forward Structure
存量OI: C 6.6k / P 7.4k，今日变化ΔOI: C +0.9k / P +2.1k，平值价格ATM: C $21.96 / P $19.00 ｜ ATM IV 93.0%，净 delta 敞口 -2k shares
Top ΔOI: P 160 +990 ｜ P 170 +434
仓位参考: Max Pain 175 ｜ Call Wall 220（-2.6%，弱）（OI 0.4k）
量化解读： 存量两侧均衡｜ATM IV 93.0%｜历史 Rank 70%（近端代理）｜IV/RV 0.67×（近似）｜净 delta 敞口 负 1,813 股

📅 事件差分（观察，非因果）: 12-04（2D）ATM IV 112.8% vs 12-11 97.2%（差 +15.6pp）——覆盖 ISM 非制造业 PMI、Non Farm Payrolls、失业率、密歇根消费者信心 Consumer Sentiment Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-02/BE_evening.json