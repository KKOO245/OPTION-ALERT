# 期权晚报 2026-12-23（快照 16:40 ET）

📊 市场环境

SPY $734.44 ｜ QQQ $677.26
VIX 15.68 ↓7.8%（5D -38.3%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 48.7（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-11-23 15:15） —— 已自动降级 ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-23 08:30　【高】Personal Spending MoM　预测 0.3 ｜ 实际 0.4 ｜ 前值 0.2　✅ 今日已公布
- 周三 12-23 08:30　【高】PCE 物价 Price Index MoM　预测 0.2 ｜ 实际 0.2 ｜ 前值 0.3　✅ 今日已公布
- 周三 12-23 08:30　【高】Personal Income MoM　预测 0.3 ｜ 实际 0.3 ｜ 前值 0.8　✅ 今日已公布
- 周三 12-23 08:30　【高】GDP 增速 Rate QoQ Final　预测 4.3 ｜ 实际 4.3 ｜ 前值 2.2　✅ 今日已公布
- 周三 12-23 08:30　【高】耐用品订单 Orders MoM　预测 -0.6 ｜ 实际 -1.6 ｜ 前值 0.2　✅ 今日已公布

🔍 重点速览
🟡 **近现价集中开仓**: 01-08 430P ΔOI +5（距现价 -1.4%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## ISRG---YAHOO

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
ISRG: 今开 434.12 → 收盘 436.00（+0.4%） ｜ 今日高 436.84 ｜ 低 431.00 ｜ 昨收 431.72 → 收盘 436.00（+1.0%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.40 | OI比 0.63 | ATM IV 41.9% | Skew 8.8pp | Term 1.03 | ExpMove ±1.1%（近端） | Rank 65%
量化视角： IV 中性（Rank 65%）｜期限结构正常（Term 1.03）｜保护溢价显著（Skew 8.8pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.63）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.40×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.63×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-24（1D）±1.1% ｜ 12-31（8D）±3.1% ｜ 01-08（16D）±5.5% ｜ 01-15（23D）±8.2%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 1,484,180 | GEX Change vs 上次快照 380,681 | Flip: Primary Flip: 420.14（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 95%（带内） ｜ IV 有效性: VALID 224 / LOW 209 / INVALID 47
结构观察区: Primary Flip 420.14（全链重定价，覆盖 95%）
最近结构参考: Flip 420（现价高于该位 3.8%）
量化视角： 正 Gamma（148万，无历史分位）｜正 Gamma 增强（+38万）｜现价位于 Flip 上方 3.78%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 415（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 420（全链重定价，覆盖 95%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 420.0C — Vol 5 | 最新价 $23.62 | OI 246→302 (ΔOI +56张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增56张（+22.8% vs前日OI），值得跟踪（方向未知）
01-22 460.0C — Vol 64 | 最新价 $7.66 | OI 5→45 (ΔOI +40张) | ΔOI/Volume 62.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增40张（+800.0% vs前日OI），连续性待观察（方向未知）
01-15 480.0C — Vol 16 | 最新价 $2.80 | OI 1965→1998 (ΔOI +33张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: LOW | 完整度: HIGH
   ⇒ 净增33张（量数据缺失），以日内换手为主
12-24 402.5P — Vol 29 | 最新价 $0.26 | OI 5→31 (ΔOI +26张) | ΔOI/Volume 89.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增26张（+520.0% vs前日OI），连续性待观察（方向未知）
12-24 442.5C — Vol 2 | 最新价 $1.05 | OI 7→32 (ΔOI +25张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增25张（+357.1% vs前日OI），值得跟踪（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 180 张（Put 26 / Call 154），跨 3 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +0 / P +5 ｜ Activity LOW ｜ 1D
12-31  C +0.1k / P +1 ｜ Activity HIGH ｜ 8D
01-08  C +3 / P +12 ｜ Activity MEDIUM △ ｜ 16D
01-15  C +0.3k / P -11 ｜ Activity MEDIUM △ ｜ 23D

📆 12-24 Forward Structure
存量OI: C 1.3k / P 0.8k，今日变化ΔOI: C +0 / P +5，平值价格ATM: C $3.31 / P $1.63 ｜ ATM IV 41.9%，净 delta 敞口 -29 shares
Top ΔOI: P 425 +5 ｜ C 392 +1 ｜ C 400 -1
仓位参考: Max Pain 415 ｜ Call Wall 450（+3.2%，弱）（OI 0.1k） ｜ Put Wall 400（-8.3%，弱）（OI 53）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 41.9%｜历史 Rank 65%（近端代理）｜IV/RV 1.50×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 29 股

📆 12-31 Forward Structure
存量OI: C 0.9k / P 1.0k，今日变化ΔOI: C +0.1k / P +1，平值价格ATM: C $7.65 / P $5.98 ｜ ATM IV 37.9%，净 delta 敞口 3k shares
Top ΔOI: C 450 +105 ｜ C 465 +4 ｜ C 420 +3
仓位参考: Max Pain 420 ｜ Call Wall 450（+3.2%）（OI 0.2k） ｜ Put Wall 400（-8.3%）（OI 0.3k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 37.9%｜历史 Rank 65%（近端代理）｜IV/RV 1.36×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 2,782 股

01-08（MEDIUM △）Top ΔOI: 430P +5 ｜ 435C +3
01-08（MEDIUM △）仓位参考: Max Pain 410 ｜ Call Wall 445（+2.1%，弱）（OI 87） ｜ Put Wall 400（-8.3%，弱）（OI 16）

01-15（MEDIUM △）Top ΔOI: 460C +78 ｜ 465C +20
01-15（MEDIUM △）仓位参考: Max Pain 430 ｜ Call Wall 450（+3.2%，弱）（OI 0.6k） ｜ Put Wall 400（-8.3%，弱）（OI 0.8k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-23/ISRG_evening.json