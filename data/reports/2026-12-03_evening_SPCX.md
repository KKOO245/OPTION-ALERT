# 期权晚报 2026-12-03（快照 16:40 ET）

📊 市场环境

SPY $739.18 ｜ QQQ $672.16
VIX 18.46 ↑0.4%（5D -31.1%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 47.2（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据来源：全部更新自 2026-12-03

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周四 12-03 10:00　【高】ISM 非制造业 PMI　预测 54.5 ｜ 实际 55.8 ｜ 前值 54.5　✅ 今日已公布
- 周五 12-04 08:30　【高】Non Farm Payrolls　预测 90 ｜ 实际 待公布 ｜ 前值 165
- 周五 12-04 08:30　【高】失业率　预测 4.1 ｜ 实际 待公布 ｜ 前值 4.1
- 周五 12-04 10:00　【高】密歇根消费者信心 Consumer Sentiment Prel　预测 53 ｜ 实际 待公布 ｜ 前值 51

🔍 重点速览
🟡 **近现价集中开仓**: 12-04 145C ΔOI +3,608（距现价 +4.5%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SPCX

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SPCX: 今开 138.46 → 收盘 138.74（+0.2%） ｜ 今日高 140.75 ｜ 低 137.71 ｜ 昨收 139.87 → 收盘 138.74（-0.8%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.53 | OI比 0.68 | ATM IV 55.5% | Skew 6.1pp | Term 1.00 | ExpMove ±0.0%（近端） | Rank 39%
量化视角： IV 中性（Rank 39%）｜期限结构正常（Term 1.00）｜保护溢价显著（Skew 6.1pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.68）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.53×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.68×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-04（1D）±0.0% ｜ 12-07（4D）±3.8% ｜ 12-09（6D）±5.4% ｜ 12-11（8D）±0.0%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 104,252,626 | GEX Change vs 上次快照 -4,722,343 | Flip: Primary Flip: 132.59（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 749 / LOW 206 / INVALID 1031
结构观察区: Primary Flip 132.59（全链重定价，覆盖 100%）
Call Wall 150（弱结构｜现价低于该位 7.5%）
最近结构参考: Flip 133（现价高于该位 4.6%）
量化视角： 正 Gamma（1.04亿，无历史分位）｜正 Gamma 减弱（472万）｜现价位于 Flip 上方 4.64%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 135（MaxPain，仅结算参考）；上方 150（Call Wall，弱结构）。
• Gamma 区域：切换参考 133（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-04  C +17.5k / P +20.1k ｜ Activity HIGH ｜ 1D
12-07  C +3.4k / P +1.9k ｜ Activity HIGH ｜ 4D
12-09  C +4.0k / P +1.6k ｜ Activity HIGH ｜ 6D
12-11  C +5.7k / P +2.7k ｜ Activity HIGH ｜ 8D

📆 12-04 Forward Structure
存量OI: C 241.5k / P 164.9k，今日变化ΔOI: C +17.5k / P +20.1k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 49.3%，净 delta 敞口 172k shares
Top ΔOI: C 145 +3,608 ｜ C 140 +2,308 ｜ P 135 +2,136
仓位参考: Max Pain 135 ｜ Call Wall 150（+8.1%）（OI 37.6k） ｜ Put Wall 140（+0.9%，弱）（OI 13.2k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 49.3%｜历史 Rank 39%（近端代理）｜IV/RV 1.26×（近似）｜净 delta 敞口 正 171,793 股

📆 12-07 Forward Structure
存量OI: C 21.8k / P 11.4k，今日变化ΔOI: C +3.4k / P +1.9k，平值价格ATM: C $2.41 / P $2.82 ｜ ATM IV 45.1%，净 delta 敞口 82k shares
Top ΔOI: C 135 +917 ｜ C 140 +477
仓位参考: Max Pain 133 ｜ Call Wall 145（+4.5%）（OI 5.0k） ｜ Put Wall 125（-9.9%，弱）（OI 1.9k）
量化解读： 存量 Call 重｜ATM IV 45.1%｜历史 Rank 39%（近端代理）｜IV/RV 1.15×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 81,637 股

📆 12-09 Forward Structure
存量OI: C 11.8k / P 7.1k，今日变化ΔOI: C +4.0k / P +1.6k，平值价格ATM: C $3.59 / P $3.85 ｜ ATM IV 51.8%，净 delta 敞口 127k shares
Top ΔOI: C 140 +950 ｜ C 135 +949 ｜ C 142 +494
仓位参考: Max Pain 135 ｜ Call Wall 140（+0.9%，弱）（OI 1.7k） ｜ Put Wall 135（-2.7%，弱）（OI 0.4k）
量化解读： 存量 Call 重｜ATM IV 51.8%｜历史 Rank 39%（近端代理）｜IV/RV 1.32×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 126,836 股

📆 12-11 Forward Structure
存量OI: C 86.7k / P 75.9k，今日变化ΔOI: C +5.7k / P +2.7k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 50.0%，净 delta 敞口 44k shares
Top ΔOI: C 145 +2,139 ｜ P 130 +583
仓位参考: Max Pain 133 ｜ Call Wall 145（+4.5%，弱）（OI 14.3k） ｜ Put Wall 130（-6.3%，弱）（OI 4.1k）
量化解读： 存量两侧均衡｜ATM IV 50.0%｜历史 Rank 39%（近端代理）｜IV/RV 1.28×（近似）｜净 delta 敞口 正 43,735 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-03/SPCX_evening.json