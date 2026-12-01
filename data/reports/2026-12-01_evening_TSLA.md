# 期权晚报 2026-12-01（快照 16:40 ET）

📊 市场环境

SPY $739.05 ｜ QQQ $670.01
VIX 19.26 ↓12.3%（5D -26.9%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 35.0（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据来源：全部更新自 2026-12-01

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周二 12-01 10:00　【高】ISM 制造业 PMI　预测 55 ｜ 实际 55.4 ｜ 前值 55.5　✅ 今日已公布
- 周二 12-01 10:00　【高】职位空缺(JOLTS) Job Openings　预测 7.45 ｜ 实际 7.739 ｜ 前值 7.525　✅ 今日已公布
- 周四 12-03 10:00　【高】ISM 非制造业 PMI　预测 54.5 ｜ 实际 待公布 ｜ 前值 54.5
- 周五 12-04 08:30　【高】Non Farm Payrolls　预测 90 ｜ 实际 待公布 ｜ 前值 165
- 周五 12-04 08:30　【高】失业率　预测 4.1 ｜ 实际 待公布 ｜ 前值 4.1
- 周五 12-04 10:00　【高】密歇根消费者信心 Consumer Sentiment Prel　预测 53 ｜ 实际 待公布 ｜ 前值 51

🔍 重点速览
🔴 **事件差分**: 12-02（1D）ATM IV 44.6% vs 12-04 20.0%（差 +24.6pp），覆盖 ISM 制造业 PMI、职位空缺(JOLTS) Job Openings
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-02 420C ΔOI +4,129（距现价 -1.1%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）

📦 月度归档提醒：上个月的数据归档已上传 GitHub Releases，请在 D:\git\Option Alert-数据储存 下载解压保存（以后仓库做月度清理时，归档就是完整副本）。


## TSLA

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
TSLA: 今开 417.69 → 收盘 424.46（+1.6%） ｜ 今日高 425.66 ｜ 低 413.13 ｜ 昨收 413.73 → 收盘 424.46（+2.6%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.44 | OI比 0.76 | ATM IV 44.6% | Skew 3.5pp | Term 1.22 | ExpMove ±1.9%（近端） | Rank 22%
量化视角： IV 历史低位（Rank 22%，期权偏便宜）｜期限结构正常偏陡（Term 1.22）｜保护溢价中性（Skew 3.5pp）｜存量 Call 偏重（OI比 0.76）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.44×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.76×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-02（1D）±1.9% ｜ 12-04（3D）±0.0% ｜ 12-07（6D）±4.3% ｜ 12-09（8D）±5.3%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 143,468,120 | GEX Change vs 上次快照 3,601,141 | Flip: Primary Flip: 381.76（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 1157 / LOW 266 / INVALID 877
结构观察区: Primary Flip 381.76（全链重定价，覆盖 99%）
Call Wall 450（弱结构｜现价低于该位 5.7%）
最近结构参考: Call Wall 450（现价低于该位 5.7%）
量化视角： 正 Gamma（1.43亿，无历史分位）｜正 Gamma 增强（+360万）｜现价位于 Flip 上方 11.18%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 400（MaxPain，仅结算参考）；上方 450（Call Wall，弱结构）。
• Gamma 区域：切换参考 382（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-02  C +35.7k / P +22.0k ｜ Activity HIGH ｜ 1D
12-04  C +29.5k / P +40.4k ｜ Activity HIGH ｜ 3D
12-07  C +4.5k / P +3.1k ｜ Activity HIGH ｜ 6D
12-09  C +3.2k / P +2.0k ｜ Activity HIGH ｜ 8D

📆 12-02 Forward Structure
存量OI: C 55.5k / P 42.2k，今日变化ΔOI: C +35.7k / P +22.0k，平值价格ATM: C $3.93 / P $4.10 ｜ ATM IV 44.6%，净 delta 敞口 1.4M shares
Top ΔOI: C 450 +4,967 ｜ C 420 +4,129 ｜ C 425 +2,517
仓位参考: Max Pain 400 ｜ Call Wall 420（-1.1%，弱）（OI 7.3k） ｜ Put Wall 410（-3.4%，弱）（OI 2.4k）
量化解读： 存量 Call 重｜ATM IV 44.6%｜历史 Rank 22%（近端代理）｜IV/RV 0.75×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 1,372,399 股

📆 12-04 Forward Structure
存量OI: C 150.1k / P 245.8k，今日变化ΔOI: C +29.5k / P +40.4k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 20.0%，净 delta 敞口 609k shares
Top ΔOI: C 450 +4,202 ｜ C 430 +3,972
仓位参考: Max Pain 385 ｜ Call Wall 400（-5.8%）（OI 13.9k）
量化解读： 存量 Put 重｜ATM IV 20.0%｜历史 Rank 22%（近端代理）｜IV/RV 0.34×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 609,083 股

📆 12-07 Forward Structure
存量OI: C 11.5k / P 9.6k，今日变化ΔOI: C +4.5k / P +3.1k，平值价格ATM: C $9.14 / P $9.18 ｜ ATM IV 42.0%，净 delta 敞口 92k shares
Top ΔOI: C 415 +588 ｜ P 397 +469
仓位参考: Max Pain 398 ｜ Call Wall 450（+6.0%，弱）（OI 0.9k） ｜ Put Wall 400（-5.8%，弱）（OI 0.6k）
量化解读： 存量 Call 重｜ATM IV 42.0%｜历史 Rank 22%（近端代理）｜IV/RV 0.71×（近似）｜净 delta 敞口 正 91,663 股

📆 12-09 Forward Structure
存量OI: C 7.1k / P 3.3k，今日变化ΔOI: C +3.2k / P +2.0k，平值价格ATM: C $11.05 / P $11.60 ｜ ATM IV 43.6%，净 delta 敞口 116k shares
Top ΔOI: C 425 +732 ｜ C 420 +567 ｜ P 385 +306
仓位参考: Max Pain 390 ｜ Call Wall 450（+6.0%，弱）（OI 0.8k） ｜ Put Wall 390（-8.1%，弱）（OI 0.3k）
量化解读： 存量 Call 重｜ATM IV 43.6%｜历史 Rank 22%（近端代理）｜IV/RV 0.73×（近似）｜净 delta 敞口 正 115,558 股

📅 事件差分（观察，非因果）: 12-02（1D）ATM IV 44.6% vs 12-04 20.0%（差 +24.6pp）——覆盖 ISM 制造业 PMI、职位空缺(JOLTS) Job Openings
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-01/TSLA_evening.json