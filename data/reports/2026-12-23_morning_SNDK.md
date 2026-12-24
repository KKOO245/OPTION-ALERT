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
🟡 **事件差分**: 12-24 ATM IV 82.4% vs 12-31 70.7%（差 +11.7pp）
   ⇒ 覆盖事件的期限隐含波动相对相邻期限偏高（观察，非因果）
🟡 **近现价集中开仓**: 12-24 85P ΔOI +1,984（距现价 -0.3%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SNDK---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SNDK  昨收 86.34 → 今开 84.84（-1.7%） | 较昨收变动（含盘初走势） ｜ 今日高 86.39 ｜ 低 84.35

Options: P/C成交量 0.47 | OI比 0.54 | ATM IV 82.4% | Skew -1.9pp | Term 0.97 | ExpMove ±3.6%（近端） | Rank 35%
量化视角： IV 中性（Rank 35%）｜期限结构正常（Term 0.97）｜Put 保护异常便宜（Skew -1.9pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.54）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.47×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.54×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-24（1D）±3.6% ｜ 12-31（8D）±8.1% ｜ 01-08（16D）±13.2% ｜ 01-15（23D）±16.3%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 6,907,337 | GEX Change vs 上次快照 -1,286,711 | Flip: Primary Flip: 84.36（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 650 / LOW 505 / INVALID 411
结构观察区: Primary Flip 84.36（全链重定价，覆盖 99%）
最近结构参考: Flip 84（现价高于该位 1.1%）
量化视角： 正 Gamma（691万，无历史分位）｜正 Gamma 减弱（129万）｜现价位于 Flip 上方 1.09%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 88（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 84（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 90.0C — Vol 11,391 | 最新价 $5.90 | OI 12029→17557 (ΔOI +5528张) | ΔOI/Volume 48.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5528张（+46.0% vs前日OI），连续性待观察（方向未知）
12-31 84.0P — Vol 5,816 | 最新价 $2.95 | OI 79→5590 (ΔOI +5511张) | ΔOI/Volume 94.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5511张（+6975.9% vs前日OI），连续性待观察（方向未知）
12-24 85.0P — Vol 7,080 | 最新价 $1.52 | OI 3109→5093 (ΔOI +1984张) | ΔOI/Volume 28.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1984张（+63.8% vs前日OI），连续性待观察（方向未知）
12-24 84.0P — Vol 3,041 | 最新价 $1.16 | OI 487→2172 (ΔOI +1685张) | ΔOI/Volume 55.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1685张（+346.0% vs前日OI），连续性待观察（方向未知）
12-24 86.0C — Vol 6,030 | 最新价 $2.30 | OI 86→1642 (ΔOI +1556张) | ΔOI/Volume 25.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1556张（+1809.3% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 16,264 张（Put 9,180 / Call 7,084），跨 3 个期限｜近端保护（3 档，距现价 ≤5%，权利金合计约 $2M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +8.5k / P +3.8k ｜ Activity HIGH ｜ 1D
12-31  C +7.2k / P +9.2k ｜ Activity MEDIUM △ ｜ 8D
01-08  C +1.9k / P +1.2k ｜ Activity MEDIUM △ ｜ 16D
01-15  C +5.3k / P -17.9k ｜ Activity MEDIUM △ ｜ 23D

📆 12-24 Forward Structure
存量OI: C 137.2k / P 73.4k，今日变化ΔOI: C +8.5k / P +3.8k，平值价格ATM: C $1.70 / P $1.40 ｜ ATM IV 82.4%，净 delta 敞口 356k shares
Top ΔOI: P 85 +1,984 ｜ P 84 +1,685 ｜ C 86 +1,556
仓位参考: Max Pain 88 ｜ Call Wall 90（+5.5%，弱）（OI 9.9k） ｜ Put Wall 85（-0.3%，弱）（OI 5.1k）
量化解读： 存量 Call 重｜ATM IV 82.4%｜历史 Rank 35%（近端代理）｜IV/RV 0.82×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 355,963 股

12-31（MEDIUM △）Top ΔOI: 84P +5,511 ｜ 85C +1,491
12-31（MEDIUM △）仓位参考: Max Pain 89 ｜ Call Wall 92（+7.9%，弱）（OI 8.8k） ｜ Put Wall 88.75（+4.1%）（OI 8.6k）

01-08（MEDIUM △）Top ΔOI: 70C +562 ｜ 85P +265
01-08（MEDIUM △）仓位参考: Max Pain 90 ｜ Call Wall 90（+5.5%，弱）（OI 1.6k） ｜ Put Wall 80（-6.2%，弱）（OI 2.1k）

01-15（MEDIUM △）Top ΔOI: 150P -10,469 ｜ 90C +5,528
01-15（MEDIUM △）仓位参考: Max Pain 95 ｜ Call Wall 88.75（+4.1%，弱）（OI 23.3k） ｜ Put Wall 87.5（+2.6%，弱）（OI 23.2k）

📅 事件差分（观察，非因果）: 12-24（1D）ATM IV 82.4% vs 12-31 70.7%（差 +11.7pp）——覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-23/SNDK_morning.json