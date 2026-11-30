# 期权晚报 2026-11-30（快照 16:40 ET）

📊 市场环境

SPY $732.92 ｜ QQQ $658.15
VIX 21.96 ↓7.8%（5D -17.5%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 29.1（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据来源：全部更新自 2026-11-30

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周二 12-01 10:00　【高】ISM 制造业 PMI　预测 55 ｜ 实际 待公布 ｜ 前值 55.5
- 周二 12-01 10:00　【高】职位空缺(JOLTS) Job Openings　预测 7.45 ｜ 实际 待公布 ｜ 前值 7.523
- 周四 12-03 10:00　【高】ISM 非制造业 PMI　预测 54.5 ｜ 实际 待公布 ｜ 前值 54.5
- 周五 12-04 08:30　【高】Non Farm Payrolls　预测 90 ｜ 实际 待公布 ｜ 前值 165
- 周五 12-04 08:30　【高】失业率　预测 4.1 ｜ 实际 待公布 ｜ 前值 4.1
- 周五 12-04 10:00　【高】密歇根消费者信心 Consumer Sentiment Prel　预测 53 ｜ 实际 待公布 ｜ 前值 51

🔍 重点速览
🟡 **近现价集中开仓**: 12-04 172C ΔOI +8,348（距现价 +2.4%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## PLTR

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
PLTR: 今开 173.38 → 收盘 168.39（-2.9%） ｜ 今日高 174.17 ｜ 低 168.30 ｜ 昨收 172.17 → 收盘 168.39（-2.2%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.57 | OI比 0.65 | ATM IV 65.0% | Skew 7.0pp | Term 0.77 | ExpMove ±5.5%（近端） | Rank 74%
量化视角： IV 中性（Rank 74%）｜期限结构倒挂（Term 0.77，近月 IV 高于远月）｜保护溢价显著（Skew 7.0pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.65）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.57×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.65×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-04（4D）±5.5% ｜ 12-11（11D）±8.5% ｜ 12-18（18D）±9.8% ｜ 12-24（24D）±10.9%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 37,701,504 | GEX Change vs 上次快照 -5,052,682 | Flip: Primary Flip: 157.04（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 459 / LOW 151 / INVALID 212
结构观察区: Primary Flip 157.04（全链重定价，覆盖 100%）
Call Wall 170（弱结构｜现价低于该位 0.9%）
最近结构参考: Call Wall 170（现价低于该位 0.9%）
量化视角： 正 Gamma（3770万，无历史分位）｜正 Gamma 减弱（505万）｜现价位于 Flip 上方 7.22%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 160（MaxPain，仅结算参考）；上方 170（Call Wall，弱结构）。
• Gamma 区域：切换参考 157（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-04 172.5C — Vol 2,814 | 最新价 $2.75 | OI 918→9266 (ΔOI +8348张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8348张（+909.4% vs前日OI），连续性待观察（方向未知）
12-04 170.0C — Vol 5,028 | 最新价 $3.79 | OI 9299→16333 (ΔOI +7034张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7034张（+75.6% vs前日OI），连续性待观察（方向未知）
12-04 177.5C — Vol 2,865 | 最新价 $1.32 | OI 783→6412 (ΔOI +5629张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5629张（+718.9% vs前日OI），连续性待观察（方向未知）
12-04 175.0C — Vol 10,015 | 最新价 $1.93 | OI 9441→14694 (ΔOI +5253张) | ΔOI/Volume 52.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5253张（+55.6% vs前日OI），连续性待观察（方向未知）
12-04 180.0C — Vol 5,848 | 最新价 $0.84 | OI 7224→9394 (ΔOI +2170张) | ΔOI/Volume 37.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2170张（+30.0% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 28,434 张（Put 0 / Call 28,434），跨 1 个期限——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-04  C +33.4k / P +8.9k ｜ Activity HIGH ｜ 4D
12-11  C +4.3k / P +3.2k ｜ Activity HIGH ｜ 11D
12-18  C +1.8k / P +1.5k ｜ Activity MEDIUM △ ｜ 18D
12-24  C +0.6k / P +0.1k ｜ Activity HIGH ｜ 24D

📆 12-04 Forward Structure
存量OI: C 87.7k / P 56.9k，今日变化ΔOI: C +33.4k / P +8.9k，平值价格ATM: C $5.09 / P $4.10 ｜ ATM IV 65.0%，净 delta 敞口 827k shares
Top ΔOI: C 172 +8,348 ｜ C 170 +7,034 ｜ C 177 +5,629
仓位参考: Max Pain 160 ｜ Call Wall 170（+1.0%，弱）（OI 16.3k） ｜ Put Wall 155（-8.0%，弱）（OI 4.2k）
量化解读： 存量 Call 重｜ATM IV 65.0%｜历史 Rank 74%（近端代理）｜IV/RV 1.10×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 827,365 股

📆 12-11 Forward Structure
存量OI: C 18.2k / P 19.5k，今日变化ΔOI: C +4.3k / P +3.2k，平值价格ATM: C $8.30 / P $5.95 ｜ ATM IV 56.2%，净 delta 敞口 -22k shares
Top ΔOI: P 170 +927 ｜ P 172 +721
仓位参考: Max Pain 165 ｜ Call Wall 185（+9.9%，弱）（OI 1.7k） ｜ Put Wall 170（+1.0%，弱）（OI 1.6k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 56.2%｜历史 Rank 74%（近端代理）｜IV/RV 0.95×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 21,561 股

12-18（MEDIUM △）Top ΔOI: 175C +724
12-18（MEDIUM △）仓位参考: Max Pain 140 ｜ Call Wall 185（+9.9%，弱）（OI 16.2k） ｜ Put Wall 160（-5.0%，弱）（OI 18.4k）

📆 12-24 Forward Structure
存量OI: C 8.0k / P 4.5k，今日变化ΔOI: C +0.6k / P +0.1k，平值价格ATM: C $9.00 / P $9.38 ｜ ATM IV 52.0%，净 delta 敞口 8k shares
仓位参考: Max Pain 160 ｜ Call Wall 180（+6.9%，弱）（OI 0.8k） ｜ Put Wall 155（-8.0%，弱）（OI 0.5k）
量化解读： 存量 Call 重｜ATM IV 52.0%｜历史 Rank 74%（近端代理）｜IV/RV 0.88×（近似）｜净 delta 敞口 正 7,905 股

📅 事件差分（观察，非因果）: 12-04（4D）ATM IV 65.0% vs 12-11 56.2%（差 +8.8pp）——覆盖 ISM 制造业 PMI、职位空缺(JOLTS) Job Openings 等
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-11-30/PLTR_evening.json