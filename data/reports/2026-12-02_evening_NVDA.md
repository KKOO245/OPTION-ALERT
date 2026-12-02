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
🔴 **事件差分**: 12-04（2D）ATM IV 82.5% vs 12-07 62.1%（差 +20.4pp），覆盖 ISM 非制造业 PMI、Non Farm Payrolls、失业率、密歇根消费者信心 Consumer Sentiment Prel
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-09 155C ΔOI +3,927（距现价 +2.2%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## NVDA

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
NVDA: 今开 153.07 → 收盘 151.72（-0.9%） ｜ 今日高 153.43 ｜ 低 149.22 ｜ 昨收 156.67 → 收盘 151.72（-3.2%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.64 | OI比 0.57 | ATM IV 61.1% | Skew 20.6pp | Term 0.96 | ExpMove ±4.9%（近端） | Rank 83%
量化视角： IV 历史高位（Rank 83%，期权偏贵）｜期限结构正常（Term 0.96）｜保护溢价显著（Skew 20.6pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.57）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.64×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.57×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-04（2D）±4.9% ｜ 12-07（5D）±5.9% ｜ 12-09（7D）±7.0% ｜ 12-11（9D）±8.0%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 119,557,470 | GEX Change vs 上次快照 6,710,606 | Flip: Primary Flip: 144.93（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 93%（带内） ｜ IV 有效性: VALID 1236 / LOW 277 / INVALID 839
结构观察区: Primary Flip 144.93（全链重定价，覆盖 93%）
最近结构参考: Flip 145（现价高于该位 4.7%）
量化视角： 正 Gamma（1.20亿，无历史分位）｜正 Gamma 增强（+671万）｜现价位于 Flip 上方 4.69%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 155（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 145（全链重定价，覆盖 93%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-04  C +37.0k / P +28.5k ｜ Activity HIGH ｜ 2D
12-07  C +13.6k / P +12.0k ｜ Activity HIGH ｜ 5D
12-09  C +16.0k / P +3.1k ｜ Activity HIGH ｜ 7D
12-11  C +15.1k / P +7.9k ｜ Activity HIGH ｜ 9D

📆 12-04 Forward Structure
存量OI: C 580.8k / P 395.5k，今日变化ΔOI: C +37.0k / P +28.5k，平值价格ATM: C $3.40 / P $4.07 ｜ ATM IV 82.5%，净 delta 敞口 -1.3M shares
Top ΔOI: C 170 +11,029 ｜ C 175 +5,581
仓位参考: Max Pain 150 ｜ Call Wall 160（+5.5%，弱）（OI 61.7k） ｜ Put Wall 150（-1.1%，弱）（OI 17.2k）
量化解读： 存量 Call 重｜ATM IV 82.5%｜历史 Rank 83%（近端代理）｜IV/RV 0.67×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 1,333,543 股

📆 12-07 Forward Structure
存量OI: C 61.2k / P 31.9k，今日变化ΔOI: C +13.6k / P +12.0k，平值价格ATM: C $4.20 / P $4.81 ｜ ATM IV 62.1%，净 delta 敞口 -131k shares
Top ΔOI: C 170 +2,303 ｜ P 141 +2,134 ｜ C 160 +1,937
仓位参考: Max Pain 150 ｜ Call Wall 160（+5.5%，弱）（OI 6.8k） ｜ Put Wall 141（-7.1%）（OI 3.9k）
量化解读： 存量 Call 重｜ATM IV 62.1%｜历史 Rank 83%（近端代理）｜IV/RV 0.51×（近似）｜净 delta 敞口 负 131,246 股

📆 12-09 Forward Structure
存量OI: C 29.5k / P 11.0k，今日变化ΔOI: C +16.0k / P +3.1k，平值价格ATM: C $5.01 / P $5.68 ｜ ATM IV 63.6%，净 delta 敞口 213k shares
Top ΔOI: C 155 +3,927 ｜ C 182 +3,580 ｜ C 170 +2,278
仓位参考: Max Pain 152 ｜ Call Wall 155（+2.2%，弱）（OI 5.6k） ｜ Put Wall 142（-6.4%，弱）（OI 1.1k）
量化解读： 存量 Call 重｜ATM IV 63.6%｜历史 Rank 83%（近端代理）｜IV/RV 0.52×（近似）｜净 delta 敞口 正 212,668 股

📆 12-11 Forward Structure
存量OI: C 188.0k / P 125.9k，今日变化ΔOI: C +15.1k / P +7.9k，平值价格ATM: C $5.80 / P $6.40 ｜ ATM IV 64.0%，净 delta 敞口 -95k shares
Top ΔOI: C 170 +2,880 ｜ C 180 +2,074
仓位参考: Max Pain 155 ｜ Call Wall 160（+5.5%，弱）（OI 10.0k） ｜ Put Wall 150（-1.1%，弱）（OI 6.3k）
量化解读： 存量 Call 重｜ATM IV 64.0%｜历史 Rank 83%（近端代理）｜IV/RV 0.52×（近似）｜净 delta 敞口 负 94,762 股

📅 事件差分（观察，非因果）: 12-04（2D）ATM IV 82.5% vs 12-07 62.1%（差 +20.4pp）——覆盖 ISM 非制造业 PMI、Non Farm Payrolls、失业率、密歇根消费者信心 Consumer Sentiment Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-02/NVDA_evening.json