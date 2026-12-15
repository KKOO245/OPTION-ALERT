# 期权晚报 2026-12-15（快照 16:40 ET）

📊 市场环境

SPY $688.57 ｜ QQQ $626.53
VIX 25.40 ↑3.2%（5D +16.4%） ｜ Vol Regime: STRESS
CNN 恐惧贪婪 22.1（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-15 21:40） ｜ ΔOI 口径：基准重建（中间有数据缺口，ΔOI 不计算）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周二 12-15 08:30　【高】PPI 生产者物价 MoM　预测 -0.2 ｜ 实际 -0.1 ｜ 前值 0.1　✅ 今日已公布
- 周三 12-16 08:30　【高】零售销售 MoM　预测 0 ｜ 实际 待公布 ｜ 前值 0.2
- 周四 12-17 08:30　【高】新屋开工　预测 1.253 ｜ 实际 待公布 ｜ 前值 1.309
- 周四 12-17 08:30　【高】建筑许可 Prel　预测 1.315 ｜ 实际 待公布 ｜ 前值 1.295

🔍 重点速览
🔴 **Vol Regime 升档**: ELEVATED → STRESS（vol_regime_v1）
   ⇒ 波动环境升档仅作环境标签，不判方向、不参与 Gate


## SPCX---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SPCX: 今开 146.93 → 收盘 149.25（+1.6%） ｜ 今日高 150.38 ｜ 低 145.81 ｜ 昨收 146.95 → 收盘 149.25（+1.6%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.55 | OI比 0.93 | ATM IV 55.7% | Skew 2.7pp | Term 1.00 | ExpMove ±2.4%（近端） | Rank 39%
量化视角： IV 中性（Rank 39%）｜期限结构正常（Term 1.00）｜保护溢价中性（Skew 2.7pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.55×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.93×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-16（1D）±2.4% ｜ 12-18（3D）±0.1% ｜ 12-21（6D）±5.1% ｜ 12-23（8D）±5.9%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 174,005,253 | GEX Change vs 上次快照 -1,331,343 | Flip: Primary Flip: 139.88（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 718 / LOW 202 / INVALID 1494
结构观察区: Primary Flip 139.88（全链重定价，覆盖 99%）
Call Wall 150（弱结构｜现价低于该位 0.5%）
最近结构参考: Call Wall 150（现价低于该位 0.5%）
量化视角： 正 Gamma（1.74亿，无历史分位）｜正 Gamma 减弱（133万）｜现价位于 Flip 上方 6.70%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 145（MaxPain，仅结算参考）；上方 150（Call Wall，弱结构）。
• Gamma 区域：切换参考 140（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 157.5C — Vol 4,913 | 最新价 $0.56 | OI 803→10424 (ΔOI +9621张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9621张（+1198.1% vs前日OI），连续性待观察（方向未知）
12-18 155.0C — Vol 14,199 | 最新价 $0.95 | OI 26002→35609 (ΔOI +9607张) | ΔOI/Volume 67.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9607张（+37.0% vs前日OI），连续性待观察（方向未知）
12-18 55.0P — Vol 1 | 最新价 $0.01 | OI 3798→13298 (ΔOI +9500张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9500张（+250.1% vs前日OI），连续性待观察（方向未知）
12-18 148.0C — Vol 6,164 | 最新价 $3.20 | OI 316→6643 (ΔOI +6327张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6327张（+2002.2% vs前日OI），连续性待观察（方向未知）
01-15 110.0P — Vol 5,588 | 最新价 $0.65 | OI 39099→44889 (ΔOI +5790张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增5790张（+14.8% vs前日OI），值得跟踪（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 40,845 张（Put 15,290 / Call 25,555），跨 2 个期限｜远端彩票/名义（2 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-16  C N/A / P N/A ｜ Activity N/A ｜ 1D
12-18  C N/A / P N/A ｜ Activity N/A ｜ 3D
12-21  C N/A / P N/A ｜ Activity N/A ｜ 6D
12-23  C N/A / P N/A ｜ Activity N/A ｜ 8D
※ ΔOI 口径：基准重建（中间有数据缺口，ΔOI 不计算） —— 上次可用快照为 2026-12-11，中间缺 1 个交易日；ΔOI 是 2 天累计值而非日环比，不出数

📆 12-16 Forward Structure
存量OI: C 33.0k / P 30.8k，今日变化ΔOI: 不计算（基准重建，见上方口径说明），平值价格ATM: C $1.92 / P $1.63 ｜ ATM IV 55.7%
仓位参考: Max Pain 145 ｜ Call Wall 155（+3.9%，弱）（OI 4.7k） ｜ Put Wall 140（-6.2%，弱）（OI 2.5k）
量化解读： 存量两侧均衡｜ATM IV 55.7%｜历史 Rank 39%（近端代理）｜IV/RV 1.19×（近似）｜期限倒挂（近端 IV > 远月）

12-18（Activity LOW）仓位参考: Max Pain 140 ｜ Call Wall 150（+0.5%，弱）（OI 74.4k） ｜ Put Wall 135（-9.5%，弱）（OI 29.3k）

12-21（Activity LOW）仓位参考: Max Pain 139 ｜ Call Wall 139（-6.9%）（OI 9.3k） ｜ Put Wall 144（-3.5%，弱）（OI 0.8k）

12-23（Activity LOW）仓位参考: Max Pain 145 ｜ Call Wall 150（+0.5%）（OI 0.7k） ｜ Put Wall 145（-2.8%）（OI 4.8k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-15/SPCX_evening.json