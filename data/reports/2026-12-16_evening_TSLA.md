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
🔴 **事件差分**: 12-18（2D）ATM IV 62.7% vs 12-21 46.9%（差 +15.8pp），覆盖 零售销售 MoM、新屋开工、建筑许可 Prel
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）


## TSLA---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
TSLA: 今开 375.69 → 收盘 363.56（-3.2%） ｜ 今日高 371.61 ｜ 低 358.95 ｜ 昨收 366.18 → 收盘 363.56（-0.7%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.79 | OI比 0.60 | ATM IV 38.1% | Skew 3.6pp | Term 1.26 | ExpMove ±3.8%（近端） | Rank 9%
量化视角： IV 历史低位（Rank 9%，期权偏便宜）｜期限结构正常偏陡（Term 1.26）｜保护溢价中性（Skew 3.6pp）｜存量 Call 偏重（OI比 0.60）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.79×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.60×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-18（2D）±3.8% ｜ 12-21（5D）±4.5% ｜ 12-23（7D）±6.3% ｜ 12-24（8D）±6.1%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 47,311,574 | GEX Change vs 上次快照 -39,425,950 | Flip: Primary Flip: 353.50（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 91%（带内） ｜ IV 有效性: VALID 1214 / LOW 395 / INVALID 1515
结构观察区: Primary Flip 353.50（全链重定价，覆盖 91%）
最近结构参考: Flip 353（现价高于该位 2.8%）
量化视角： 正 Gamma（4731万，无历史分位）｜正 Gamma 减弱（3943万）｜现价位于 Flip 上方 2.85%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 368（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 353（全链重定价，覆盖 91%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 150.0P — Vol 15,730（Yahoo补） | 最新价 $0.01 | OI 11114→25668 (ΔOI +14554张) | ΔOI/Volume 92.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增14554张（+130.9% vs前日OI），连续性待观察（方向未知）
12-24 380.0C — Vol 1,925 | 最新价 $5.90 | OI 1943→11362 (ΔOI +9419张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9419张（+484.8% vs前日OI），连续性待观察（方向未知）
01-15 400.0C — Vol 8,129 | 最新价 $7.85 | OI 27758→34720 (ΔOI +6962张) | ΔOI/Volume 85.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6962张（+25.1% vs前日OI），连续性待观察（方向未知）
12-24 100.0P — Vol 4,700（Yahoo补） | 最新价 $0.01 | OI 504→5204 (ΔOI +4700张) | ΔOI/Volume 100.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4700张（+932.5% vs前日OI），连续性待观察（方向未知）
量化视角： 4 个事件合计 ΔOI ≈ 35,635 张（Put 19,254 / Call 16,381），跨 3 个期限｜远端彩票/名义（2 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-18  C +5.2k / P +12.3k ｜ Activity MEDIUM △ ｜ 2D
12-21  C +3.5k / P +2.3k ｜ Activity HIGH ｜ 5D
12-23  C +1.4k / P +2.3k ｜ Activity HIGH ｜ 7D
12-24  C +4.2k / P +6.2k ｜ Activity HIGH ｜ 8D

📆 12-18 Forward Structure
存量OI: C 589.8k / P 542.2k，今日变化ΔOI: C +5.2k / P +12.3k，平值价格ATM: C $7.50 / P $6.17 ｜ ATM IV 62.7%，净 delta 敞口 -262k shares
Top ΔOI: P 337 +2,650 ｜ P 330 +1,761 ｜ C 400 +1,413
仓位参考: Max Pain 352 ｜ Call Wall 360（-1.0%，弱）（OI 14.1k） ｜ Put Wall 350（-3.7%，弱）（OI 16.4k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 62.7%｜历史 Rank 9%（近端代理）｜IV/RV 1.21×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 262,049 股

📆 12-21 Forward Structure
存量OI: C 11.6k / P 7.8k，今日变化ΔOI: C +3.5k / P +2.3k，平值价格ATM: C $8.99 / P $7.55 ｜ ATM IV 46.9%，净 delta 敞口 21k shares
Top ΔOI: C 400 +1,050 ｜ P 355 +345
仓位参考: Max Pain 362 ｜ Call Wall 390（+7.3%，弱）（OI 0.7k） ｜ Put Wall 360（-1.0%，弱）（OI 0.8k）
量化解读： 存量 Call 重｜ATM IV 46.9%｜历史 Rank 9%（近端代理）｜IV/RV 0.90×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 20,570 股

📆 12-23 Forward Structure
存量OI: C 5.8k / P 5.6k，今日变化ΔOI: C +1.4k / P +2.3k，平值价格ATM: C $13.50 / P $9.50 ｜ ATM IV 49.1%，净 delta 敞口 -4k shares
仓位参考: Max Pain 365 ｜ Call Wall 390（+7.3%，弱）（OI 0.6k） ｜ Put Wall 365（+0.4%，弱）（OI 0.6k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 49.1%｜历史 Rank 9%（近端代理）｜IV/RV 0.95×（近似）｜净 delta 敞口 负 4,020 股

📆 12-24 Forward Structure
存量OI: C 69.2k / P 66.6k，今日变化ΔOI: C +4.2k / P +6.2k，平值价格ATM: C $12.15 / P $9.90 ｜ ATM IV 51.0%，净 delta 敞口 62k shares
Top ΔOI: C 400 +1,103
仓位参考: Max Pain 370 ｜ Call Wall 380（+4.5%）（OI 11.8k） ｜ Put Wall 370（+1.8%，弱）（OI 3.3k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 51.0%｜历史 Rank 9%（近端代理）｜IV/RV 0.98×（近似）｜净 delta 敞口 正 62,193 股

📅 事件差分（观察，非因果）: 12-18（2D）ATM IV 62.7% vs 12-21 46.9%（差 +15.8pp）——覆盖 零售销售 MoM、新屋开工、建筑许可 Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-16/TSLA_evening.json