# 期权晨报 2026-12-16（快照 09:08 ET）

📊 市场环境

SPY $697.02 ｜ QQQ $638.94
VIX 24.38 ↓4.0%（5D +17.6%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 22.6（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-16 14:08） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-16 08:30　【高】零售销售 MoM　预测 0 ｜ 实际 0 ｜ 前值 0.3　✅ 今日已公布
- 周四 12-17 08:30　【高】新屋开工　预测 1.254 ｜ 实际 待公布 ｜ 前值 1.309
- 周四 12-17 08:30　【高】建筑许可 Prel　预测 1.31 ｜ 实际 待公布 ｜ 前值 1.295

🔍 重点速览
🔴 **事件差分**: 12-18（2D）ATM IV 144.8% vs 12-24 111.8%（差 +33.0pp），覆盖 零售销售 MoM、新屋开工、建筑许可 Prel
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-31 85P ΔOI -634（距现价 -0.4%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SNDK---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SNDK  昨收 82.25 → 今开 86.75（+5.5%） | 较昨收变动（含盘初走势） ｜ 今日高 89.78 ｜ 低 82.11

Options: P/C成交量 0.79 | OI比 0.73 | ATM IV 144.8% | Skew 9.0pp | Term 0.67 | ExpMove ±9.9%（近端） | Rank 88%
量化视角： IV 历史高位（Rank 88%，期权偏贵）｜期限结构倒挂（Term 0.67，近月 IV 高于远月）｜保护溢价显著（Skew 9.0pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.73）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.79×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.73×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-18（2D）±9.9% ｜ 12-24（8D）±13.6% ｜ 12-31（15D）±17.1% ｜ 01-08（23D）±20.3%
   ⇒ IV–VIX Spread: +120.4pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) 1,854,716 | GEX Change vs 上次快照 26,881,481 | Flip: Primary Flip: 84.97（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 691 / LOW 648 / INVALID 761
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 84.97（全链重定价，覆盖 100%）
最近结构参考: Flip 85（现价高于该位 0.5%）
量化视角： 正 Gamma（185万，无历史分位）｜由负转正（+2688万）｜现价位于 Flip 上方 0.49%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 90（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 85（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 92.5C — Vol 4,796 | 最新价 $5.60 | OI 1262→5867 (ΔOI +4605张) | ΔOI/Volume 96.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4605张（+364.9% vs前日OI），连续性待观察（方向未知）
12-31 75.0P — Vol 2,218 | 最新价 $3.60 | OI 926→2585 (ΔOI +1659张) | ΔOI/Volume 74.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1659张（+179.2% vs前日OI），连续性待观察（方向未知）
12-18 85.0C — Vol 5,752 | 最新价 $2.90 | OI 4858→6507 (ΔOI +1649张) | ΔOI/Volume 28.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1649张（+33.9% vs前日OI），连续性待观察（方向未知）
01-15 85.0C — Vol 3,179 | 最新价 $8.50 | OI 9786→11065 (ΔOI +1279张) | ΔOI/Volume 40.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1279张（+13.1% vs前日OI），连续性待观察（方向未知）
01-15 90.0C — Vol 2,602 | 最新价 $6.60 | OI 7838→8891 (ΔOI +1053张) | ΔOI/Volume 40.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1053张（+13.4% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 10,245 张（Put 1,659 / Call 8,586），跨 3 个期限｜有实质成本保护 1 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-18  C +2.2k / P -17.5k ｜ Activity HIGH ｜ 2D
12-24  C +5.4k / P +0.1k ｜ Activity HIGH ｜ 8D
12-31  C +1.1k / P +1.6k ｜ Activity HIGH ｜ 15D
01-08  C +0.6k / P +0.7k ｜ Activity HIGH ｜ 23D

📆 12-18 Forward Structure
存量OI: C 653.8k / P 478.8k，今日变化ΔOI: C +2.2k / P -17.5k，平值价格ATM: C $2.90 / P $5.59 ｜ ATM IV 144.8%，净 delta 敞口 2.0M shares
Top ΔOI: P 125 -4,511 ｜ P 118 -2,996 ｜ P 123 -2,469
仓位参考: Max Pain 90 ｜ Call Wall 90（+5.4%，弱）（OI 10.5k） ｜ Put Wall 87.5（+2.5%，弱）（OI 18.1k）
量化解读： 存量 Call 重｜ATM IV 144.8%｜历史 Rank 88%（近端代理）｜IV/RV 1.36×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 2,001,346 股

📆 12-24 Forward Structure
存量OI: C 62.7k / P 39.9k，今日变化ΔOI: C +5.4k / P +0.1k，平值价格ATM: C $4.50 / P $7.10 ｜ ATM IV 111.8%，净 delta 敞口 240k shares
Top ΔOI: C 95 +1,011 ｜ C 90 +755 ｜ C 100 +568
仓位参考: Max Pain 91 ｜ Call Wall 85（-0.4%，弱）（OI 2.4k） ｜ Put Wall 87.5（+2.5%，弱）（OI 1.8k）
量化解读： 存量 Call 重｜ATM IV 111.8%｜历史 Rank 88%（近端代理）｜IV/RV 1.05×（近似）｜净 delta 敞口 正 240,044 股

📆 12-31 Forward Structure
存量OI: C 58.0k / P 38.0k，今日变化ΔOI: C +1.1k / P +1.6k，平值价格ATM: C $6.10 / P $8.52 ｜ ATM IV 101.9%，净 delta 敞口 37k shares
Top ΔOI: P 75 +1,659 ｜ C 90 +837 ｜ P 85 -634
仓位参考: Max Pain 90 ｜ Call Wall 90（+5.4%，弱）（OI 2.7k） ｜ Put Wall 80（-6.3%，弱）（OI 4.5k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 101.9%｜历史 Rank 88%（近端代理）｜IV/RV 0.96×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 36,855 股

📆 01-08 Forward Structure
存量OI: C 15.6k / P 9.6k，今日变化ΔOI: C +0.6k / P +0.7k，平值价格ATM: C $7.50 / P $9.80 ｜ ATM IV 115.0%，净 delta 敞口 5k shares
Top ΔOI: P 80 +458 ｜ C 90 +365 ｜ C 100 +216
仓位参考: Max Pain 90 ｜ Call Wall 90（+5.4%，弱）（OI 1.3k） ｜ Put Wall 85（-0.4%，弱）（OI 1.6k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 115.0%｜历史 Rank 88%（近端代理）｜IV/RV 1.08×（近似）｜净 delta 敞口 正 4,792 股

📅 事件差分（观察，非因果）: 12-18（2D）ATM IV 144.8% vs 12-24 111.8%（差 +33.0pp）——覆盖 零售销售 MoM、新屋开工、建筑许可 Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime DOWN | Location above_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 3 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-16/SNDK_morning.json