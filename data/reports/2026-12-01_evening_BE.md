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
🟡 **事件差分**: 12-04 ATM IV 113.0% vs 12-11 98.6%（差 +14.4pp）
   ⇒ 覆盖事件的期限隐含波动相对相邻期限偏高（观察，非因果）
🟡 **近现价集中开仓**: 12-04 230C ΔOI +1,772（距现价 +1.2%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）

📦 月度归档提醒：上个月的数据归档已上传 GitHub Releases，请在 D:\git\Option Alert-数据储存 下载解压保存（以后仓库做月度清理时，归档就是完整副本）。


## BE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
BE: 今开 211.07 → 收盘 227.22（+7.7%） ｜ 今日高 232.25 ｜ 低 209.00 ｜ 昨收 192.42 → 收盘 227.22（+18.1%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.58 | OI比 0.81 | ATM IV 113.0% | Skew 1.9pp | Term 0.77 | ExpMove ±8.1%（近端） | Rank 70%
量化视角： IV 中性（Rank 70%）｜期限结构倒挂（Term 0.77，近月 IV 高于远月）｜保护溢价薄（Skew 1.9pp）｜存量 Call 偏重（OI比 0.81）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.58×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.81×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-04（3D）±8.1% ｜ 12-11（10D）±12.9% ｜ 12-18（17D）±16.5% ｜ 12-24（23D）±18.1%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 8,149,461 | GEX Change vs 上次快照 188,153 | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 529 / LOW 131 / INVALID 210
结构观察区: NO_CROSS
量化视角： 正 Gamma（815万，无历史分位）｜正 Gamma 增强（+19万）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 172（MaxPain，仅结算参考）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-04  C +14.6k / P +8.6k ｜ Activity HIGH ｜ 3D
12-11  C +3.8k / P +1.8k ｜ Activity HIGH ｜ 10D
12-18  C +1.2k / P +1.5k ｜ Activity MEDIUM △ ｜ 17D
12-24  C +0.7k / P +0.5k ｜ Activity HIGH ｜ 23D

📆 12-04 Forward Structure
存量OI: C 39.1k / P 31.8k，今日变化ΔOI: C +14.6k / P +8.6k，平值价格ATM: C $9.03 / P $9.39 ｜ ATM IV 113.0%，净 delta 敞口 1.1M shares
Top ΔOI: C 200 +1,898 ｜ C 230 +1,772 ｜ C 220 +1,764
仓位参考: Max Pain 172 ｜ Call Wall 220（-3.2%，弱）（OI 2.5k）
量化解读： 存量 Call 重｜ATM IV 113.0%｜历史 Rank 70%（近端代理）｜IV/RV 0.85×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 1,098,760 股

📆 12-11 Forward Structure
存量OI: C 11.5k / P 8.2k，今日变化ΔOI: C +3.8k / P +1.8k，平值价格ATM: C $15.90 / P $13.35 ｜ ATM IV 98.6%，净 delta 敞口 272k shares
Top ΔOI: C 200 +786 ｜ C 175 +471
仓位参考: Max Pain 175 ｜ Call Wall 230（+1.2%，弱）（OI 0.6k）
量化解读： 存量 Call 重｜ATM IV 98.6%｜历史 Rank 70%（近端代理）｜IV/RV 0.74×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 272,478 股

12-18（MEDIUM △）Top ΔOI: 200C +1,646 ｜ 210C -1,083
12-18（MEDIUM △）仓位参考: Max Pain 200 ｜ Call Wall 220（-3.2%，弱）（OI 4.0k） ｜ Put Wall 210（-7.6%，弱）（OI 4.2k）

📆 12-24 Forward Structure
存量OI: C 5.7k / P 5.3k，今日变化ΔOI: C +0.7k / P +0.5k，平值价格ATM: C $22.44 / P $18.68 ｜ ATM IV 90.9%，净 delta 敞口 45k shares
Top ΔOI: P 155 +391 ｜ C 185 +209
仓位参考: Max Pain 170 ｜ Call Wall 215（-5.4%，弱）（OI 0.4k）
量化解读： 存量两侧均衡｜ATM IV 90.9%｜历史 Rank 70%（近端代理）｜IV/RV 0.69×（近似）｜净 delta 敞口 正 44,557 股

📅 事件差分（观察，非因果）: 12-04（3D）ATM IV 113.0% vs 12-11 98.6%（差 +14.4pp）——覆盖 ISM 制造业 PMI、职位空缺(JOLTS) Job Openings 等
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-01/BE_evening.json