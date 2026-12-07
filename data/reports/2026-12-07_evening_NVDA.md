# 期权晚报 2026-12-07（快照 16:40 ET）

📊 市场环境

SPY $721.14 ｜ QQQ $644.16
VIX 23.26 ↑7.3%（5D +5.9%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 32.0（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据来源：全部更新自 2026-12-07

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-09 10:00　【高】成屋销售　预测 3.65 ｜ 实际 待公布 ｜ 前值 3.75
- 周三 12-09 14:00　【高】美联储利率决议　预测 4.25 ｜ 实际 待公布
- 周四 12-10 08:30　【高】Core Inflation Rate MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周四 12-10 08:30　【高】Core Inflation Rate YoY　预测 2.9 ｜ 实际 待公布 ｜ 前值 2.6
- 周四 12-10 08:30　【高】Inflation Rate MoM　预测 -0.1 ｜ 实际 待公布 ｜ 前值 0.4
- 周四 12-10 08:30　【高】Inflation Rate YoY　预测 3.7 ｜ 实际 待公布 ｜ 前值 3.7

🔍 重点速览
🟡 **近现价集中开仓**: 12-09 130P ΔOI +4,394（距现价 -0.7%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## NVDA

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
NVDA: 今开 129.60 → 收盘 130.87（+1.0%） ｜ 今日高 132.46 ｜ 低 126.54 ｜ 昨收 138.81 → 收盘 130.87（-5.7%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-14，窗口结束前不做对错判定）

Options: P/C成交量 0.84 | OI比 0.44 | ATM IV 65.5% | Skew -3.4pp | Term 1.29 | ExpMove ±5.7%（近端） | Rank 85%
量化视角： IV 历史高位（Rank 85%，期权偏贵）｜期限结构正常偏陡（Term 1.29）｜Put 保护异常便宜（Skew -3.4pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.44）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.84×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.44×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-09（2D）±5.7% ｜ 12-11（4D）±0.0% ｜ 12-14（7D）±9.2% ｜ 12-16（9D）±10.4%
   ⇒ IV–VIX Spread: +42.3pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -113,769,651 | GEX Change vs 上次快照 5,393,630 | Flip: Primary Flip: 137.69（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 95%（带内） ｜ IV 有效性: VALID 1155 / LOW 267 / INVALID 1624
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 137.69（全链重定价，覆盖 95%）
最近结构参考: Flip 138（现价低于该位 5.0%）
量化视角： 负 Gamma（1.14亿，无历史分位）｜负 Gamma 缓解（+539万）｜现价位于 Flip 下方 4.95%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 141（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 138（全链重定价，覆盖 95%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 148.0C — Vol 2,839 | 最新价 $0.77 | OI 964→25446 (ΔOI +24482张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增24482张（+2539.6% vs前日OI），连续性待观察（方向未知）
12-11 141.0C — Vol 4,114 | 最新价 $1.76 | OI 319→24663 (ΔOI +24344张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增24344张（+7631.4% vs前日OI），连续性待观察（方向未知）
12-11 142.0C — Vol 2,934 | 最新价 $1.56 | OI 251→21428 (ΔOI +21177张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增21177张（+8437.0% vs前日OI），连续性待观察（方向未知）
量化视角： 3 个事件合计 ΔOI ≈ 70,003 张（Put 0 / Call 70,003），跨 1 个期限——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-09  C +22.6k / P +29.2k ｜ Activity HIGH ｜ 2D
12-11  C +203.6k / P +98.9k ｜ Activity HIGH ｜ 4D
12-14  C +9.7k / P +4.1k ｜ Activity HIGH ｜ 7D
12-16  C +2.3k / P +2.0k ｜ Activity HIGH ｜ 9D

📆 12-09 Forward Structure
存量OI: C 77.3k / P 58.9k，今日变化ΔOI: C +22.6k / P +29.2k，平值价格ATM: C $3.64 / P $3.75 ｜ ATM IV 95.8%，净 delta 敞口 -785k shares
Top ΔOI: C 145 +6,352 ｜ P 130 +4,394 ｜ P 133 +4,347
仓位参考: Max Pain 145 ｜ Call Wall 140（+7.0%，弱）（OI 3.4k） ｜ Put Wall 130（-0.7%，弱）（OI 6.6k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 95.8%｜历史 Rank 85%（近端代理）｜IV/RV 0.77×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 784,658 股

📆 12-11 Forward Structure
存量OI: C 435.5k / P 274.6k，今日变化ΔOI: C +203.6k / P +98.9k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 103.8%，净 delta 敞口 1.5M shares
Top ΔOI: C 148 +24,482 ｜ C 141 +24,344 ｜ C 142 +21,177
仓位参考: Max Pain 141 ｜ Call Wall 141（+7.7%，弱）（OI 24.7k） ｜ Put Wall 130（-0.7%，弱）（OI 10.0k）
量化解读： 存量 Call 重｜ATM IV 103.8%｜历史 Rank 85%（近端代理）｜IV/RV 0.84×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 1,531,715 股

📆 12-14 Forward Structure
存量OI: C 31.3k / P 13.8k，今日变化ΔOI: C +9.7k / P +4.1k，平值价格ATM: C $5.99 / P $6.02 ｜ ATM IV 82.8%，净 delta 敞口 -4k shares
Top ΔOI: C 147 +2,347 ｜ C 150 +2,146 ｜ C 141 +836
仓位参考: Max Pain 145 ｜ Put Wall 130（-0.7%，弱）（OI 1.8k）
量化解读： 存量 Call 重｜ATM IV 82.8%｜历史 Rank 85%（近端代理）｜IV/RV 0.67×（近似）｜净 delta 敞口 负 4,160 股

📆 12-16 Forward Structure
存量OI: C 15.9k / P 5.0k，今日变化ΔOI: C +2.3k / P +2.0k，平值价格ATM: C $6.77 / P $6.81 ｜ ATM IV 83.0%，净 delta 敞口 -8k shares
Top ΔOI: P 110 +783 ｜ C 150 +422 ｜ C 138 +301
仓位参考: Max Pain 145 ｜ Put Wall 130（-0.7%，弱）（OI 0.5k）
量化解读： 存量 Call 重｜ATM IV 83.0%｜历史 Rank 85%（近端代理）｜IV/RV 0.67×（近似）｜净 delta 敞口 负 7,721 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime RANGE | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 3 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-07/NVDA_evening.json