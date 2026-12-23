# 期权晨报 2026-12-23（快照 10:21 ET）

📊 市场环境

SPY $729.81 ｜ QQQ $671.74
VIX 16.75 ↓1.5%（5D -34.1%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 50.8（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-11-26 01:05） —— 已自动降级 ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-23 08:30　【高】Personal Spending MoM　预测 0.3 ｜ 实际 0.4 ｜ 前值 0.2　✅ 今日已公布
- 周三 12-23 08:30　【高】PCE 物价 Price Index MoM　预测 0.2 ｜ 实际 0.2 ｜ 前值 0.3　✅ 今日已公布
- 周三 12-23 08:30　【高】Personal Income MoM　预测 0.3 ｜ 实际 0.3 ｜ 前值 0.8　✅ 今日已公布
- 周三 12-23 08:30　【高】GDP 增速 Rate QoQ Final　预测 4.3 ｜ 实际 4.3 ｜ 前值 2.2　✅ 今日已公布
- 周三 12-23 08:30　【高】耐用品订单 Orders MoM　预测 -0.6 ｜ 实际 -1.6 ｜ 前值 0.2　✅ 今日已公布

🔍 重点速览
🟡 **事件差分**: 12-24 ATM IV 42.7% vs 12-31 30.0%（差 +12.6pp）
   ⇒ 覆盖事件的期限隐含波动相对相邻期限偏高（观察，非因果）
🟡 **近现价集中开仓**: 12-24 156P ΔOI +185（距现价 +0.9%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 01-08 160C ΔOI -246 占该期限总 OI 13.4%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## XBI---YAHOO

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
XBI  昨收 155.50 → 今开 156.00（+0.3%） | 较昨收变动（含盘初走势） ｜ 今日高 156.91 ｜ 低 154.29

Options: P/C成交量 0.83 | OI比 1.84 | ATM IV 42.7% | Skew -25.6pp | Term 0.64 | ExpMove ±1.3%（近端） | Rank 87%
量化视角： IV 历史高位（Rank 87%，期权偏贵）｜期限结构倒挂（Term 0.64，近月 IV 高于远月）｜Put 保护异常便宜（Skew -25.6pp，Put IV < Call IV）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.83×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 1.84×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 12-24（1D）±1.3% ｜ 12-31（8D）±3.0% ｜ 01-08（16D）±5.0% ｜ 01-15（23D）±5.9%
   ⇒ IV–VIX Spread: +25.9pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -9,149,247 | GEX Change vs 上次快照 -1,196,114 | Flip: Primary Flip: 159.17（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 95%（带内） ｜ IV 有效性: VALID 312 / LOW 157 / INVALID 54
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 159.17（全链重定价，覆盖 95%）
Put Wall 150（弱结构｜现价高于该位 3.1%）
最近结构参考: Flip 159（现价低于该位 2.8%）
量化视角： 负 Gamma（915万，无历史分位）｜负 Gamma 加深（120万）｜现价位于 Flip 下方 2.84%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 150（Put Wall，弱结构）；上方 158（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 159（全链重定价，覆盖 95%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 159.0P — Vol 290 | 最新价 $5.61 | OI 54→344 (ΔOI +290张) | ΔOI/Volume 100.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增290张（+537.0% vs前日OI），连续性待观察（方向未知）
12-24 156.0P — Vol 207 | 最新价 $0.99 | OI 38→223 (ΔOI +185张) | ΔOI/Volume 89.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增185张（+486.8% vs前日OI），连续性待观察（方向未知）
12-31 160.0C — Vol 96 | 最新价 $0.89 | OI 71→203 (ΔOI +132张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增132张（+185.9% vs前日OI），值得跟踪（方向未知）
01-15 145.0C — Vol 14 | 最新价 $11.78 | OI 290→300 (ΔOI +10张) | ΔOI/Volume 71.4% | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增10张（+3.5% vs前日OI），值得跟踪（方向未知）
01-22 164.0C — Vol 49 | 最新价 $3.74 | OI 7→16 (ΔOI +9张) | ΔOI/Volume 18.4% | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增9张（+128.6% vs前日OI），值得跟踪（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 626 张（Put 475 / Call 151），跨 4 个期限｜近端保护（2 档，距现价 ≤5%，权利金合计约 $0M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +6 / P -0.3k ｜ Activity MEDIUM △ ｜ 1D
12-31  C +0.1k / P +7 ｜ Activity MEDIUM △ ｜ 8D
01-08  C -0.2k / P +5 ｜ Activity MEDIUM △ ｜ 16D
01-15  C -3 / P -0.4k ｜ Activity MEDIUM △ ｜ 23D

📆 12-24 Forward Structure
存量OI: C 3.6k / P 6.6k，今日变化ΔOI: C +6 / P -0.3k，平值价格ATM: C $1.50 / P $0.48 ｜ ATM IV 42.7%，净 delta 敞口 32k shares
Top ΔOI: P 158 -527 ｜ P 156 +185
仓位参考: Max Pain 158 ｜ Call Wall 160（+3.5%）（OI 0.9k） ｜ Put Wall 158（+2.2%）（OI 3.3k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 42.7%｜历史 Rank 87%（近端代理）｜IV/RV 1.77×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 32,480 股

12-31（MEDIUM △）Top ΔOI: 160C +132 ｜ 153P +4
12-31（MEDIUM △）仓位参考: Max Pain 160 ｜ Call Wall 160（+3.5%，弱）（OI 0.2k） ｜ Put Wall 155（+0.2%，弱）（OI 0.6k）

01-08（MEDIUM △）Top ΔOI: 160C -246 ｜ 144P +4
01-08（MEDIUM △）仓位参考: Max Pain 158 ｜ Call Wall 160（+3.5%）（OI 0.3k） ｜ Put Wall 155（+0.2%，弱）（OI 0.1k）

01-15（MEDIUM △）Top ΔOI: 155P -700 ｜ 159P +290
01-15（MEDIUM △）仓位参考: Max Pain 150 ｜ Put Wall 150（-3.0%，弱）（OI 7.7k）

📅 事件差分（观察，非因果）: 12-24（1D）ATM IV 42.7% vs 12-31 30.0%（差 +12.6pp）——覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 1（? put_buy_confirmation）
验证状态: N=126 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=126）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-23/XBI_morning.json