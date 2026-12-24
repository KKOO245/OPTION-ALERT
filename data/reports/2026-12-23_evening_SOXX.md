# 期权晚报 2026-12-23（快照 21:00 ET）

📊 市场环境

SPY $734.44 ｜ QQQ $677.26
VIX 15.68 ↓9.6%（5D -34.0%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 48.7（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-24 01:04） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-23 08:30　【高】Personal Spending MoM　预测 0.3 ｜ 实际 0.4 ｜ 前值 0.2　✅ 今日已公布
- 周三 12-23 08:30　【高】PCE 物价 Price Index MoM　预测 0.2 ｜ 实际 0.2 ｜ 前值 0.3　✅ 今日已公布
- 周三 12-23 08:30　【高】Personal Income MoM　预测 0.3 ｜ 实际 0.3 ｜ 前值 0.8　✅ 今日已公布
- 周三 12-23 08:30　【高】GDP 增速 Rate QoQ Final　预测 4.3 ｜ 实际 4.3 ｜ 前值 2.2　✅ 今日已公布
- 周三 12-23 08:30　【高】耐用品订单 Orders MoM　预测 -0.6 ｜ 实际 -1.6 ｜ 前值 0.2　✅ 今日已公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-24 139C ΔOI -5,430（距现价 -2.9%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SOXX---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SOXX: 今开 138.71 → 收盘 143.13（+3.2%） ｜ 今日高 143.63 ｜ 低 138.18 ｜ 昨收 140.61 → 收盘 143.13（+1.8%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.88 | OI比 1.20 | ATM IV 44.7% | Skew 6.6pp | Term 1.02 | ExpMove ±2.0%（近端） | Rank 72%
量化视角： IV 中性（Rank 72%）｜期限结构正常（Term 1.02）｜保护溢价显著（Skew 6.6pp，Put 明显贵于 Call）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.88×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 1.20×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 12-24（1D）±2.0% ｜ 12-31（8D）±4.6% ｜ 01-08（16D）±7.2% ｜ 01-15（23D）±4.2%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 51,422,112 | GEX Change vs 上次快照 4,444,597 | Flip: Primary Flip: 134.48（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 96%（带内） ｜ IV 有效性: VALID 468 / LOW 321 / INVALID 333
结构观察区: Primary Flip 134.48（全链重定价，覆盖 96%）
最近结构参考: Flip 134（现价高于该位 6.4%）
量化视角： 正 Gamma（5142万，无历史分位）｜正 Gamma 增强（+444万）｜现价位于 Flip 上方 6.43%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 133（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 134（全链重定价，覆盖 96%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 135.0P — Vol 839 | 最新价 $3.28 | OI 6494→9469 (ΔOI +2975张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2975张（+45.8% vs前日OI），连续性待观察（方向未知）
12-24 120.0P — Vol 6 | 最新价 $0.02 | OI 17804→20138 (ΔOI +2334张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增2334张（+13.1% vs前日OI），值得跟踪（方向未知）
12-24 130.0P — Vol 13 | 最新价 $0.05 | OI 1985→3625 (ΔOI +1640张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1640张（+82.6% vs前日OI），连续性待观察（方向未知）
01-15 145.0C — Vol 88 | 最新价 $5.10 | OI 2599→3813 (ΔOI +1214张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1214张（+46.7% vs前日OI），连续性待观察（方向未知）
01-15 130.0P — Vol 771 | 最新价 $1.95 | OI 20348→21513 (ΔOI +1165张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增1165张（+5.7% vs前日OI），值得跟踪（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 9,328 张（Put 8,114 / Call 1,214），跨 2 个期限｜有实质成本保护 2 档（权利金 >$1，买/卖方向不可观测）｜远端彩票/名义（1 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C -2.9k / P +5.1k ｜ Activity HIGH ｜ 1D
12-31  C +0.2k / P +0.2k ｜ Activity MEDIUM △ ｜ 8D
01-08  C +0.3k / P +0.4k ｜ Activity MEDIUM △ ｜ 16D
01-15  C +1.6k / P +4.6k ｜ Activity HIGH ｜ 23D

📆 12-24 Forward Structure
存量OI: C 36.8k / P 44.2k，今日变化ΔOI: C -2.9k / P +5.1k，平值价格ATM: C $1.25 / P $1.60 ｜ ATM IV 44.7%，净 delta 敞口 -284k shares
Top ΔOI: C 139 -5,430 ｜ P 130 +1,640
仓位参考: Max Pain 133 ｜ Call Wall 139（-2.9%，弱）（OI 9.6k）
量化解读： 存量 Put 重｜ATM IV 44.7%｜历史 Rank 72%（近端代理）｜IV/RV 0.60×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 283,757 股

12-31（MEDIUM △）Top ΔOI: 140C -448 ｜ 150C +246
12-31（MEDIUM △）仓位参考: Max Pain 140 ｜ Call Wall 145（+1.3%，弱）（OI 3.3k） ｜ Put Wall 135（-5.7%，弱）（OI 4.2k）

01-08（MEDIUM △）Top ΔOI: 150P +94 ｜ 142C +93
01-08（MEDIUM △）仓位参考: Max Pain 140 ｜ Call Wall 150（+4.8%，弱）（OI 0.5k）

📆 01-15 Forward Structure
存量OI: C 529.0k / P 328.8k，今日变化ΔOI: C +1.6k / P +4.6k，平值价格ATM: C $6.03 / P $0.00 ｜ ATM IV 44.6%，净 delta 敞口 104k shares
Top ΔOI: P 135 +2,975 ｜ C 145 +1,214 ｜ P 130 +1,165
仓位参考: Max Pain 142 ｜ Call Wall 141.67（-1.0%，弱）（OI 72.2k） ｜ Put Wall 140（-2.2%，弱）（OI 32.4k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 44.6%｜历史 Rank 72%（近端代理）｜IV/RV 0.60×（近似）｜净 delta 敞口 正 104,270 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-23/SOXX_evening.json