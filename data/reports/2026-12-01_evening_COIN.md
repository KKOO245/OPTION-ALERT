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
🟡 **近现价集中开仓**: 12-04 107P ΔOI +3,185（距现价 -2.4%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）

📦 月度归档提醒：上个月的数据归档已上传 GitHub Releases，请在 D:\git\Option Alert-数据储存 下载解压保存（以后仓库做月度清理时，归档就是完整副本）。


## COIN

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
COIN: 今开 111.11 → 收盘 109.59（-1.4%） ｜ 今日高 113.62 ｜ 低 109.29 ｜ 昨收 103.91 → 收盘 109.59（+5.5%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.80 | OI比 0.68 | ATM IV 84.9% | Skew 4.5pp | Term 0.81 | ExpMove ±6.2%（近端） | Rank 71%
量化视角： IV 中性（Rank 71%）｜期限结构倒挂（Term 0.81，近月 IV 高于远月）｜保护溢价中性（Skew 4.5pp）｜存量 Call 偏重（OI比 0.68）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.80×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.68×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-04（3D）±6.2% ｜ 12-11（10D）±10.1% ｜ 12-18（17D）±12.8% ｜ 12-24（23D）±13.7%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 15,986,434 | GEX Change vs 上次快照 1,109,028 | Flip: Primary Flip: 98.60（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 402 / LOW 201 / INVALID 323
结构观察区: Primary Flip 98.60（全链重定价，覆盖 100%）
Put Wall 110（弱结构｜现价低于该位 0.4%）
最近结构参考: Put Wall 110（现价低于该位 0.4%）
量化视角： 正 Gamma（1599万，无历史分位）｜正 Gamma 增强（+111万）｜现价位于 Flip 上方 11.14%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 104（MaxPain，仅结算参考）；上方 110（Put Wall，弱结构）。
• Gamma 区域：切换参考 99（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-04  C +4.0k / P +9.1k ｜ Activity HIGH ｜ 3D
12-11  C +1.3k / P +0.9k ｜ Activity HIGH ｜ 10D
12-18  C +2.1k / P +7.6k ｜ Activity HIGH ｜ 17D
12-24  C +0.5k / P +0.2k ｜ Activity HIGH ｜ 23D

📆 12-04 Forward Structure
存量OI: C 65.6k / P 44.4k，今日变化ΔOI: C +4.0k / P +9.1k，平值价格ATM: C $3.20 / P $3.65 ｜ ATM IV 84.9%，净 delta 敞口 274k shares
Top ΔOI: P 107 +3,185 ｜ P 96 +2,633
仓位参考: Max Pain 104 ｜ Call Wall 105（-4.2%，弱）（OI 7.8k） ｜ Put Wall 100（-8.8%，弱）（OI 4.0k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 84.9%｜历史 Rank 71%（近端代理）｜IV/RV 1.55×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 274,297 股

📆 12-11 Forward Structure
存量OI: C 7.9k / P 9.1k，今日变化ΔOI: C +1.3k / P +0.9k，平值价格ATM: C $5.35 / P $5.70 ｜ ATM IV 77.0%，净 delta 敞口 50k shares
Top ΔOI: P 100 -212
仓位参考: Max Pain 110 ｜ Call Wall 120（+9.5%，弱）（OI 0.3k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 77.0%｜历史 Rank 71%（近端代理）｜IV/RV 1.41×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 49,628 股

📆 12-18 Forward Structure
存量OI: C 149.3k / P 62.3k，今日变化ΔOI: C +2.1k / P +7.6k，平值价格ATM: C $6.95 / P $7.13 ｜ ATM IV 74.5%，净 delta 敞口 65k shares
仓位参考: Max Pain 130 ｜ Put Wall 110（+0.4%）（OI 7.9k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 74.5%｜历史 Rank 71%（近端代理）｜IV/RV 1.36×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 65,421 股

📆 12-24 Forward Structure
存量OI: C 5.3k / P 2.7k，今日变化ΔOI: C +0.5k / P +0.2k，平值价格ATM: C $8.25 / P $6.81 ｜ ATM IV 72.4%，净 delta 敞口 11k shares
Top ΔOI: C 120 +370 ｜ P 100 +125
仓位参考: Max Pain 105 ｜ Call Wall 120（+9.5%，弱）（OI 0.6k） ｜ Put Wall 105（-4.2%）（OI 0.6k）
量化解读： 存量 Call 重｜ATM IV 72.4%｜历史 Rank 71%（近端代理）｜IV/RV 1.32×（近似）｜净 delta 敞口 正 11,474 股

📅 事件差分（观察，非因果）: 12-04（3D）ATM IV 84.9% vs 12-11 77.0%（差 +7.9pp）——覆盖 ISM 制造业 PMI、职位空缺(JOLTS) Job Openings 等
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-01/COIN_evening.json