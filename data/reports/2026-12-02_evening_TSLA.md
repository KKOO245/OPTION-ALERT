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
🟡 **近现价集中开仓**: 12-04 440C ΔOI +2,481（距现价 +3.6%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## TSLA

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
TSLA: 今开 419.89 → 收盘 424.59（+1.1%） ｜ 今日高 427.86 ｜ 低 415.48 ｜ 昨收 424.46 → 收盘 424.59（+0.0%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.76 | OI比 0.89 | ATM IV 27.2% | Skew 2.1pp | Term 1.70 | ExpMove ±0.0%（近端） | Rank 2%
量化视角： IV 历史低位（Rank 2%，期权偏便宜）｜期限结构正常偏陡（Term 1.70）｜保护溢价中性（Skew 2.1pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.76×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.89×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-04（2D）±0.0% ｜ 12-07（5D）±3.9% ｜ 12-09（7D）±4.9% ｜ 12-11（9D）±0.0%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 121,268,630 | GEX Change vs 上次快照 51,752 | Flip: Primary Flip: 384.50（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 90%（带内） ｜ IV 有效性: VALID 1235 / LOW 292 / INVALID 851
结构观察区: Primary Flip 384.50（全链重定价，覆盖 90%）
Call Wall 450（弱结构｜现价低于该位 5.6%）
最近结构参考: Call Wall 450（现价低于该位 5.6%）
量化视角： 正 Gamma（1.21亿，无历史分位）｜正 Gamma 增强（+5万）｜现价位于 Flip 上方 10.43%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 415（MaxPain，仅结算参考）；上方 450（Call Wall，弱结构）。
• Gamma 区域：切换参考 385（全链重定价，覆盖 90%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-04  C +10.6k / P +14.0k ｜ Activity HIGH ｜ 2D
12-07  C +4.4k / P +6.1k ｜ Activity HIGH ｜ 5D
12-09  C +3.4k / P +2.3k ｜ Activity HIGH ｜ 7D
12-11  C +5.1k / P +11.4k ｜ Activity HIGH ｜ 9D

📆 12-04 Forward Structure
存量OI: C 160.7k / P 259.8k，今日变化ΔOI: C +10.6k / P +14.0k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 0.0%，净 delta 敞口 -197k shares
Top ΔOI: C 440 +2,481 ｜ C 450 +2,016 ｜ C 430 +1,777
仓位参考: Max Pain 390 ｜ Call Wall 400（-5.8%，弱）（OI 13.3k）
量化解读： 存量 Put 重｜净 delta 敞口 负 197,180 股

📆 12-07 Forward Structure
存量OI: C 15.9k / P 15.7k，今日变化ΔOI: C +4.4k / P +6.1k，平值价格ATM: C $8.25 / P $8.40 ｜ ATM IV 41.9%，净 delta 敞口 29k shares
Top ΔOI: P 380 +1,049 ｜ P 387 +711
仓位参考: Max Pain 402 ｜ Call Wall 450（+6.0%，弱）（OI 1.4k） ｜ Put Wall 387.5（-8.7%，弱）（OI 1.3k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 41.9%｜历史 Rank 2%（近端代理）｜IV/RV 0.73×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 29,077 股

📆 12-09 Forward Structure
存量OI: C 10.5k / P 5.6k，今日变化ΔOI: C +3.4k / P +2.3k，平值价格ATM: C $10.55 / P $10.40 ｜ ATM IV 45.2%，净 delta 敞口 82k shares
Top ΔOI: C 430 +1,521 ｜ C 435 +953
仓位参考: Max Pain 400 ｜ Call Wall 430（+1.3%）（OI 1.8k） ｜ Put Wall 400（-5.8%，弱）（OI 0.6k）
量化解读： 存量 Call 重｜ATM IV 45.2%｜历史 Rank 2%（近端代理）｜IV/RV 0.79×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 82,050 股

📆 12-11 Forward Structure
存量OI: C 49.6k / P 58.8k，今日变化ΔOI: C +5.1k / P +11.4k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 51.1%，净 delta 敞口 -40k shares
Top ΔOI: P 350 +1,575 ｜ P 425 +1,383
仓位参考: Max Pain 395 ｜ Call Wall 420（-1.1%）（OI 5.8k）
量化解读： 存量 Put 重｜ATM IV 51.1%｜历史 Rank 2%（近端代理）｜IV/RV 0.89×（近似）｜净 delta 敞口 负 39,683 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-02/TSLA_evening.json