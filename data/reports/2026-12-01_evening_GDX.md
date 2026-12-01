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
🟡 **近现价集中开仓**: 12-02 77P ΔOI +2,075（距现价 -1.5%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-02 77P ΔOI +2,075 占该期限总 OI 23.3%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）

📦 月度归档提醒：上个月的数据归档已上传 GitHub Releases，请在 D:\git\Option Alert-数据储存 下载解压保存（以后仓库做月度清理时，归档就是完整副本）。


## GDX

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
GDX: 今开 78.89 → 收盘 78.14（-0.9%） ｜ 今日高 79.15 ｜ 低 77.47 ｜ 昨收 77.99 → 收盘 78.14（+0.2%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-08，窗口结束前不做对错判定）

Options: P/C成交量 0.61 | OI比 0.97 | ATM IV 49.5% | Skew 0.6pp | Term 0.93 | ExpMove ±2.5%（近端） | Rank 78%
量化视角： IV 历史高位（Rank 78%，期权偏贵）｜期限结构正常（Term 0.93）｜保护溢价薄（Skew 0.6pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.61×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.97×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-02（1D）±2.5% ｜ 12-04（3D）±4.0% ｜ 12-07（6D）±4.0% ｜ 12-09（8D）±6.0%
   ⇒ IV–VIX Spread: +30.2pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 32,511,108 | GEX Change vs 上次快照 -2,572,061 | Flip: Primary Flip: 75.66（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 98%（带内） ｜ IV 有效性: VALID 551 / LOW 191 / INVALID 538
结构观察区: Primary Flip 75.66（全链重定价，覆盖 98%）
Put Wall 75（弱结构｜现价高于该位 4.2%）
最近结构参考: Flip 76（现价高于该位 3.3%）
量化视角： 正 Gamma（3251万，无历史分位）｜正 Gamma 减弱（257万）｜现价位于 Flip 上方 3.27%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 75（Put Wall，弱结构） / 77（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 76（全链重定价，覆盖 98%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-02  C +2.4k / P +2.8k ｜ Activity HIGH ｜ 1D
12-04  C +0.8k / P +4.4k ｜ Activity HIGH ｜ 3D
12-07  C +0.5k / P +0.3k ｜ Activity HIGH ｜ 6D
12-09  C +0.1k / P +0.9k ｜ Activity HIGH ｜ 8D

📆 12-02 Forward Structure
存量OI: C 4.5k / P 4.4k，今日变化ΔOI: C +2.4k / P +2.8k，平值价格ATM: C $1.26 / P $0.70 ｜ ATM IV 49.5%，净 delta 敞口 34k shares
Top ΔOI: P 77 +2,075 ｜ C 78 +2,001 ｜ P 76 +330
仓位参考: Max Pain 77 ｜ Call Wall 78（-0.2%）（OI 2.1k） ｜ Put Wall 77（-1.5%）（OI 2.1k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 49.5%｜历史 Rank 78%（近端代理）｜IV/RV 0.85×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 33,942 股

📆 12-04 Forward Structure
存量OI: C 78.5k / P 30.5k，今日变化ΔOI: C +0.8k / P +4.4k，平值价格ATM: C $1.77 / P $1.37 ｜ ATM IV 51.3%，净 delta 敞口 -64k shares
Top ΔOI: P 76 +1,988 ｜ P 75 +979 ｜ P 71 +957
仓位参考: Max Pain 76 ｜ Call Wall 76（-2.7%，弱）（OI 20.1k） ｜ Put Wall 76（-2.7%，弱）（OI 2.5k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 51.3%｜历史 Rank 78%（近端代理）｜IV/RV 0.88×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 63,979 股

📆 12-07 Forward Structure
存量OI: C 1.5k / P 0.9k，今日变化ΔOI: C +0.5k / P +0.3k，平值价格ATM: C $2.00 / P $1.13 ｜ ATM IV 43.3%，净 delta 敞口 -4k shares
Top ΔOI: P 78 +260 ｜ C 81 +255
仓位参考: Max Pain 77 ｜ Call Wall 77（-1.5%）（OI 0.6k） ｜ Put Wall 78（-0.2%，弱）（OI 0.3k）
量化解读： 存量 Call 重｜ATM IV 43.3%｜历史 Rank 78%（近端代理）｜IV/RV 0.74×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 3,737 股

📆 12-09 Forward Structure
存量OI: C 0.5k / P 1.0k，今日变化ΔOI: C +0.1k / P +0.9k，平值价格ATM: C $2.56 / P $2.10 ｜ ATM IV 46.9%，净 delta 敞口 -37k shares
Top ΔOI: P 78 +539 ｜ P 79 +259 ｜ C 82 +90
仓位参考: Max Pain 79 ｜ Call Wall 80（+2.4%，弱）（OI 0.1k） ｜ Put Wall 78（-0.2%）（OI 0.5k）
量化解读： 存量 Put 重｜ATM IV 46.9%｜历史 Rank 78%（近端代理）｜IV/RV 0.80×（近似）｜净 delta 敞口 负 36,587 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime DOWN | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 3 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-01/GDX_evening.json