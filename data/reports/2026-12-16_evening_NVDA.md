# 期权晚报 2026-12-16（快照 16:40 ET）

📊 市场环境

SPY $696.15 ｜ QQQ $638.94
VIX 23.77 ↓6.4%（5D +14.7%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 22.6（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-16 21:40） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-16 08:30　【高】零售销售 MoM　预测 0 ｜ 实际 0 ｜ 前值 0.3　✅ 今日已公布
- 周四 12-17 08:30　【高】新屋开工　预测 1.254 ｜ 实际 待公布 ｜ 前值 1.309
- 周四 12-17 08:30　【高】建筑许可 Prel　预测 1.31 ｜ 实际 待公布 ｜ 前值 1.295

🔍 重点速览
🔴 **事件差分**: 12-18（2D）ATM IV 123.9% vs 12-21 66.2%（差 +57.7pp），覆盖 零售销售 MoM、新屋开工、建筑许可 Prel
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🔴 **Gamma Regime 切换**: NEGATIVE → POSITIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）
🟡 **近现价集中开仓**: 12-21 120C ΔOI +1,682（距现价 -2.7%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## NVDA---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
NVDA: 今开 123.14 → 收盘 123.28（+0.1%） ｜ 今日高 124.44 ｜ 低 118.25 ｜ 昨收 119.22 → 收盘 123.28（+3.4%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.73 | OI比 0.59 | ATM IV 54.5% | Skew 6.3pp | Term 1.14 | ExpMove ±0.0%（近端） | Rank 75%
量化视角： IV 历史高位（Rank 75%，期权偏贵）｜期限结构正常（Term 1.14）｜保护溢价显著（Skew 6.3pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.59）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.73×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.59×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-18（2D）±0.0% ｜ 12-21（5D）±6.2% ｜ 12-23（7D）±7.6% ｜ 12-24（8D）±0.0%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) -470,188 | GEX Change vs 上次快照 35,174,494 | Flip: Primary Flip: 123.30（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 94%（带内） ｜ IV 有效性: VALID 1177 / LOW 295 / INVALID 1612
结构观察区: Primary Flip 123.30（全链重定价，覆盖 94%）
最近结构参考: Flip 123（现价低于该位 0.0%）
量化视角： 负 Gamma（47万，无历史分位）｜负 Gamma 缓解（+3517万）｜现价位于 Flip 下方 0.01%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 123（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 123（全链重定价，覆盖 94%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 140.0C — Vol 22,670 | 最新价 $0.11 | OI 33393→44989 (ΔOI +11596张) | ΔOI/Volume 51.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增11596张（+34.7% vs前日OI），连续性待观察（方向未知）
12-18 141.0C — Vol 2,381 | 最新价 $0.10 | OI 4101→12990 (ΔOI +8889张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8889张（+216.8% vs前日OI），连续性待观察（方向未知）
12-18 120.0P — Vol 42,116 | 最新价 $3.73 | OI 76049→83798 (ΔOI +7749张) | ΔOI/Volume 18.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7749张（+10.2% vs前日OI），连续性待观察（方向未知）
量化视角： 3 个事件合计 ΔOI ≈ 28,234 张（Put 7,749 / Call 20,485），跨 1 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $3M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-18  C +40.0k / P -30.0k ｜ Activity MEDIUM △ ｜ 2D
12-21  C +14.6k / P +8.0k ｜ Activity HIGH ｜ 5D
12-23  C +4.7k / P +4.0k ｜ Activity HIGH ｜ 7D
12-24  C +19.5k / P +12.6k ｜ Activity HIGH ｜ 8D

📆 12-18 Forward Structure
存量OI: C 2310.0k / P 1503.4k，今日变化ΔOI: C +40.0k / P -30.0k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 123.9%，净 delta 敞口 6.3M shares
Top ΔOI: C 135 +14,257 ｜ P 160 -9,565 ｜ P 165 -9,042
仓位参考: Max Pain 135 ｜ Call Wall 130（+5.5%，弱）（OI 69.6k） ｜ Put Wall 120（-2.7%，弱）（OI 79.0k）
量化解读： 存量 Call 重｜ATM IV 123.9%｜历史 Rank 75%（近端代理）｜IV/RV 2.51×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 6,316,652 股

📆 12-21 Forward Structure
存量OI: C 52.9k / P 24.8k，今日变化ΔOI: C +14.6k / P +8.0k，平值价格ATM: C $4.00 / P $3.70 ｜ ATM IV 66.2%，净 delta 敞口 443k shares
Top ΔOI: P 110 +1,934 ｜ C 120 +1,682 ｜ C 125 +1,577
仓位参考: Max Pain 124 ｜ Call Wall 125（+1.4%，弱）（OI 4.1k） ｜ Put Wall 120（-2.7%，弱）（OI 3.1k）
量化解读： 存量 Call 重｜ATM IV 66.2%｜历史 Rank 75%（近端代理）｜IV/RV 1.34×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 443,351 股

📆 12-23 Forward Structure
存量OI: C 30.2k / P 14.6k，今日变化ΔOI: C +4.7k / P +4.0k，平值价格ATM: C $4.97 / P $4.45 ｜ ATM IV 70.1%，净 delta 敞口 73k shares
Top ΔOI: C 128 -1,154 ｜ C 122 +793
仓位参考: Max Pain 125 ｜ Call Wall 128（+3.8%，弱）（OI 2.4k） ｜ Put Wall 120（-2.7%，弱）（OI 0.8k）
量化解读： 存量 Call 重｜ATM IV 70.1%｜历史 Rank 75%（近端代理）｜IV/RV 1.42×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 73,269 股

📆 12-24 Forward Structure
存量OI: C 265.6k / P 118.6k，今日变化ΔOI: C +19.5k / P +12.6k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 75.9%，净 delta 敞口 1.1M shares
Top ΔOI: C 125 +4,460 ｜ C 120 +3,828
仓位参考: Max Pain 130 ｜ Call Wall 130（+5.5%，弱）（OI 17.6k） ｜ Put Wall 120（-2.7%，弱）（OI 8.6k）
量化解读： 存量 Call 重｜ATM IV 75.9%｜历史 Rank 75%（近端代理）｜IV/RV 1.54×（近似）｜净 delta 敞口 正 1,062,559 股

📅 事件差分（观察，非因果）: 12-18（2D）ATM IV 123.9% vs 12-21 66.2%（差 +57.7pp）——覆盖 零售销售 MoM、新屋开工、建筑许可 Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-16/NVDA_evening.json