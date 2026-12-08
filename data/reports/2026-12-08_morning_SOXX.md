# 期权晨报 2026-12-08（快照 10:20 ET）

📊 市场环境

SPY $723.22 ｜ QQQ $649.73
VIX 22.74 ↓2.2%（5D +18.1%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 30.7（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据来源：全部更新自 2026-12-08

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-09 10:00　【高】成屋销售　预测 3.65 ｜ 实际 待公布 ｜ 前值 3.75
- 周三 12-09 14:00　【高】美联储利率决议　预测 4.25 ｜ 实际 待公布
- 周四 12-10 08:30　【高】Core Inflation Rate MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周四 12-10 08:30　【高】Core Inflation Rate YoY　预测 2.9 ｜ 实际 待公布 ｜ 前值 2.6
- 周四 12-10 08:30　【高】Inflation Rate MoM　预测 -0.1 ｜ 实际 待公布 ｜ 前值 0.4
- 周四 12-10 08:30　【高】Inflation Rate YoY　预测 3.7 ｜ 实际 待公布 ｜ 前值 3.7

🔍 重点速览
🔴 **事件差分**: 12-11（3D）ATM IV 96.0% vs 12-18 80.1%（差 +15.9pp），覆盖 成屋销售、美联储利率决议、Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-11 132P ΔOI +568（距现价 +0.7%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SOXX

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SOXX  昨收 131.86 → 今开 133.23（+1.0%） | 较昨收变动（含盘初走势） ｜ 今日高 133.90 ｜ 低 130.93

Options: P/C成交量 2.96 | OI比 1.67 | ATM IV 96.0% | Skew 15.2pp | Term 0.65 | ExpMove ±5.9%（近端） | Rank 100%
量化视角： IV 历史高位（Rank 100%，期权偏贵）｜期限结构倒挂（Term 0.65，近月 IV 高于远月）｜保护溢价显著（Skew 15.2pp，Put 明显贵于 Call）｜当日成交偏 Put（P/C量 2.96）——观察点，非方向信号
   ⇒ Put/Call Volume: 2.96×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 1.67×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 12-11（3D）±5.9% ｜ 12-18（10D）±10.0% ｜ 12-24（16D）±11.5% ｜ 12-31（23D）±12.9%
   ⇒ IV–VIX Spread: +73.3pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -21,062,641 | GEX Change vs 上次快照 6,780,440 | Flip: Primary Flip: 137.05（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 617 / LOW 373 / INVALID 514
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 137.05（全链重定价，覆盖 100%）
最近结构参考: Flip 137（现价低于该位 4.4%）
量化视角： 负 Gamma（2106万，无历史分位）｜负 Gamma 缓解（+678万）｜现价位于 Flip 下方 4.36%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 138（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 137（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 124.0C — Vol 847 | 最新价 $9.40 | OI 8→850 (ΔOI +842张) | ΔOI/Volume 99.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增842张（+10525.0% vs前日OI），连续性待观察（方向未知）
12-18 145.0C — Vol 841 | 最新价 $1.83 | OI 59065→59815 (ΔOI +750张) | ΔOI/Volume 89.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增750张（+1.3% vs前日OI），连续性待观察（方向未知）
12-11 132.0P — Vol 609 | 最新价 $4.90 | OI 32→600 (ΔOI +568张) | ΔOI/Volume 93.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增568张（+1775.0% vs前日OI），连续性待观察（方向未知）
12-18 126.0P — Vol 588 | 最新价 $3.90 | OI 704→1217 (ΔOI +513张) | ΔOI/Volume 87.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增513张（+72.9% vs前日OI），连续性待观察（方向未知）
12-18 136.0C — Vol 303 | 最新价 $4.80 | OI 20→322 (ΔOI +302张) | ΔOI/Volume 99.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增302张（+1510.0% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 2,975 张（Put 1,081 / Call 1,894），跨 2 个期限｜近端保护（2 档，距现价 ≤5%，权利金合计约 $0M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-11  C +1.7k / P +1.2k ｜ Activity HIGH ｜ 3D
12-18  C -3.4k / P -4.4k ｜ Activity MEDIUM △ ｜ 10D
12-24  C +78 / P -66 ｜ Activity MEDIUM △ ｜ 16D
12-31  C +0.2k / P +44 ｜ Activity MEDIUM △ ｜ 23D

📆 12-11 Forward Structure
存量OI: C 17.7k / P 29.7k，今日变化ΔOI: C +1.7k / P +1.2k，平值价格ATM: C $4.70 / P $3.00 ｜ ATM IV 96.0%，净 delta 敞口 64k shares
Top ΔOI: C 124 +842 ｜ P 132 +568 ｜ P 118 -268
仓位参考: Max Pain 138 ｜ Call Wall 135（+3.0%）（OI 2.6k） ｜ Put Wall 134（+2.2%，弱）（OI 2.3k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 96.0%｜历史 Rank 100%（近端代理）｜IV/RV 1.14×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 63,923 股

12-18（MEDIUM △）Top ΔOI: 125P -3,152 ｜ 155C -2,799
12-18（MEDIUM △）仓位参考: Max Pain 145 ｜ Put Wall 125（-4.6%，弱）（OI 21.2k）

12-24（MEDIUM △）Top ΔOI: 135P -399 ｜ 131P +233
12-24（MEDIUM △）仓位参考: Max Pain 131 ｜ Call Wall 131（-0.1%）（OI 10.0k）

12-31（MEDIUM △）Top ΔOI: 126P +170 ｜ 135P -142
12-31（MEDIUM △）仓位参考: Max Pain 140 ｜ Put Wall 135（+3.0%）（OI 15.4k）

📅 事件差分（观察，非因果）: 12-11（3D）ATM IV 96.0% vs 12-18 80.1%（差 +15.9pp）——覆盖 成屋销售、美联储利率决议、Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 1（? put_buy_confirmation）
验证状态: N=114 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=114）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-08/SOXX_morning.json