# 期权晨报 2026-12-23（快照 10:21 ET）

📊 市场环境

SPY $729.81 ｜ QQQ $671.71
VIX 16.75 ↓1.5%（5D -34.1%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 50.8（neutral）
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
🔴 **事件差分**: 12-24（1D）ATM IV 100.8% vs 12-31 83.7%（差 +17.1pp），覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-31 61C ΔOI +10,114（距现价 +2.1%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## MSTR---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
MSTR  昨收 61.51 → 今开 60.99（-0.8%） | 较昨收变动（含盘初走势） ｜ 今日高 61.15 ｜ 低 58.44

Options: P/C成交量 0.60 | OI比 0.63 | ATM IV 100.8% | Skew -5.2pp | Term 0.91 | ExpMove ±4.6%（近端） | Rank 77%
量化视角： IV 历史高位（Rank 77%，期权偏贵）｜期限结构正常（Term 0.91）｜Put 保护异常便宜（Skew -5.2pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.63）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.60×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.63×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-24（1D）±4.6% ｜ 12-31（8D）±10.6% ｜ 01-08（16D）±16.3% ｜ 01-15（23D）±18.2%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 64,233,291 | GEX Change vs 上次快照 -1,816,488 | Flip: Primary Flip: 56.41（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 98%（带内） ｜ IV 有效性: VALID 511 / LOW 200 / INVALID 281
结构观察区: Primary Flip 56.41（全链重定价，覆盖 98%）
Call Wall 60（弱结构｜现价低于该位 0.4%）
最近结构参考: Call Wall 60（现价低于该位 0.4%）
量化视角： 正 Gamma（6423万，无历史分位）｜正 Gamma 减弱（182万）｜现价位于 Flip 上方 5.96%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 57（MaxPain，仅结算参考）；上方 60（Call Wall，弱结构）。
• Gamma 区域：切换参考 56（全链重定价，覆盖 98%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 61.0C — Vol 10,478 | 最新价 $3.85 | OI 367→10481 (ΔOI +10114张) | ΔOI/Volume 96.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增10114张（+2755.9% vs前日OI），连续性待观察（方向未知）
12-31 54.0P — Vol 6,178 | 最新价 $1.06 | OI 320→6465 (ΔOI +6145张) | ΔOI/Volume 99.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6145张（+1920.3% vs前日OI），连续性待观察（方向未知）
01-15 70.0C — Vol 7,887 | 最新价 $3.03 | OI 8930→14612 (ΔOI +5682张) | ΔOI/Volume 72.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5682张（+63.6% vs前日OI），连续性待观察（方向未知）
12-31 64.0C — Vol 5,261 | 最新价 $2.54 | OI 164→5102 (ΔOI +4938张) | ΔOI/Volume 93.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4938张（+3011.0% vs前日OI），连续性待观察（方向未知）
01-15 45.0P — Vol 7,442 | 最新价 $0.98 | OI 16266→21073 (ΔOI +4807张) | ΔOI/Volume 64.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4807张（+29.6% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 31,686 张（Put 10,952 / Call 20,734），跨 2 个期限｜有实质成本保护 1 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C -5.1k / P -2.8k ｜ Activity MEDIUM △ ｜ 1D
12-31  C +28.7k / P +19.9k ｜ Activity HIGH ｜ 8D
01-08  C +2.8k / P +10.8k ｜ Activity HIGH ｜ 16D
01-15  C +10.5k / P +9.1k ｜ Activity MEDIUM △ ｜ 23D

📆 12-24 Forward Structure
存量OI: C 218.9k / P 138.1k，今日变化ΔOI: C -5.1k / P -2.8k，平值价格ATM: C $1.25 / P $1.48 ｜ ATM IV 100.8%，净 delta 敞口 -995k shares
Top ΔOI: C 54 -8,107 ｜ P 54 -2,779
仓位参考: Max Pain 57 ｜ Call Wall 60（+0.4%，弱）（OI 32.5k） ｜ Put Wall 55（-8.0%，弱）（OI 12.8k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 100.8%｜历史 Rank 77%（近端代理）｜IV/RV 1.07×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 994,532 股

📆 12-31 Forward Structure
存量OI: C 77.1k / P 138.6k，今日变化ΔOI: C +28.7k / P +19.9k，平值价格ATM: C $2.97 / P $3.35 ｜ ATM IV 83.7%，净 delta 敞口 675k shares
Top ΔOI: C 61 +10,114 ｜ P 54 +6,145 ｜ C 64 +4,938
仓位参考: Max Pain 61 ｜ Call Wall 65（+8.8%，弱）（OI 14.9k） ｜ Put Wall 58（-3.0%，弱）（OI 9.4k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 83.7%｜历史 Rank 77%（近端代理）｜IV/RV 0.89×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 674,992 股

📆 01-08 Forward Structure
存量OI: C 22.3k / P 50.1k，今日变化ΔOI: C +2.8k / P +10.8k，平值价格ATM: C $4.99 / P $4.75 ｜ ATM IV 90.3%，净 delta 敞口 -130k shares
Top ΔOI: P 54 +2,305 ｜ P 56 +1,500 ｜ P 55 +1,260
仓位参考: Max Pain 65 ｜ Call Wall 65（+8.8%）（OI 6.2k） ｜ Put Wall 55（-8.0%，弱）（OI 3.5k）
量化解读： 存量 Put 重｜ATM IV 90.3%｜历史 Rank 77%（近端代理）｜IV/RV 0.96×（近似）｜净 delta 敞口 负 129,944 股

01-15（MEDIUM △）Top ΔOI: 70C +5,682 ｜ 45P +4,807
01-15（MEDIUM △）仓位参考: Max Pain 75 ｜ Call Wall 60（+0.4%，弱）（OI 8.8k） ｜ Put Wall 60（+0.4%，弱）（OI 10.9k）

📅 事件差分（观察，非因果）: 12-24（1D）ATM IV 100.8% vs 12-31 83.7%（差 +17.1pp）——覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-23/MSTR_morning.json