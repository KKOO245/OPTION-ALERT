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
🔴 **事件差分**: 12-18（2D）ATM IV 141.4% vs 12-24 109.8%（差 +31.5pp），覆盖 零售销售 MoM、新屋开工、建筑许可 Prel
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🔴 **Gamma Regime 切换**: NEGATIVE → POSITIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）
🟡 **近现价集中开仓**: 12-24 95C ΔOI +1,011（距现价 +3.2%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SNDK---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SNDK: 今开 86.75 → 收盘 92.01（+6.1%） ｜ 今日高 92.57 ｜ 低 86.90 ｜ 昨收 82.25 → 收盘 92.01（+11.9%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-23，窗口结束前不做对错判定）

Options: P/C成交量 0.72 | OI比 0.73 | ATM IV 141.4% | Skew 4.6pp | Term 0.70 | ExpMove ±8.5%（近端） | Rank 86%
量化视角： IV 历史高位（Rank 86%，期权偏贵）｜期限结构倒挂（Term 0.70，近月 IV 高于远月）｜保护溢价中性（Skew 4.6pp）｜存量 Call 偏重（OI比 0.73）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.72×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.73×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-18（2D）±8.5% ｜ 12-24（8D）±12.8% ｜ 12-31（15D）±16.1% ｜ 01-08（23D）±19.9%
   ⇒ IV–VIX Spread: +117.6pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 12,067,906 | GEX Change vs 上次快照 10,213,190 | Flip: Primary Flip: 88.92（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 874 / LOW 649 / INVALID 577
结构观察区: Primary Flip 88.92（全链重定价，覆盖 100%）
最近结构参考: Flip 89（现价高于该位 3.5%）
量化视角： 正 Gamma（1207万，无历史分位）｜正 Gamma 增强（+1021万）｜现价位于 Flip 上方 3.47%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 90（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 89（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 80.0P — Vol 1,126 | 最新价 $5.65 | OI 1762→4430 (ΔOI +2668张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2668张（+151.4% vs前日OI），连续性待观察（方向未知）
12-18 91.25C — Vol 970 | 最新价 $1.14 | OI 1632→4107 (ΔOI +2475张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2475张（+151.7% vs前日OI），连续性待观察（方向未知）
12-18 115.0C — Vol 419 | 最新价 $0.07 | OI 6629→9080 (ΔOI +2451张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2451张（+37.0% vs前日OI），连续性待观察（方向未知）
12-18 120.0C — Vol 990 | 最新价 $0.05 | OI 5127→7468 (ΔOI +2341张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2341张（+45.7% vs前日OI），连续性待观察（方向未知）
12-18 105.0C — Vol 1,460 | 最新价 $0.15 | OI 10386→12488 (ΔOI +2102张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2102张（+20.2% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 12,037 张（Put 2,668 / Call 9,369），跨 2 个期限｜有实质成本保护 1 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-18  C +2.2k / P -17.5k ｜ Activity HIGH ｜ 2D
12-24  C +5.4k / P +0.1k ｜ Activity HIGH ｜ 8D
12-31  C +1.1k / P +1.6k ｜ Activity MEDIUM △ ｜ 15D
01-08  C +0.6k / P +0.7k ｜ Activity HIGH ｜ 23D

📆 12-18 Forward Structure
存量OI: C 653.8k / P 478.8k，今日变化ΔOI: C +2.2k / P -17.5k，平值价格ATM: C $3.70 / P $4.10 ｜ ATM IV 141.4%，净 delta 敞口 2.1M shares
Top ΔOI: P 125 -4,511 ｜ P 118 -2,996 ｜ P 123 -2,469
仓位参考: Max Pain 90 ｜ Call Wall 100（+8.7%，弱）（OI 16.5k） ｜ Put Wall 87.5（-4.9%，弱）（OI 18.1k）
量化解读： 存量 Call 重｜ATM IV 141.4%｜历史 Rank 86%（近端代理）｜IV/RV 1.33×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 2,068,840 股

📆 12-24 Forward Structure
存量OI: C 62.7k / P 39.9k，今日变化ΔOI: C +5.4k / P +0.1k，平值价格ATM: C $6.20 / P $5.60 ｜ ATM IV 109.8%，净 delta 敞口 329k shares
Top ΔOI: C 95 +1,011 ｜ C 90 +755 ｜ C 100 +568
仓位参考: Max Pain 91 ｜ Call Wall 95（+3.2%，弱）（OI 3.1k） ｜ Put Wall 87.5（-4.9%，弱）（OI 1.8k）
量化解读： 存量 Call 重｜ATM IV 109.8%｜历史 Rank 86%（近端代理）｜IV/RV 1.03×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 328,854 股

12-31（MEDIUM △）Top ΔOI: 75P +1,659 ｜ 90C +837
12-31（MEDIUM △）仓位参考: Max Pain 90 ｜ Call Wall 100（+8.7%，弱）（OI 3.6k） ｜ Put Wall 85（-7.6%，弱）（OI 1.4k）

📆 01-08 Forward Structure
存量OI: C 15.6k / P 9.6k，今日变化ΔOI: C +0.6k / P +0.7k，平值价格ATM: C $10.40 / P $7.90 ｜ ATM IV 99.6%，净 delta 敞口 19k shares
Top ΔOI: P 80 +458 ｜ C 90 +365 ｜ C 100 +216
仓位参考: Max Pain 90 ｜ Call Wall 100（+8.7%，弱）（OI 3.2k） ｜ Put Wall 85（-7.6%，弱）（OI 1.6k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 99.6%｜历史 Rank 86%（近端代理）｜IV/RV 0.94×（近似）｜净 delta 敞口 正 18,866 股

📅 事件差分（观察，非因果）: 12-18（2D）ATM IV 141.4% vs 12-24 109.8%（差 +31.5pp）——覆盖 零售销售 MoM、新屋开工、建筑许可 Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-16/SNDK_evening.json