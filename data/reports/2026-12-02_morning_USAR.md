# 期权晨报 2026-12-02（快照 10:20 ET）

📊 市场环境

SPY $739.01 ｜ QQQ $664.05
VIX 18.99 ↓1.4%（5D -32.9%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 33.1（fear）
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

🔍 重点速览: 今日无重点项（机械检查 highlight_v1）


## USAR

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
USAR  昨收 7.29 → 今开 7.19（-1.4%） | 较昨收变动（含盘初走势） ｜ 今日高 8.24 ｜ 低 7.15

Options: P/C成交量 0.06 | OI比 0.56 | ATM IV 115.8% | Skew 15.0pp | Term 0.93 | ExpMove ±18.2%（近端） | Rank 51%
量化视角： IV 中性（Rank 51%）｜期限结构正常（Term 0.93）｜保护溢价显著（Skew 15.0pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.56）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.06×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.56×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-04（2D）±18.2% ｜ 12-11（9D）±21.8% ｜ 12-18（16D）±23.4% ｜ 12-24（22D）±25.8%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -15,549 | GEX Change vs 上次快照 950,874 | Flip: Primary Flip: 8.10（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 183 / LOW 67 / INVALID 88
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 8.10（全链重定价，覆盖 100%）
最近结构参考: Flip 8（现价低于该位 0.1%）
量化视角： 负 Gamma（2万，无历史分位）｜负 Gamma 缓解（+95万）｜现价位于 Flip 下方 0.15%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 8（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 8（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-04  C +0 / P +0 ｜ Activity LOW ｜ 2D
12-11  C +0 / P +0 ｜ Activity LOW ｜ 9D
12-18  C +0 / P +0 ｜ Activity LOW ｜ 16D
12-24  C +0 / P +0 ｜ Activity LOW ｜ 22D

📆 12-04 Forward Structure
存量OI: C 4.1k / P 2.3k，今日变化ΔOI: C +0 / P +0，平值价格ATM: C $0.19 / P $1.28 ｜ ATM IV 115.8%，净 delta 敞口 0 shares
仓位参考: Max Pain 8 ｜ Call Wall 8（-1.1%，弱）（OI 0.3k） ｜ Put Wall 8.5（+5.1%，弱）（OI 0.3k）
量化解读： 存量 Call 重｜ATM IV 115.8%｜历史 Rank 51%（近端代理）｜IV/RV 1.23×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 0 股

12-11（Activity LOW）仓位参考: Max Pain 8 ｜ Call Wall 8.5（+5.1%，弱）（OI 2.1k） ｜ Put Wall 8（-1.1%，弱）（OI 0.2k）

12-18（Activity LOW）仓位参考: Max Pain 10 ｜ Put Wall 8（-1.1%，弱）（OI 10.8k）

12-24（Activity LOW）仓位参考: Max Pain 8 ｜ Call Wall 8（-1.1%）（OI 0.7k） ｜ Put Wall 8.5（+5.1%，弱）（OI 85）

📅 事件差分（观察，非因果）: 12-04（2D）ATM IV 115.8% vs 12-11 110.7%（差 +5.1pp）——覆盖 ISM 非制造业 PMI、Non Farm Payrolls、失业率、密歇根消费者信心 Consumer Sentiment Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-02/USAR_morning.json