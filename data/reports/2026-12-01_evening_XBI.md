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

🔍 重点速览: 今日无重点项（机械检查 highlight_v1）

📦 月度归档提醒：上个月的数据归档已上传 GitHub Releases，请在 D:\git\Option Alert-数据储存 下载解压保存（以后仓库做月度清理时，归档就是完整副本）。


## XBI

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
XBI: 今开 159.90 → 收盘 160.36（+0.3%） ｜ 今日高 161.68 ｜ 低 158.31 ｜ 昨收 160.26 → 收盘 160.36（+0.1%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 4.01 | OI比 10.20 | ATM IV 37.8% | Skew 3.5pp | Term 0.95 | ExpMove ±5.0%（近端） | Rank 72%
量化视角： IV 中性（Rank 72%）｜期限结构正常（Term 0.95）｜保护溢价中性（Skew 3.5pp）｜当日成交偏 Put（P/C量 4.01）——观察点，非方向信号
   ⇒ Put/Call Volume: 4.01×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 10.20×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 12-04（3D）±5.0% ｜ 12-11（10D）±5.8% ｜ 12-18（17D）±7.6% ｜ 12-24（23D）±8.3%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 24,828,852 | GEX Change vs 上次快照 -1,614,685 | Flip: Primary Flip: 152.67（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 98%（带内） ｜ IV 有效性: VALID 354 / LOW 99 / INVALID 395
结构观察区: Primary Flip 152.67（全链重定价，覆盖 98%）
最近结构参考: Flip 153（现价高于该位 5.0%）
量化视角： 正 Gamma（2483万，无历史分位）｜正 Gamma 减弱（161万）｜现价位于 Flip 上方 5.03%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 154（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 153（全链重定价，覆盖 98%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-04  C +0 / P +0 ｜ Activity LOW ｜ 3D
12-11  C +0 / P +0 ｜ Activity LOW ｜ 10D
12-18  C +0 / P +0 ｜ Activity LOW ｜ 17D
12-24  C +0 / P +0 ｜ Activity LOW ｜ 23D

📆 12-04 Forward Structure
存量OI: C 1.7k / P 17.7k，今日变化ΔOI: C +0 / P +0，平值价格ATM: C $2.24 / P $5.75 ｜ ATM IV 37.8%，净 delta 敞口 0 shares
仓位参考: Max Pain 154 ｜ Call Wall 157.5（-1.8%，弱）（OI 0.2k） ｜ Put Wall 150（-6.5%，弱）（OI 0.6k）
量化解读： 存量 Put 重｜ATM IV 37.8%｜历史 Rank 72%（近端代理）｜IV/RV 1.01×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 0 股

12-11（Activity LOW）仓位参考: Max Pain 150 ｜ Call Wall 162（+1.0%，弱）（OI 0.9k） ｜ Put Wall 150（-6.5%，弱）（OI 2.0k）

12-18（Activity LOW）仓位参考: Max Pain 140

12-24（Activity LOW）仓位参考: Max Pain 154 ｜ Call Wall 155（-3.3%）（OI 0.3k） ｜ Put Wall 160（-0.2%，弱）（OI 0.1k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-01/XBI_evening.json