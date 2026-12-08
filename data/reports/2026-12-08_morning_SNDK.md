# 期权晨报 2026-12-08（快照 10:20 ET）

📊 市场环境

SPY $722.98 ｜ QQQ $647.02
VIX 22.74 ↓2.2%（5D +18.1%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 31.0（fear）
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
🔴 **事件差分**: 12-11（3D）ATM IV 152.0% vs 12-18 128.7%（差 +23.4pp），覆盖 成屋销售、美联储利率决议、Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-11 85P ΔOI +2,130（距现价 -3.4%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SNDK

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SNDK  昨收 90.83 → 今开 90.27（-0.6%） | 较昨收变动（含盘初走势） ｜ 今日高 92.48 ｜ 低 87.52

Options: P/C成交量 0.64 | OI比 0.66 | ATM IV 152.0% | Skew 9.7pp | Term 0.70 | ExpMove ±11.5%（近端） | Rank 91%
量化视角： IV 历史高位（Rank 91%，期权偏贵）｜期限结构倒挂（Term 0.70，近月 IV 高于远月）｜保护溢价显著（Skew 9.7pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.66）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.64×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.66×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-11（3D）±11.5% ｜ 12-18（10D）±17.4% ｜ 12-24（16D）±19.9% ｜ 12-31（23D）±22.4%
   ⇒ IV–VIX Spread: +129.3pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -2,268,166 | GEX Change vs 上次快照 -590,845 | Flip: Primary Flip: 88.68（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 1120 / LOW 788 / INVALID 702
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 88.68（全链重定价，覆盖 100%）
最近结构参考: Flip 89（现价低于该位 0.8%）
量化视角： 负 Gamma（227万，无历史分位）｜负 Gamma 加深（59万）｜现价位于 Flip 下方 0.80%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 95（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 89（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 100.0C — Vol 13,033 | 最新价 $2.35 | OI 6514→10300 (ΔOI +3786张) | ΔOI/Volume 29.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3786张（+58.1% vs前日OI），连续性待观察（方向未知）
12-11 80.0P — Vol 5,283 | 最新价 $1.67 | OI 11804→14424 (ΔOI +2620张) | ΔOI/Volume 49.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2620张（+22.2% vs前日OI），连续性待观察（方向未知）
12-11 85.0P — Vol 5,823 | 最新价 $3.10 | OI 4197→6327 (ΔOI +2130张) | ΔOI/Volume 36.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2130张（+50.8% vs前日OI），连续性待观察（方向未知）
12-11 95.0C — Vol 15,599 | 最新价 $3.90 | OI 7540→9133 (ΔOI +1593张) | ΔOI/Volume 10.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1593张（+21.1% vs前日OI），连续性待观察（方向未知）
12-11 83.75C — Vol 1,663 | 最新价 $10.15 | OI 91→1645 (ΔOI +1554张) | ΔOI/Volume 93.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1554张（+1707.7% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 11,683 张（Put 4,750 / Call 6,933），跨 1 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $1M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-11  C +13.6k / P +12.6k ｜ Activity HIGH ｜ 3D
12-18  C +1.8k / P -3.2k ｜ Activity HIGH ｜ 10D
12-24  C +1.3k / P +10 ｜ Activity MEDIUM △ ｜ 16D
12-31  C +1.0k / P +0.6k ｜ Activity MEDIUM △ ｜ 23D

📆 12-11 Forward Structure
存量OI: C 155.0k / P 102.9k，今日变化ΔOI: C +13.6k / P +12.6k，平值价格ATM: C $5.42 / P $4.70 ｜ ATM IV 152.0%，净 delta 敞口 309k shares
Top ΔOI: C 100 +3,786 ｜ P 80 +2,620 ｜ P 85 +2,130
仓位参考: Max Pain 95 ｜ Call Wall 95（+8.0%，弱）（OI 9.1k） ｜ Put Wall 80（-9.1%）（OI 14.4k）
量化解读： 存量 Call 重｜ATM IV 152.0%｜历史 Rank 91%（近端代理）｜IV/RV 0.19×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 308,806 股

📆 12-18 Forward Structure
存量OI: C 604.8k / P 490.3k，今日变化ΔOI: C +1.8k / P -3.2k，平值价格ATM: C $7.90 / P $7.40 ｜ ATM IV 128.7%，净 delta 敞口 75k shares
Top ΔOI: P 60 -3,635 ｜ C 100 +682
仓位参考: Max Pain 101 ｜ Call Wall 90（+2.3%，弱）（OI 6.3k） ｜ Put Wall 87.5（-0.5%，弱）（OI 19.0k）
量化解读： 存量 Call 重｜ATM IV 128.7%｜历史 Rank 91%（近端代理）｜IV/RV 0.16×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 74,807 股

12-24（MEDIUM △）Top ΔOI: 90C +261 ｜ 100C +115
12-24（MEDIUM △）仓位参考: Max Pain 102 ｜ Put Wall 87.5（-0.5%，弱）（OI 1.6k）

12-31（MEDIUM △）Top ΔOI: 65P +401 ｜ 92C +304
12-31（MEDIUM △）仓位参考: Max Pain 95 ｜ Put Wall 80（-9.1%，弱）（OI 1.6k）

📅 事件差分（观察，非因果）: 12-11（3D）ATM IV 152.0% vs 12-18 128.7%（差 +23.4pp）——覆盖 成屋销售、美联储利率决议、Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 1（? put_buy_confirmation）
验证状态: N=114 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=114）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-08/SNDK_morning.json