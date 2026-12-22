# 期权晚报 2026-12-21（快照 21:35 ET）

📊 市场环境

SPY $731.48 ｜ QQQ $677.99
VIX 17.00 ↓2.2%（5D -30.9%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 40.1（fear）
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
🔴 **事件差分**: 12-24（3D）ATM IV 51.1% vs 12-31 33.8%（差 +17.3pp），覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🔵 **期限 OI 集中**: 01-08 445C ΔOI +86 占该期限总 OI 10.1%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## ISRG---YAHOO

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
ISRG: 今开 418.00 → 收盘 429.90（+2.8%） ｜ 今日高 431.38 ｜ 低 413.94 ｜ 昨收 417.49 → 收盘 429.90（+3.0%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-28，窗口结束前不做对错判定）

Options: P/C成交量 0.27 | OI比 0.62 | ATM IV 51.1% | Skew 12.7pp | Term 0.92 | ExpMove ±2.5%（近端） | Rank 84%
量化视角： IV 历史高位（Rank 84%，期权偏贵）｜期限结构正常（Term 0.92）｜保护溢价显著（Skew 12.7pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.62）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.27×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.62×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-24（3D）±2.5% ｜ 12-31（10D）±4.2% ｜ 01-08（18D）±7.0% ｜ 01-15（25D）±7.9%
   ⇒ IV–VIX Spread: +34.1pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 823,246 | GEX Change vs 上次快照 197,659 | Flip: Primary Flip: 420.20（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 95%（带内） ｜ IV 有效性: VALID 235 / LOW 193 / INVALID 52
结构观察区: Primary Flip 420.20（全链重定价，覆盖 95%）
最近结构参考: Flip 420（现价高于该位 2.3%）
量化视角： 正 Gamma（82万，无历史分位）｜正 Gamma 增强（+20万）｜现价位于 Flip 上方 2.31%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 410（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 420（全链重定价，覆盖 95%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 480.0C — Vol 41 | 最新价 $2.54 | OI 580→1965 (ΔOI +1385张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1385张（+238.8% vs前日OI），连续性待观察（方向未知）
01-15 370.0P — Vol 24 | 最新价 $1.48 | OI 278→668 (ΔOI +390张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增390张（+140.3% vs前日OI），值得跟踪（方向未知）
01-15 230.0P — Vol 2 | 最新价 $0.05 | OI 0→180 (ΔOI +180张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: LOW | 完整度: HIGH
   ⇒ 净增180张（量数据缺失），以日内换手为主
01-15 270.0P — Vol 1 | 最新价 $0.20 | OI 0→112 (ΔOI +112张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: LOW | 完整度: HIGH
   ⇒ 净增112张（量数据缺失），以日内换手为主
01-22 400.0C — Vol 93 | 最新价 $25.70 | OI 0→94 (ΔOI +94张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: LOW | 完整度: HIGH
   ⇒ 净增94张（量数据缺失），以日内换手为主
量化视角： 5 个事件合计 ΔOI ≈ 2,161 张（Put 682 / Call 1,479），跨 2 个期限｜有实质成本保护 1 档（权利金 >$1，买/卖方向不可观测）｜远端彩票/名义（3 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +0.3k / P +0.1k ｜ Activity HIGH ｜ 3D（新行权价 C 71 / P 51）
12-31  C +0.2k / P +39 ｜ Activity HIGH ｜ 10D（新行权价 C 39 / P 50）
01-08  C +0.1k / P +72 ｜ Activity HIGH ｜ 18D（新行权价 C 10 / P 15）
01-15  C +1.6k / P +0.8k ｜ Activity HIGH ｜ 25D（新行权价 C 3）

📆 12-24 Forward Structure
存量OI: C 1.3k / P 0.8k，今日变化ΔOI: C +0.3k / P +0.1k（新行权价 C 71 / P 51），平值价格ATM: C $6.00 / P $4.60 ｜ ATM IV 51.1%，净 delta 敞口 12k shares
Top ΔOI: C 420 +61 ｜ C 435 +41
仓位参考: Max Pain 410 ｜ Call Wall 450（+4.7%，弱）（OI 0.1k） ｜ Put Wall 400（-7.0%，弱）（OI 53）
量化解读： 存量 Call 重｜ATM IV 51.1%｜历史 Rank 84%（近端代理）｜IV/RV 1.83×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 11,614 股

📆 12-31 Forward Structure
存量OI: C 0.7k / P 1.0k，今日变化ΔOI: C +0.2k / P +39（新行权价 C 39 / P 50），平值价格ATM: C $9.03 / P $8.79 ｜ ATM IV 33.8%，净 delta 敞口 5k shares
Top ΔOI: C 465 +41 ｜ C 430 +24 ｜ C 425 +21
仓位参考: Max Pain 420 ｜ Call Wall 450（+4.7%，弱）（OI 69） ｜ Put Wall 400（-7.0%）（OI 0.3k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 33.8%｜历史 Rank 84%（近端代理）｜IV/RV 1.21×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 5,399 股

📆 01-08 Forward Structure
存量OI: C 0.6k / P 0.2k，今日变化ΔOI: C +0.1k / P +72（新行权价 C 10 / P 15），平值价格ATM: C $12.88 / P $17.40 ｜ ATM IV 39.7%，净 delta 敞口 5k shares
Top ΔOI: C 445 +86
仓位参考: Max Pain 410 ｜ Call Wall 445（+3.5%，弱）（OI 87） ｜ Put Wall 400（-7.0%，弱）（OI 12）
量化解读： 存量 Call 重｜ATM IV 39.7%｜历史 Rank 84%（近端代理）｜IV/RV 1.42×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 5,028 股

📆 01-15 Forward Structure
存量OI: C 15.3k / P 11.6k，今日变化ΔOI: C +1.6k / P +0.8k（新行权价 C 3），平值价格ATM: C $17.80 / P $16.30 ｜ ATM IV 43.7%，净 delta 敞口 37k shares
Top ΔOI: C 480 +1,385 ｜ P 370 +390
仓位参考: Max Pain 430 ｜ Call Wall 450（+4.7%，弱）（OI 0.6k） ｜ Put Wall 400（-7.0%，弱）（OI 0.8k）
量化解读： 存量 Call 重｜ATM IV 43.7%｜历史 Rank 84%（近端代理）｜IV/RV 1.56×（近似）｜净 delta 敞口 正 37,454 股

📅 事件差分（观察，非因果）: 12-24（3D）ATM IV 51.1% vs 12-31 33.8%（差 +17.3pp）——覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-21/ISRG_evening.json