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
🔴 **事件差分**: 12-18（2D）ATM IV 129.9% vs 12-24 112.3%（差 +17.6pp），覆盖 零售销售 MoM、新屋开工、建筑许可 Prel
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-18 51C ΔOI +2,493（距现价 -4.9%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## MSTR---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
MSTR: 今开 58.39 → 收盘 53.63（-8.2%） ｜ 今日高 55.60 ｜ 低 51.66 ｜ 昨收 56.76 → 收盘 53.63（-5.5%）
Target 等待验证: 3D 收盘涨跌 <= -0.02（3D） — PENDING（评估日 ≈ 2026-12-21，窗口结束前不做对错判定）

Options: P/C成交量 0.43 | OI比 0.58 | ATM IV 129.9% | Skew 8.7pp | Term 0.82 | ExpMove ±7.7%（近端） | Rank 92%
量化视角： IV 历史高位（Rank 92%，期权偏贵）｜期限结构倒挂（Term 0.82，近月 IV 高于远月）｜保护溢价显著（Skew 8.7pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.58）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.43×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.58×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-18（2D）±7.7% ｜ 12-24（8D）±13.2% ｜ 12-31（15D）±17.4% ｜ 01-08（23D）±21.4%
   ⇒ IV–VIX Spread: +106.2pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -35,918,549 | GEX Change vs 上次快照 -4,604,457 | Flip: Primary Flip: 59.49（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 510 / LOW 233 / INVALID 321
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 59.49（全链重定价，覆盖 100%）
Put Wall 50（弱结构｜现价高于该位 7.3%）
最近结构参考: Put Wall 50（现价高于该位 7.3%）
量化视角： 负 Gamma（3592万，无历史分位）｜负 Gamma 加深（460万）｜现价位于 Flip 下方 9.85%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 50（Put Wall，弱结构）；上方 65（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 59（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 55.0P — Vol 4,780 | 最新价 $3.84 | OI 4789→7016 (ΔOI +2227张) | ΔOI/Volume 46.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2227张（+46.5% vs前日OI），连续性待观察（方向未知）
12-24 57.0P — Vol 4,641 | 最新价 $3.81 | OI 3108→5293 (ΔOI +2185张) | ΔOI/Volume 47.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2185张（+70.3% vs前日OI），连续性待观察（方向未知）
12-18 30.0P — Vol 159 | 最新价 $0.02 | OI 6230→8376 (ΔOI +2146张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2146张（+34.5% vs前日OI），连续性待观察（方向未知）
12-18 60.0P — Vol 4,962 | 最新价 $4.44 | OI 14535→16569 (ΔOI +2034张) | ΔOI/Volume 41.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2034张（+14.0% vs前日OI），连续性待观察（方向未知）
12-31 65.0C — Vol 334 | 最新价 $1.90 | OI 1463→3254 (ΔOI +1791张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1791张（+122.4% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 10,383 张（Put 8,592 / Call 1,791），跨 3 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $3M，买/卖方向不可观测）｜远端彩票/名义（2 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-18  C +15.7k / P -5.2k ｜ Activity MEDIUM △ ｜ 2D
12-24  C +6.7k / P +1.8k ｜ Activity HIGH ｜ 8D
12-31  C +1.1k / P -2.3k ｜ Activity MEDIUM △ ｜ 15D
01-08  C +0.5k / P +3.3k ｜ Activity HIGH ｜ 23D

📆 12-18 Forward Structure
存量OI: C 514.6k / P 295.9k，今日变化ΔOI: C +15.7k / P -5.2k，平值价格ATM: C $1.93 / P $2.21 ｜ ATM IV 129.9%，净 delta 敞口 1.0M shares
Top ΔOI: P 90 -3,802 ｜ C 51 +2,493
仓位参考: Max Pain 65 ｜ Put Wall 50（-6.8%，弱）（OI 15.6k）
量化解读： 存量 Call 重｜ATM IV 129.9%｜历史 Rank 92%（近端代理）｜IV/RV 1.39×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 1,040,333 股

📆 12-24 Forward Structure
存量OI: C 33.6k / P 65.6k，今日变化ΔOI: C +6.7k / P +1.8k，平值价格ATM: C $3.45 / P $3.65 ｜ ATM IV 112.3%，净 delta 敞口 379k shares
Top ΔOI: C 57 +4,288 ｜ P 57 -3,103
仓位参考: Max Pain 65 ｜ Call Wall 57（+6.3%，弱）（OI 4.3k） ｜ Put Wall 50（-6.8%，弱）（OI 9.0k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 112.3%｜历史 Rank 92%（近端代理）｜IV/RV 1.20×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 379,410 股

12-31（MEDIUM △）Top ΔOI: 50P -3,610 ｜ 55P -1,940
12-31（MEDIUM △）仓位参考: Max Pain 70 ｜ Put Wall 50（-6.8%）（OI 18.1k）

📆 01-08 Forward Structure
存量OI: C 15.3k / P 27.4k，今日变化ΔOI: C +0.5k / P +3.3k，平值价格ATM: C $5.15 / P $6.30 ｜ ATM IV 105.8%，净 delta 敞口 -64k shares
Top ΔOI: P 55 +987 ｜ P 45 +737 ｜ C 60 +441
仓位参考: Max Pain 65 ｜ Put Wall 50（-6.8%，弱）（OI 1.8k）
量化解读： 存量 Put 重｜ATM IV 105.8%｜历史 Rank 92%（近端代理）｜IV/RV 1.13×（近似）｜净 delta 敞口 负 64,147 股

📅 事件差分（观察，非因果）: 12-18（2D）ATM IV 129.9% vs 12-24 112.3%（差 +17.6pp）——覆盖 零售销售 MoM、新屋开工、建筑许可 Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 1（? put_buy_confirmation）
验证状态: N=125 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=125）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-16/MSTR_evening.json