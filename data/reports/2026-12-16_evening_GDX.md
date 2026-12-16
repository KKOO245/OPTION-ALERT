# 期权晚报 2026-12-16（快照 16:40 ET）

📊 市场环境

SPY $696.15 ｜ QQQ $638.94
VIX 23.77 ↓6.4%（5D +14.7%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 22.6（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-16 21:40） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-16 08:30　【高】零售销售 MoM　预测 0 ｜ 实际 0 ｜ 前值 0.3　✅ 今日已公布
- 周四 12-17 08:30　【高】新屋开工　预测 1.254 ｜ 实际 待公布 ｜ 前值 1.309
- 周四 12-17 08:30　【高】建筑许可 Prel　预测 1.31 ｜ 实际 待公布 ｜ 前值 1.295

🔍 重点速览
🟡 **事件差分**: 12-18 ATM IV 56.1% vs 12-21 42.3%（差 +13.8pp）
   ⇒ 覆盖事件的期限隐含波动相对相邻期限偏高（观察，非因果）
🟡 **近现价集中开仓**: 12-18 78C ΔOI +1,062（距现价 +2.9%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-21 80C ΔOI +1,630 占该期限总 OI 33.8%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## GDX---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
GDX: 今开 76.71 → 收盘 75.78（-1.2%） ｜ 今日高 76.25 ｜ 低 74.21 ｜ 昨收 76.47 → 收盘 75.78（-0.9%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-23，窗口结束前不做对错判定）

Options: P/C成交量 0.83 | OI比 0.61 | ATM IV 55.3% | Skew 111.2pp | Term 0.82 | ExpMove ±3.0%（近端） | Rank 87%
量化视角： IV 历史高位（Rank 87%，期权偏贵）｜期限结构倒挂（Term 0.82，近月 IV 高于远月）｜保护溢价显著（Skew 111.2pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.61）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.83×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.61×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-18（2D）±3.0% ｜ 12-21（5D）±4.3% ｜ 12-23（7D）±5.2% ｜ 12-24（8D）±5.5%
   ⇒ IV–VIX Spread: +31.5pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -111,467,608 | GEX Change vs 上次快照 16,127,626 | Flip: Primary Flip: 78.97（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 87%（带内） ｜ IV 有效性: VALID 571 / LOW 282 / INVALID 535
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 78.97（全链重定价，覆盖 87%）
Put Wall 75（现价高于该位 1.0%）
最近结构参考: Put Wall 75（现价高于该位 1.0%）
量化视角： 负 Gamma（1.11亿，无历史分位）｜负 Gamma 缓解（+1613万）｜现价位于 Flip 下方 4.04%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 75（Put Wall）；上方 76（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 79（全链重定价，覆盖 87%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 78.0C — Vol 1,158 | 最新价 $1.12 | OI 1058→2070 (ΔOI +1012张) | ΔOI/Volume 87.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1012张（+95.7% vs前日OI），连续性待观察（方向未知）
12-31 80.0C — Vol 100 | 最新价 $1.46 | OI 483→1491 (ΔOI +1008张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1008张（+208.7% vs前日OI），连续性待观察（方向未知）
量化视角： 2 个事件合计 ΔOI ≈ 2,020 张（Put 0 / Call 2,020），跨 2 个期限——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-18  C +3.2k / P -3.0k ｜ Activity HIGH ｜ 2D
12-21  C +1.7k / P +35 ｜ Activity HIGH ｜ 5D
12-23  C +54 / P +60 ｜ Activity MEDIUM △ ｜ 7D
12-24  C +1.0k / P +0.1k ｜ Activity HIGH ｜ 8D

📆 12-18 Forward Structure
存量OI: C 460.8k / P 387.9k，今日变化ΔOI: C +3.2k / P -3.0k，平值价格ATM: C $1.15 / P $1.12 ｜ ATM IV 56.1%，净 delta 敞口 298k shares
Top ΔOI: P 80 -1,958 ｜ C 78 +1,062
仓位参考: Max Pain 80 ｜ Call Wall 80（+5.6%，弱）（OI 29.5k） ｜ Put Wall 75（-1.0%，弱）（OI 60.5k）
量化解读： 存量 Call 重｜ATM IV 56.1%｜历史 Rank 87%（近端代理）｜IV/RV 1.26×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 297,636 股

📆 12-21 Forward Structure
存量OI: C 3.4k / P 1.5k，今日变化ΔOI: C +1.7k / P +35，平值价格ATM: C $1.40 / P $1.85 ｜ ATM IV 42.3%，净 delta 敞口 18k shares
Top ΔOI: C 80 +1,630 ｜ P 76 +26 ｜ C 81 +10
仓位参考: Max Pain 80 ｜ Call Wall 80（+5.6%）（OI 1.7k） ｜ Put Wall 74（-2.3%，弱）（OI 0.5k）
量化解读： 存量 Call 重｜ATM IV 42.3%｜历史 Rank 87%（近端代理）｜IV/RV 0.95×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 18,484 股

12-23（MEDIUM △）Top ΔOI: 80P +44 ｜ 82C +22
12-23（MEDIUM △）仓位参考: Max Pain 80 ｜ Call Wall 80（+5.6%，弱）（OI 83） ｜ Put Wall 80（+5.6%）（OI 46）

📆 12-24 Forward Structure
存量OI: C 22.5k / P 7.2k，今日变化ΔOI: C +1.0k / P +0.1k，平值价格ATM: C $1.85 / P $2.35 ｜ ATM IV 46.4%，净 delta 敞口 8k shares
Top ΔOI: C 80 +133 ｜ C 76 +88
仓位参考: Max Pain 78 ｜ Put Wall 75（-1.0%，弱）（OI 0.8k）
量化解读： 存量 Call 重｜ATM IV 46.4%｜历史 Rank 87%（近端代理）｜IV/RV 1.04×（近似）｜净 delta 敞口 正 7,910 股

📅 事件差分（观察，非因果）: 12-18（2D）ATM IV 56.1% vs 12-21 42.3%（差 +13.8pp）——覆盖 零售销售 MoM、新屋开工、建筑许可 Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location near_put_concentration | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-16/GDX_evening.json