# 期权晨报 2026-12-22（快照 10:20 ET）

📊 市场环境

SPY $728.38 ｜ QQQ $667.52
VIX 17.99 ↑5.8%（5D -29.2%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 44.1（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-11-23 15:15） —— 已自动降级 ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-23 08:30　【高】Personal Spending MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】PCE 物价 Price Index MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】Personal Income MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.7
- 周三 12-23 08:30　【高】GDP 增速 Rate QoQ Final　预测 4.3 ｜ 实际 待公布 ｜ 前值 2.2
- 周三 12-23 08:30　【高】耐用品订单 Orders MoM　预测 -0.6 ｜ 实际 待公布 ｜ 前值 0.2

🔍 重点速览
🟡 **近现价集中开仓**: 01-08 420P ΔOI +1（距现价 -2.9%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## ISRG---YAHOO

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
ISRG  昨收 429.90 → 今开 433.49（+0.8%） | 较昨收变动（含盘初走势） ｜ 今日高 435.97 ｜ 低 430.41

Options: P/C成交量 0.36 | OI比 0.63 | ATM IV 30.8% | Skew -16.1pp | Term 1.30 | ExpMove N/A | Rank 12%
量化视角： IV 历史低位（Rank 12%，期权偏便宜）｜期限结构正常偏陡（Term 1.30）｜Put 保护异常便宜（Skew -16.1pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.63）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.36×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.63×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 01-08（17D）±7.0% ｜ 01-15（24D）±7.8%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 1,098,139 | GEX Change vs 上次快照 274,893 | Flip: Primary Flip: 421.05（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 97%（带内） ｜ IV 有效性: VALID 253 / LOW 177 / INVALID 50
结构观察区: Primary Flip 421.05（全链重定价，覆盖 97%）
最近结构参考: Flip 421（现价高于该位 2.7%）
量化视角： 正 Gamma（110万，无历史分位）｜正 Gamma 增强（+27万）｜现价位于 Flip 上方 2.68%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 412（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 421（全链重定价，覆盖 97%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 420.0C — Vol 9 | 最新价 $20.80 | OI 246→302 (ΔOI +56张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增56张（+22.8% vs前日OI），值得跟踪（方向未知）
01-22 460.0C — Vol 2 | 最新价 $8.60 | OI 5→45 (ΔOI +40张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增40张（+800.0% vs前日OI），值得跟踪（方向未知）
01-15 480.0C — Vol 41 | 最新价 $2.54 | OI 1965→1998 (ΔOI +33张) | ΔOI/Volume 80.5% | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增33张（+1.7% vs前日OI），值得跟踪（方向未知）
12-24 402.5P — Vol 29 | 最新价 $0.26 | OI 5→31 (ΔOI +26张) | ΔOI/Volume 89.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增26张（+520.0% vs前日OI），连续性待观察（方向未知）
12-24 442.5C — Vol 26 | 最新价 $1.00 | OI 7→32 (ΔOI +25张) | ΔOI/Volume 96.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增25张（+357.1% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 180 张（Put 26 / Call 154），跨 3 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +21 / P +25 ｜ Activity LOW ｜ 2D
12-31  C +27 / P -6 ｜ Activity LOW ｜ 9D
01-08  C +0 / P +10 ｜ Activity LOW ｜ 17D
01-15  C +95 / P -24 ｜ Activity MEDIUM △ ｜ 24D

📆 12-24 Forward Structure
存量OI: C 1.3k / P 0.8k，今日变化ΔOI: C +21 / P +25，ATM IV 30.8%，净 delta 敞口 193 shares
Top ΔOI: P 402 +26 ｜ C 442 +25
仓位参考: Max Pain 412 ｜ Call Wall 450（+4.1%，弱）（OI 0.1k） ｜ Put Wall 400（-7.5%，弱）（OI 53）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 30.8%｜历史 Rank 12%（近端代理）｜IV/RV 1.10×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 193 股

12-31（Activity LOW）仓位参考: Max Pain 420 ｜ Call Wall 475（+9.9%，弱）（OI 90） ｜ Put Wall 400（-7.5%）（OI 0.3k）

01-08（Activity LOW）仓位参考: Max Pain 410 ｜ Call Wall 445（+2.9%，弱）（OI 87） ｜ Put Wall 400（-7.5%，弱）（OI 16）

01-15（MEDIUM △）Top ΔOI: 420C +56
01-15（MEDIUM △）仓位参考: Max Pain 430 ｜ Call Wall 450（+4.1%，弱）（OI 0.6k） ｜ Put Wall 400（-7.5%，弱）（OI 0.8k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-22/ISRG_morning.json