# 期权晨报 2026-12-22（快照 10:20 ET）

📊 市场环境

SPY $728.38 ｜ QQQ $667.50
VIX 17.99 ↑5.8%（5D -29.2%） ｜ Vol Regime: NORMAL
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
🟡 **近现价集中开仓**: 12-24 5C ΔOI +3,220（距现价 -0.4%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-24 5C ΔOI +3,220 占该期限总 OI 21.4%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## USAR---YAHOO

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
USAR  昨收 5.20 → 今开 5.24（+0.8%） | 较昨收变动（含盘初走势） ｜ 今日高 5.94 ｜ 低 5.19

Options: P/C成交量 0.06 | OI比 0.25 | ATM IV 99.2% | Skew 122.2pp | Term 0.97 | ExpMove ±9.1%（近端） | Rank 29%
量化视角： IV 中性（Rank 29%）｜期限结构正常（Term 0.97）｜保护溢价显著（Skew 122.2pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.25）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.06×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.25×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-24（2D）±9.1% ｜ 12-31（9D）±15.4% ｜ 01-08（17D）±19.6% ｜ 01-15（24D）±25.0%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 1,400,171 | GEX Change vs 上次快照 -102,259 | Flip: Primary Flip: 5.25（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 189 / LOW 92 / INVALID 27
结构观察区: Primary Flip 5.25（全链重定价，覆盖 100%）
最近结构参考: Flip 5（现价高于该位 5.0%）
量化视角： 正 Gamma（140万，无历史分位）｜正 Gamma 减弱（10万）｜现价位于 Flip 上方 5.04%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 5（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 5（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-24 5.5C — Vol 3,644 | 最新价 $0.07 | OI 882→4102 (ΔOI +3220张) | ΔOI/Volume 88.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3220张（+365.1% vs前日OI），连续性待观察（方向未知）
01-15 5.0C — Vol 1,082 | 最新价 $0.66 | OI 2847→3761 (ΔOI +914张) | ΔOI/Volume 84.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增914张（+32.1% vs前日OI），连续性待观察（方向未知）
12-31 5.5C — Vol 444 | 最新价 $0.20 | OI 793→1104 (ΔOI +311张) | ΔOI/Volume 70.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增311张（+39.2% vs前日OI），连续性待观察（方向未知）
01-22 5.0C — Vol 143 | 最新价 $0.74 | OI 147→277 (ΔOI +130张) | ΔOI/Volume 90.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增130张（+88.4% vs前日OI），连续性待观察（方向未知）
01-08 5.5C — Vol 133 | 最新价 $0.34 | OI 323→440 (ΔOI +117张) | ΔOI/Volume 88.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增117张（+36.2% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 4,692 张（Put 0 / Call 4,692），跨 5 个期限——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +3.2k / P +12 ｜ Activity HIGH ｜ 2D
12-31  C +0.4k / P +0 ｜ Activity MEDIUM △ ｜ 9D
01-08  C +0.1k / P +99 ｜ Activity HIGH ｜ 17D
01-15  C +0.9k / P +0 ｜ Activity MEDIUM △ ｜ 24D

📆 12-24 Forward Structure
存量OI: C 12.0k / P 3.0k，今日变化ΔOI: C +3.2k / P +12，平值价格ATM: C $0.25 / P $0.25 ｜ ATM IV 99.2%，净 delta 敞口 322k shares
Top ΔOI: C 5 +3,220
仓位参考: Max Pain 5 ｜ Call Wall 5.5（-0.4%）（OI 4.1k） ｜ Put Wall 5（-9.4%）（OI 0.9k）
量化解读： 存量 Call 重｜ATM IV 99.2%｜历史 Rank 29%（近端代理）｜IV/RV 0.83×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 322,080 股

12-31（MEDIUM △）Top ΔOI: 5C +311
12-31（MEDIUM △）仓位参考: Max Pain 6 ｜ Call Wall 5.5（-0.4%，弱）（OI 1.1k） ｜ Put Wall 5（-9.4%，弱）（OI 0.3k）

📆 01-08 Forward Structure
存量OI: C 3.9k / P 1.5k，今日变化ΔOI: C +0.1k / P +99，平值价格ATM: C $0.52 / P $0.56 ｜ ATM IV 94.1%，净 delta 敞口 6k shares
Top ΔOI: C 5 +117
仓位参考: Max Pain 6 ｜ Call Wall 6（+8.7%，弱）（OI 1.0k） ｜ Put Wall 5（-9.4%，弱）（OI 0.3k）
量化解读： 存量 Call 重｜ATM IV 94.1%｜历史 Rank 29%（近端代理）｜IV/RV 0.79×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 5,729 股

01-15（MEDIUM △）Top ΔOI: 5C +914
01-15（MEDIUM △）仓位参考: Max Pain 10

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-22/USAR_morning.json