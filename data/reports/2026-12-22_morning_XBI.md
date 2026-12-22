# 期权晨报 2026-12-22（快照 10:20 ET）

📊 市场环境

SPY $728.78 ｜ QQQ $669.19
VIX 17.99 ↑5.8%（5D -29.2%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 44.1（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-11-26 01:05） —— 已自动降级 ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-23 08:30　【高】Personal Spending MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】PCE 物价 Price Index MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】Personal Income MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.7
- 周三 12-23 08:30　【高】GDP 增速 Rate QoQ Final　预测 4.3 ｜ 实际 待公布 ｜ 前值 2.2
- 周三 12-23 08:30　【高】耐用品订单 Orders MoM　预测 -0.6 ｜ 实际 待公布 ｜ 前值 0.2

🔍 重点速览
🟡 **近现价集中开仓**: 12-24 158P ΔOI +666（距现价 +0.5%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## XBI---YAHOO

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
XBI  昨收 158.12 → 今开 158.20（+0.1%） | 较昨收变动（含盘初走势） ｜ 今日高 158.31 ｜ 低 156.83

Options: P/C成交量 1.34 | OI比 1.94 | ATM IV 36.2% | Skew 6.8pp | Term 0.84 | ExpMove ±2.7%（近端） | Rank 62%
量化视角： IV 中性（Rank 62%）｜期限结构倒挂（Term 0.84，近月 IV 高于远月）｜保护溢价显著（Skew 6.8pp，Put 明显贵于 Call）｜当日成交偏 Put（P/C量 1.34）——观察点，非方向信号
   ⇒ Put/Call Volume: 1.34×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 1.94×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 12-24（2D）±2.7% ｜ 12-31（9D）±3.8% ｜ 01-08（17D）±5.6% ｜ 01-15（24D）±7.5%
   ⇒ IV–VIX Spread: +18.2pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -3,437,375 | GEX Change vs 上次快照 -538,816 | Flip: Primary Flip: 158.85（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 93%（带内） ｜ IV 有效性: VALID 316 / LOW 151 / INVALID 56
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 158.85（全链重定价，覆盖 93%）
Put Wall 150（弱结构｜现价高于该位 4.8%）
最近结构参考: Flip 159（现价低于该位 1.0%）
量化视角： 负 Gamma（344万，无历史分位）｜负 Gamma 加深（54万）｜现价位于 Flip 下方 1.01%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 150（Put Wall，弱结构）；上方 158（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 159（全链重定价，覆盖 93%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-24 158.0P — Vol 742 | 最新价 $1.40 | OI 3123→3789 (ΔOI +666张) | ΔOI/Volume 89.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增666张（+21.3% vs前日OI），连续性待观察（方向未知）
12-24 151.0P — Vol 92 | 最新价 $0.06 | OI 104→181 (ΔOI +77张) | ΔOI/Volume 83.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增77张（+74.0% vs前日OI），连续性待观察（方向未知）
01-15 152.0P — Vol 40 | 最新价 $2.04 | OI 1398→1438 (ΔOI +40张) | ΔOI/Volume 100.0% | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增40张（+2.9% vs前日OI），值得跟踪（方向未知）
01-15 155.0P — Vol 37 | 最新价 $2.93 | OI 3682→3716 (ΔOI +34张) | ΔOI/Volume 91.9% | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增34张（+0.9% vs前日OI），值得跟踪（方向未知）
12-31 153.0P — Vol 22 | 最新价 $0.96 | OI 98→111 (ΔOI +13张) | ΔOI/Volume 59.1% | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增13张（+13.3% vs前日OI），值得跟踪（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 830 张（Put 830 / Call 0），跨 3 个期限｜近端保护（5 档，距现价 ≤5%，权利金合计约 $0M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +5 / P +0.8k ｜ Activity HIGH ｜ 2D
12-31  C +10 / P +13 ｜ Activity LOW ｜ 9D
01-08  C +0 / P +0 ｜ Activity LOW ｜ 17D
01-15  C -2 / P +53 ｜ Activity LOW ｜ 24D

📆 12-24 Forward Structure
存量OI: C 3.6k / P 6.9k，今日变化ΔOI: C +5 / P +0.8k，平值价格ATM: C $3.00 / P $1.24 ｜ ATM IV 36.2%，净 delta 敞口 -38k shares
Top ΔOI: P 158 +666 ｜ P 151 +77 ｜ P 159 +9
仓位参考: Max Pain 158 ｜ Call Wall 160（+1.8%）（OI 0.9k） ｜ Put Wall 158（+0.5%）（OI 3.8k）
量化解读： 存量 Put 重｜ATM IV 36.2%｜历史 Rank 62%（近端代理）｜IV/RV 1.52×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 37,754 股

12-31（Activity LOW）仓位参考: Max Pain 160 ｜ Put Wall 155（-1.4%，弱）（OI 0.6k）

01-08（Activity LOW）仓位参考: Max Pain 158 ｜ Call Wall 160（+1.8%）（OI 0.5k） ｜ Put Wall 155（-1.4%，弱）（OI 0.1k）

01-15（Activity LOW）仓位参考: Max Pain 150 ｜ Call Wall 165（+4.9%，弱）（OI 5.0k） ｜ Put Wall 150（-4.6%，弱）（OI 7.7k）

📅 事件差分（观察，非因果）: 12-24（2D）ATM IV 36.2% vs 12-31 27.0%（差 +9.3pp）——覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 1（? put_buy_confirmation）
验证状态: N=125 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=125）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-22/XBI_morning.json