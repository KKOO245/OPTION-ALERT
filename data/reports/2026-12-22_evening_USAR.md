# 期权晚报 2026-12-22（快照 21:01 ET）

📊 市场环境

SPY $728.70 ｜ QQQ $nan
VIX 17.35 ↑2.1%（5D -31.7%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 44.1（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-12-17 01:04） —— 已自动降级 ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-23 08:30　【高】Personal Spending MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】PCE 物价 Price Index MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】Personal Income MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.7
- 周三 12-23 08:30　【高】GDP 增速 Rate QoQ Final　预测 4.3 ｜ 实际 待公布 ｜ 前值 2.2
- 周三 12-23 08:30　【高】耐用品订单 Orders MoM　预测 -0.6 ｜ 实际 待公布 ｜ 前值 0.2

🔍 重点速览
🔴 **事件差分**: 12-24（2D）ATM IV 129.7% vs 12-31 101.2%（差 +28.5pp），覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-24 5C ΔOI +3,220（距现价 -1.4%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-24 5C ΔOI +3,220 占该期限总 OI 21.4%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## USAR---YAHOO

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
USAR: 今开 5.24 → 收盘 5.58（+6.5%） ｜ 今日高 5.94 ｜ 低 5.19 ｜ 昨收 5.20 → 收盘 5.58（+7.3%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.11 | OI比 0.25 | ATM IV 129.7% | Skew 15.6pp | Term 0.85 | ExpMove ±7.5%（近端） | Rank 71%
量化视角： IV 中性（Rank 71%）｜期限结构倒挂（Term 0.85，近月 IV 高于远月）｜保护溢价显著（Skew 15.6pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.25）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.11×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.25×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-24（2D）±7.5% ｜ 12-31（9D）±13.3% ｜ 01-08（17D）±19.4% ｜ 01-15（24D）±26.0%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 4,904,958 | GEX Change vs 上次快照 3,504,786 | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 203 / LOW 80 / INVALID 25
结构观察区: NO_CROSS
量化视角： 正 Gamma（490万，无历史分位）｜正 Gamma 增强（+350万）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 5（MaxPain，仅结算参考）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-24 5.5C — Vol 11,446 | 最新价 $0.25 | OI 882→4102 (ΔOI +3220张) | ΔOI/Volume 28.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3220张（+365.1% vs前日OI），连续性待观察（方向未知）
01-15 5.0C — Vol 3,835 | 最新价 $0.94 | OI 2847→3761 (ΔOI +914张) | ΔOI/Volume 23.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增914张（+32.1% vs前日OI），连续性待观察（方向未知）
12-31 5.5C — Vol 6,326 | 最新价 $0.42 | OI 793→1104 (ΔOI +311张) | ΔOI/Volume 4.9% | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增311张（+39.2% vs前日OI），值得跟踪（方向未知）
01-22 5.0C — Vol 160 | 最新价 $1.03 | OI 147→277 (ΔOI +130张) | ΔOI/Volume 81.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增130张（+88.4% vs前日OI），连续性待观察（方向未知）
01-08 5.5C — Vol 1,992 | 最新价 $0.60 | OI 323→440 (ΔOI +117张) | ΔOI/Volume 5.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增117张（+36.2% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 4,692 张（Put 0 / Call 4,692），跨 5 个期限——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +3.2k / P +12 ｜ Activity HIGH ｜ 2D
12-31  C +0.4k / P +0 ｜ Activity LOW ｜ 9D
01-08  C +0.1k / P +99 ｜ Activity MEDIUM △ ｜ 17D
01-15  C +0.9k / P +21 ｜ Activity MEDIUM △ ｜ 24D

📆 12-24 Forward Structure
存量OI: C 12.0k / P 3.0k，今日变化ΔOI: C +3.2k / P +12，平值价格ATM: C $0.25 / P $0.17 ｜ ATM IV 129.7%，净 delta 敞口 201k shares
Top ΔOI: C 5 +3,220
仓位参考: Max Pain 5 ｜ Call Wall 5.5（-1.4%）（OI 4.1k） ｜ Put Wall 5.5（-1.4%，弱）（OI 0.2k）
量化解读： 存量 Call 重｜ATM IV 129.7%｜历史 Rank 71%（近端代理）｜IV/RV 1.08×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 200,697 股

12-31（Activity LOW）仓位参考: Max Pain 6 ｜ Call Wall 5.5（-1.4%，弱）（OI 1.1k） ｜ Put Wall 5.5（-1.4%，弱）（OI 0.3k）

01-08（MEDIUM △）Top ΔOI: 5C +117
01-08（MEDIUM △）仓位参考: Max Pain 6 ｜ Call Wall 6（+7.5%，弱）（OI 1.0k） ｜ Put Wall 5.5（-1.4%，弱）（OI 0.3k）

01-15（MEDIUM △）Top ΔOI: 5C +914
01-15（MEDIUM △）仓位参考: Max Pain 10

📅 事件差分（观察，非因果）: 12-24（2D）ATM IV 129.7% vs 12-31 101.2%（差 +28.5pp）——覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-22/USAR_evening.json