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
🟡 **事件差分**: 12-04 ATM IV 107.3% vs 12-11 96.7%（差 +10.6pp）
   ⇒ 覆盖事件的期限隐含波动相对相邻期限偏高（观察，非因果）
🟡 **近现价集中开仓**: 12-04 88C ΔOI +4,610（距现价 +3.1%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）

📦 月度归档提醒：上个月的数据归档已上传 GitHub Releases，请在 D:\git\Option Alert-数据储存 下载解压保存（以后仓库做月度清理时，归档就是完整副本）。


## MSTR

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
MSTR: 今开 85.02 → 收盘 85.39（+0.4%） ｜ 今日高 87.41 ｜ 低 84.20 ｜ 昨收 79.55 → 收盘 85.39（+7.3%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-08，窗口结束前不做对错判定）

Options: P/C成交量 0.89 | OI比 0.57 | ATM IV 107.4% | Skew 6.1pp | Term 0.79 | ExpMove ±7.8%（近端） | Rank 84%
量化视角： IV 历史高位（Rank 84%，期权偏贵）｜期限结构倒挂（Term 0.79，近月 IV 高于远月）｜保护溢价显著（Skew 6.1pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.57）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.89×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.57×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-04（3D）±7.8% ｜ 12-11（10D）±12.7% ｜ 12-18（17D）±15.9% ｜ 12-24（23D）±17.6%
   ⇒ IV–VIX Spread: +88.1pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 58,918,150 | GEX Change vs 上次快照 -424,895 | Flip: Primary Flip: 76.22（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 488 / LOW 189 / INVALID 267
结构观察区: Primary Flip 76.22（全链重定价，覆盖 100%）
Call Wall 85（弱结构｜现价高于该位 0.5%）
最近结构参考: Call Wall 85（现价高于该位 0.5%）
量化视角： 正 Gamma（5892万，无历史分位）｜正 Gamma 减弱（42万）｜现价位于 Flip 上方 12.03%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 81（MaxPain，仅结算参考） / 85（Call Wall，弱结构）。
• Gamma 区域：切换参考 76（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-04  C +21.8k / P +12.5k ｜ Activity HIGH ｜ 3D
12-11  C +3.0k / P +8.6k ｜ Activity HIGH ｜ 10D
12-18  C +2.5k / P +4.0k ｜ Activity HIGH ｜ 17D
12-24  C +0.6k / P +4.8k ｜ Activity HIGH ｜ 23D

📆 12-04 Forward Structure
存量OI: C 283.5k / P 161.2k，今日变化ΔOI: C +21.8k / P +12.5k，平值价格ATM: C $3.60 / P $3.10 ｜ ATM IV 107.3%，净 delta 敞口 847k shares
Top ΔOI: C 88 +4,610 ｜ C 83 +3,932 ｜ P 77 +3,089
仓位参考: Max Pain 81 ｜ Call Wall 90（+5.4%，弱）（OI 38.7k） ｜ Put Wall 77（-9.8%，弱）（OI 9.0k）
量化解读： 存量 Call 重｜ATM IV 107.3%｜历史 Rank 84%（近端代理）｜IV/RV 1.49×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 846,574 股

📆 12-11 Forward Structure
存量OI: C 23.3k / P 61.7k，今日变化ΔOI: C +3.0k / P +8.6k，平值价格ATM: C $5.67 / P $5.21 ｜ ATM IV 96.7%，净 delta 敞口 108k shares
Top ΔOI: P 66 +2,017 ｜ P 76 +1,050
仓位参考: Max Pain 85 ｜ Call Wall 90（+5.4%，弱）（OI 2.3k） ｜ Put Wall 80（-6.3%，弱）（OI 3.8k）
量化解读： 存量 Put 重｜ATM IV 96.7%｜历史 Rank 84%（近端代理）｜IV/RV 1.34×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 107,507 股

📆 12-18 Forward Structure
存量OI: C 266.9k / P 208.6k，今日变化ΔOI: C +2.5k / P +4.0k，平值价格ATM: C $7.15 / P $6.45 ｜ ATM IV 92.7%，净 delta 敞口 88k shares
Top ΔOI: P 70 +781
仓位参考: Max Pain 100 ｜ Call Wall 85（-0.5%，弱）（OI 9.7k） ｜ Put Wall 77（-9.8%，弱）（OI 13.3k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 92.7%｜历史 Rank 84%（近端代理）｜IV/RV 1.29×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 87,683 股

📆 12-24 Forward Structure
存量OI: C 9.4k / P 20.0k，今日变化ΔOI: C +0.6k / P +4.8k，平值价格ATM: C $7.84 / P $7.23 ｜ ATM IV 88.4%，净 delta 敞口 -47k shares
Top ΔOI: P 75 +1,165 ｜ P 60 +1,081
仓位参考: Max Pain 105 ｜ Call Wall 90（+5.4%，弱）（OI 0.5k） ｜ Put Wall 90（+5.4%，弱）（OI 1.3k）
量化解读： 存量 Put 重｜ATM IV 88.4%｜历史 Rank 84%（近端代理）｜IV/RV 1.23×（近似）｜净 delta 敞口 负 47,233 股

📅 事件差分（观察，非因果）: 12-04（3D）ATM IV 107.3% vs 12-11 96.7%（差 +10.6pp）——覆盖 ISM 制造业 PMI、职位空缺(JOLTS) Job Openings 等
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime RANGE | Location near_call_concentration | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 3 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-01/MSTR_evening.json