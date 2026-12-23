# 期权晚报 2026-12-23（快照 16:40 ET）

📊 市场环境

SPY $734.44 ｜ QQQ $677.26
VIX 15.68 ↓7.8%（5D -38.3%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 48.7（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-23 21:40） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-23 08:30　【高】Personal Spending MoM　预测 0.3 ｜ 实际 0.4 ｜ 前值 0.2　✅ 今日已公布
- 周三 12-23 08:30　【高】PCE 物价 Price Index MoM　预测 0.2 ｜ 实际 0.2 ｜ 前值 0.3　✅ 今日已公布
- 周三 12-23 08:30　【高】Personal Income MoM　预测 0.3 ｜ 实际 0.3 ｜ 前值 0.8　✅ 今日已公布
- 周三 12-23 08:30　【高】GDP 增速 Rate QoQ Final　预测 4.3 ｜ 实际 4.3 ｜ 前值 2.2　✅ 今日已公布
- 周三 12-23 08:30　【高】耐用品订单 Orders MoM　预测 -0.6 ｜ 实际 -1.6 ｜ 前值 0.2　✅ 今日已公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-24 215C ΔOI +1,283（距现价 +3.4%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## PLTR---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
PLTR: 今开 205.29 → 收盘 207.83（+1.2%） ｜ 今日高 208.53 ｜ 低 203.33 ｜ 昨收 205.75 → 收盘 207.83（+1.0%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.33 | OI比 0.39 | ATM IV 37.5% | Skew 2.3pp | Term 1.08 | ExpMove ±1.5%（近端） | Rank 60%
量化视角： IV 中性（Rank 60%）｜期限结构正常（Term 1.08）｜保护溢价中性（Skew 2.3pp）｜存量 Call 偏重（OI比 0.39）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.33×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.39×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-24（1D）±1.5% ｜ 12-31（8D）±4.2% ｜ 01-08（16D）±6.6% ｜ 01-15（23D）±8.2%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 105,650,658 | GEX Change vs 上次快照 1,283,994 | Flip: Primary Flip: 185.00（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 92%（带内） ｜ IV 有效性: VALID 360 / LOW 136 / INVALID 164
结构观察区: Primary Flip 185.00（全链重定价，覆盖 92%）
Call Wall 200（弱结构｜现价高于该位 3.9%）
最近结构参考: Call Wall 200（现价高于该位 3.9%）
量化视角： 正 Gamma（1.06亿，无历史分位）｜正 Gamma 增强（+128万）｜现价位于 Flip 上方 12.34%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 190（MaxPain，仅结算参考） / 200（Call Wall，弱结构）。
• Gamma 区域：切换参考 185（全链重定价，覆盖 92%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-24 217.5C — Vol 1,580 | 最新价 $0.13 | OI 932→9346 (ΔOI +8414张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8414张（+902.8% vs前日OI），连续性待观察（方向未知）
12-24 220.0C — Vol 3,312 | 最新价 $0.05 | OI 2047→10385 (ΔOI +8338张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8338张（+407.3% vs前日OI），连续性待观察（方向未知）
01-15 200.0P — Vol 5,004 | 最新价 $6.51 | OI 4345→7689 (ΔOI +3344张) | ΔOI/Volume 66.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3344张（+77.0% vs前日OI），连续性待观察（方向未知）
12-24 215.0C — Vol 7,745 | 最新价 $0.26 | OI 2370→4762 (ΔOI +2392张) | ΔOI/Volume 30.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2392张（+100.9% vs前日OI），连续性待观察（方向未知）
12-24 210.0C — Vol 10,198 | 最新价 $1.04 | OI 3998→6197 (ΔOI +2199张) | ΔOI/Volume 21.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2199张（+55.0% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 24,687 张（Put 3,344 / Call 21,343），跨 2 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $2M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +2.5k / P +2.7k ｜ Activity HIGH ｜ 1D
12-31  C +2.0k / P +2.8k ｜ Activity HIGH ｜ 8D
01-08  C +0.9k / P +1.1k ｜ Activity HIGH ｜ 16D
01-15  C +0.2k / P +4.8k ｜ Activity HIGH ｜ 23D

📆 12-24 Forward Structure
存量OI: C 118.3k / P 46.7k，今日变化ΔOI: C +2.5k / P +2.7k，平值价格ATM: C $1.76 / P $1.30 ｜ ATM IV 37.5%，净 delta 敞口 -72k shares
Top ΔOI: C 220 +1,864 ｜ P 195 +1,327 ｜ C 215 +1,283
仓位参考: Max Pain 190 ｜ Call Wall 200（-3.8%，弱）（OI 18.3k） ｜ Put Wall 195（-6.2%，弱）（OI 3.6k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 37.5%｜历史 Rank 60%（近端代理）｜IV/RV 0.76×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 72,075 股

📆 12-31 Forward Structure
存量OI: C 31.5k / P 27.8k，今日变化ΔOI: C +2.0k / P +2.8k，平值价格ATM: C $4.68 / P $4.14 ｜ ATM IV 35.8%，净 delta 敞口 35k shares
Top ΔOI: P 190 +728 ｜ C 205 +423
仓位参考: Max Pain 190 ｜ Call Wall 210（+1.0%，弱）（OI 3.6k） ｜ Put Wall 190（-8.6%，弱）（OI 1.8k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 35.8%｜历史 Rank 60%（近端代理）｜IV/RV 0.72×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 35,225 股

📆 01-08 Forward Structure
存量OI: C 17.9k / P 12.6k，今日变化ΔOI: C +0.9k / P +1.1k，平值价格ATM: C $7.00 / P $6.75 ｜ ATM IV 38.6%，净 delta 敞口 18k shares
Top ΔOI: C 205 +289 ｜ P 205 +262 ｜ P 195 +187
仓位参考: Max Pain 180 ｜ Call Wall 220（+5.9%，弱）（OI 1.8k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 38.6%｜历史 Rank 60%（近端代理）｜IV/RV 0.78×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 18,304 股

📆 01-15 Forward Structure
存量OI: C 351.3k / P 426.0k，今日变化ΔOI: C +0.2k / P +4.8k，平值价格ATM: C $8.60 / P $8.50 ｜ ATM IV 41.0%，净 delta 敞口 -325k shares
Top ΔOI: C 240 +1,530 ｜ P 200 +868
仓位参考: Max Pain 140 ｜ Call Wall 200（-3.8%，弱）（OI 25.6k）
量化解读： 存量 Put 重｜ATM IV 41.0%｜历史 Rank 60%（近端代理）｜IV/RV 0.83×（近似）｜净 delta 敞口 负 324,889 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-23/PLTR_evening.json