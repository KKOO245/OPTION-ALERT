# 期权晨报 2026-12-22（快照 10:20 ET）

📊 市场环境

SPY $728.78 ｜ QQQ $669.19
VIX 17.99 ↑5.8%（5D -29.2%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 44.1（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-11-23 17:05） —— 已自动降级 ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-23 08:30　【高】Personal Spending MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】PCE 物价 Price Index MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】Personal Income MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.7
- 周三 12-23 08:30　【高】GDP 增速 Rate QoQ Final　预测 4.3 ｜ 实际 待公布 ｜ 前值 2.2
- 周三 12-23 08:30　【高】耐用品订单 Orders MoM　预测 -0.6 ｜ 实际 待公布 ｜ 前值 0.2

🔍 重点速览
🟡 **近现价集中开仓**: 01-08 40C ΔOI +131（距现价 +0.1%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## MP---YAHOO

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
MP  昨收 35.83 → 今开 38.34（+7.0%） | 较昨收变动（含盘初走势） ｜ 今日高 41.68 ｜ 低 37.56

Options: P/C成交量 0.34 | OI比 0.86 | ATM IV 73.3% | Skew 64.1pp | Term 0.98 | ExpMove ±6.0%（近端） | Rank 60%
量化视角： IV 中性（Rank 60%）｜期限结构正常（Term 0.98）｜保护溢价显著（Skew 64.1pp，Put 明显贵于 Call）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.34×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.86×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-24（2D）±6.0% ｜ 12-31（9D）±15.2% ｜ 01-08（17D）±13.5% ｜ 01-15（24D）±15.5%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 2,659,412 | GEX Change vs 上次快照 1,789,966 | Flip: Primary Flip: 35.34（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 261 / LOW 77 / INVALID 38
结构观察区: Primary Flip 35.34（全链重定价，覆盖 100%）
Put Wall 40（弱结构｜现价低于该位 0.1%）
最近结构参考: Put Wall 40（现价低于该位 0.1%）
量化视角： 正 Gamma（266万，无历史分位）｜正 Gamma 增强（+179万）｜现价位于 Flip 上方 13.09%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 34（MaxPain，仅结算参考）；上方 40（Put Wall，弱结构）。
• Gamma 区域：切换参考 35（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 31.0P — Vol 504 | 最新价 $0.11 | OI 52→476 (ΔOI +424张) | ΔOI/Volume 84.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增424张（+815.4% vs前日OI），连续性待观察（方向未知）
12-24 33.0P — Vol 302 | 最新价 $0.11 | OI 73→297 (ΔOI +224张) | ΔOI/Volume 74.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增224张（+306.9% vs前日OI），连续性待观察（方向未知）
01-15 40.0C — Vol 847 | 最新价 $1.00 | OI 9365→9544 (ΔOI +179张) | ΔOI/Volume 21.1% | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增179张（+1.9% vs前日OI），值得跟踪（方向未知）
01-08 40.0C — Vol 155 | 最新价 $0.67 | OI 151→282 (ΔOI +131张) | ΔOI/Volume 84.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增131张（+86.8% vs前日OI），连续性待观察（方向未知）
12-24 32.0P — Vol 264 | 最新价 $0.04 | OI 113→229 (ΔOI +116张) | ΔOI/Volume 43.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增116张（+102.7% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 1,074 张（Put 764 / Call 310），跨 4 个期限｜远端彩票/名义（3 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C -0.1k / P +0.4k ｜ Activity HIGH ｜ 2D
12-31  C +44 / P +0.4k ｜ Activity HIGH ｜ 9D
01-08  C +0.1k / P +2 ｜ Activity HIGH ｜ 17D
01-15  C -0.2k / P -0.2k ｜ Activity MEDIUM △ ｜ 24D

📆 12-24 Forward Structure
存量OI: C 4.6k / P 3.9k，今日变化ΔOI: C -0.1k / P +0.4k，平值价格ATM: C $1.21 / P $1.20 ｜ ATM IV 73.3%，净 delta 敞口 -21k shares
Top ΔOI: C 35 -335
仓位参考: Max Pain 34 ｜ Call Wall 43（+7.6%，弱）（OI 0.4k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 73.3%｜历史 Rank 60%（近端代理）｜IV/RV 1.22×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 21,358 股

📆 12-31 Forward Structure
存量OI: C 3.3k / P 1.8k，今日变化ΔOI: C +44 / P +0.4k，平值价格ATM: C $2.00 / P $4.07 ｜ ATM IV 78.0%，净 delta 敞口 -5k shares
Top ΔOI: C 34 -99
仓位参考: Max Pain 35 ｜ Call Wall 40（+0.1%，弱）（OI 0.4k） ｜ Put Wall 42（+5.1%，弱）（OI 0.1k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 78.0%｜历史 Rank 60%（近端代理）｜IV/RV 1.30×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 5,111 股

📆 01-08 Forward Structure
存量OI: C 1.6k / P 1.6k，今日变化ΔOI: C +0.1k / P +2，平值价格ATM: C $2.51 / P $2.89 ｜ ATM IV 72.3%，净 delta 敞口 8k shares
Top ΔOI: C 40 +131 ｜ C 41 +17
仓位参考: Max Pain 39 ｜ Call Wall 40（+0.1%，弱）（OI 0.3k） ｜ Put Wall 42（+5.1%，弱）（OI 0.2k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 72.3%｜历史 Rank 60%（近端代理）｜IV/RV 1.20×（近似）｜净 delta 敞口 正 7,907 股

01-15（MEDIUM △）Top ΔOI: 40P -205 ｜ 40C +179
01-15（MEDIUM △）仓位参考: Max Pain 40 ｜ Call Wall 40（+0.1%，弱）（OI 9.5k） ｜ Put Wall 40（+0.1%，弱）（OI 9.5k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-22/MP_morning.json