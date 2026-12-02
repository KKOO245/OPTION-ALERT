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
🟡 **近现价集中开仓**: 12-04 139C ΔOI +9,484（距现价 -0.6%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-11 155C ΔOI -23,576 占该期限总 OI 15.3%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## SPCX

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SPCX: 今开 135.27 → 收盘 139.87（+3.4%） ｜ 今日高 140.28 ｜ 低 135.27 ｜ 昨收 137.50 → 收盘 139.87（+1.7%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.50 | OI比 0.81 | ATM IV 30.9% | Skew -1.3pp | Term 1.84 | ExpMove ±0.0%（近端） | Rank 3%
量化视角： IV 历史低位（Rank 3%，期权偏便宜）｜期限结构正常偏陡（Term 1.84）｜Put 保护异常便宜（Skew -1.3pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.81）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.50×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.81×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-04（2D）±0.0% ｜ 12-07（5D）±4.2% ｜ 12-09（7D）±5.6% ｜ 12-11（9D）±0.0%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 113,731,067 | GEX Change vs 上次快照 22,319,389 | Flip: Primary Flip: 131.80（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 95%（带内） ｜ IV 有效性: VALID 678 / LOW 252 / INVALID 1064
结构观察区: Primary Flip 131.80（全链重定价，覆盖 95%）
Call Wall 150（弱结构｜现价低于该位 6.8%）
最近结构参考: Flip 132（现价高于该位 6.1%）
量化视角： 正 Gamma（1.14亿，无历史分位）｜正 Gamma 增强（+2232万）｜现价位于 Flip 上方 6.12%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 137（MaxPain，仅结算参考）；上方 150（Call Wall，弱结构）。
• Gamma 区域：切换参考 132（全链重定价，覆盖 95%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-04  C +21.8k / P +10.9k ｜ Activity HIGH ｜ 2D
12-07  C +5.8k / P +3.2k ｜ Activity HIGH ｜ 5D
12-09  C +2.8k / P +3.1k ｜ Activity HIGH ｜ 7D
12-11  C -15.7k / P +4.4k ｜ Activity HIGH ｜ 9D

📆 12-04 Forward Structure
存量OI: C 224.0k / P 144.8k，今日变化ΔOI: C +21.8k / P +10.9k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 0.0%，净 delta 敞口 865k shares
Top ΔOI: C 139 +9,484 ｜ C 144 +2,884 ｜ C 140 +2,380
仓位参考: Max Pain 135 ｜ Call Wall 150（+7.2%）（OI 37.1k） ｜ Put Wall 140（+0.1%，弱）（OI 12.4k）
量化解读： 存量 Call 重｜净 delta 敞口 正 865,012 股

📆 12-07 Forward Structure
存量OI: C 18.5k / P 9.5k，今日变化ΔOI: C +5.8k / P +3.2k，平值价格ATM: C $2.96 / P $2.95 ｜ ATM IV 45.9%，净 delta 敞口 231k shares
Top ΔOI: C 140 +1,326 ｜ P 130 +1,203 ｜ C 135 +987
仓位参考: Max Pain 130 ｜ Call Wall 145（+3.7%）（OI 4.9k） ｜ Put Wall 130（-7.1%，弱）（OI 1.8k）
量化解读： 存量 Call 重｜ATM IV 45.9%｜历史 Rank 3%（近端代理）｜IV/RV 1.05×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 230,689 股

📆 12-09 Forward Structure
存量OI: C 7.8k / P 5.5k，今日变化ΔOI: C +2.8k / P +3.1k，平值价格ATM: C $3.96 / P $3.90 ｜ ATM IV 50.7%，净 delta 敞口 67k shares
Top ΔOI: C 138 +661 ｜ C 140 +485
仓位参考: Max Pain 131 ｜ Call Wall 140（+0.1%，弱）（OI 0.8k） ｜ Put Wall 135（-3.5%，弱）（OI 0.3k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 50.7%｜历史 Rank 3%（近端代理）｜IV/RV 1.16×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 66,949 股

📆 12-11 Forward Structure
存量OI: C 81.0k / P 73.2k，今日变化ΔOI: C -15.7k / P +4.4k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 77.9%，净 delta 敞口 39k shares
Top ΔOI: C 155 -23,576 ｜ C 140 +1,151 ｜ C 139 +1,145
仓位参考: Max Pain 131 ｜ Call Wall 145（+3.7%，弱）（OI 12.2k） ｜ Put Wall 140（+0.1%，弱）（OI 3.9k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 77.9%｜历史 Rank 3%（近端代理）｜IV/RV 1.78×（近似）｜净 delta 敞口 正 38,993 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-02/SPCX_evening.json