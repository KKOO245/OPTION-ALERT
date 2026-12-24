# 期权晨报 2026-12-23（快照 10:21 ET）

📊 市场环境

SPY $734.46 ｜ QQQ $677.26
VIX 16.75 ↓1.5%（5D -34.1%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 48.7（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-23 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-23 08:30　【高】Personal Spending MoM　预测 0.3 ｜ 实际 0.4 ｜ 前值 0.2　✅ 今日已公布
- 周三 12-23 08:30　【高】PCE 物价 Price Index MoM　预测 0.2 ｜ 实际 0.2 ｜ 前值 0.3　✅ 今日已公布
- 周三 12-23 08:30　【高】Personal Income MoM　预测 0.3 ｜ 实际 0.3 ｜ 前值 0.8　✅ 今日已公布
- 周三 12-23 08:30　【高】GDP 增速 Rate QoQ Final　预测 4.3 ｜ 实际 4.3 ｜ 前值 2.2　✅ 今日已公布
- 周三 12-23 08:30　【高】耐用品订单 Orders MoM　预测 -0.6 ｜ 实际 -1.6 ｜ 前值 0.2　✅ 今日已公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-24 139C ΔOI -5,430（距现价 -1.2%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SOXX---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SOXX  昨收 140.61 → 今开 138.71（-1.3%） | 较昨收变动（含盘初走势） ｜ 今日高 141.22 ｜ 低 138.18

Options: P/C成交量 0.41 | OI比 1.20 | ATM IV 44.6% | Skew 1.9pp | Term 1.03 | ExpMove ±2.3%（近端） | Rank 72%
量化视角： IV 中性（Rank 72%）｜期限结构正常（Term 1.03）｜保护溢价薄（Skew 1.9pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.41×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 1.20×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 12-24（1D）±2.3% ｜ 12-31（8D）±5.3% ｜ 01-08（16D）±6.4% ｜ 01-15（23D）±9.2%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 46,977,514 | GEX Change vs 上次快照 -9,040,396 | Flip: Primary Flip: 132.50（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 97%（带内） ｜ IV 有效性: VALID 493 / LOW 277 / INVALID 352
结构观察区: Primary Flip 132.50（全链重定价，覆盖 97%）
最近结构参考: Flip 132（现价高于该位 6.2%）
量化视角： 正 Gamma（4698万，无历史分位）｜正 Gamma 减弱（904万）｜现价位于 Flip 上方 6.21%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 133（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 132（全链重定价，覆盖 97%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 135.0P — Vol 3,333 | 最新价 $4.40 | OI 6494→9469 (ΔOI +2975张) | ΔOI/Volume 89.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2975张（+45.8% vs前日OI），连续性待观察（方向未知）
12-24 120.0P — Vol 2,924 | 最新价 $0.03 | OI 17804→20138 (ΔOI +2334张) | ΔOI/Volume 79.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2334张（+13.1% vs前日OI），连续性待观察（方向未知）
12-24 130.0P — Vol 1,967 | 最新价 $0.15 | OI 1985→3625 (ΔOI +1640张) | ΔOI/Volume 83.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1640张（+82.6% vs前日OI），连续性待观察（方向未知）
01-15 145.0C — Vol 1,350 | 最新价 $4.75 | OI 2599→3813 (ΔOI +1214张) | ΔOI/Volume 89.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1214张（+46.7% vs前日OI），连续性待观察（方向未知）
01-15 130.0P — Vol 3,046 | 最新价 $3.00 | OI 20348→21513 (ΔOI +1165张) | ΔOI/Volume 38.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1165张（+5.7% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 9,328 张（Put 8,114 / Call 1,214），跨 2 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $2M，买/卖方向不可观测）｜远端彩票/名义（1 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C -2.9k / P +5.1k ｜ Activity MEDIUM △ ｜ 1D
12-31  C +0.2k / P +0.2k ｜ Activity MEDIUM △ ｜ 8D
01-08  C +0.3k / P +0.4k ｜ Activity MEDIUM △ ｜ 16D
01-15  C +1.6k / P +4.6k ｜ Activity MEDIUM △ ｜ 23D

📆 12-24 Forward Structure
存量OI: C 36.8k / P 44.2k，今日变化ΔOI: C -2.9k / P +5.1k，平值价格ATM: C $1.37 / P $1.87 ｜ ATM IV 44.6%，净 delta 敞口 -236k shares
Top ΔOI: C 139 -5,430 ｜ P 130 +1,640
仓位参考: Max Pain 133 ｜ Call Wall 139（-1.2%，弱）（OI 9.6k）
量化解读： 存量 Put 重｜ATM IV 44.6%｜历史 Rank 72%（近端代理）｜IV/RV 0.60×（近似）｜净 delta 敞口 负 236,340 股

12-31（MEDIUM △）Top ΔOI: 140C -448 ｜ 150C +246
12-31（MEDIUM △）仓位参考: Max Pain 140 ｜ Call Wall 145（+3.0%，弱）（OI 3.3k） ｜ Put Wall 135（-4.1%，弱）（OI 4.2k）

01-08（MEDIUM △）Top ΔOI: 150P +94 ｜ 142C +93
01-08（MEDIUM △）仓位参考: Max Pain 140 ｜ Call Wall 145（+3.0%，弱）（OI 0.3k）

01-15（MEDIUM △）Top ΔOI: 135P +2,975 ｜ 145C +1,214
01-15（MEDIUM △）仓位参考: Max Pain 142 ｜ Call Wall 141.67（+0.7%，弱）（OI 72.2k） ｜ Put Wall 140（-0.5%，弱）（OI 32.4k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-23/SOXX_morning.json