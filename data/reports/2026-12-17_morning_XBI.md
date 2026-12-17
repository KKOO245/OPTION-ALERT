# 期权晨报 2026-12-17（快照 10:20 ET）

📊 市场环境

SPY $716.39 ｜ QQQ $662.96
VIX 21.35 ↓10.2%（5D -18.6%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 31.6（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-11-26 01:05） —— 已自动降级 ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周四 12-17 08:30　【高】新屋开工　预测 1.254 ｜ 实际 1.191 ｜ 前值 1.282　✅ 今日已公布
- 周四 12-17 08:30　【高】建筑许可 Prel　预测 1.31 ｜ 实际 1.191 ｜ 前值 1.295　✅ 今日已公布

🔍 重点速览
🔴 **Gamma Regime 切换**: NEGATIVE → POSITIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）
🟡 **近现价集中开仓**: 12-18 154P ΔOI +2,715（距现价 -4.0%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## XBI---YAHOO

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
XBI  昨收 156.50 → 今开 159.30（+1.8%） | 较昨收变动（含盘初走势） ｜ 今日高 161.20 ｜ 低 158.50

Options: P/C成交量 4.03 | OI比 0.60 | ATM IV 44.4% | Skew 25.2pp | Term 0.75 | ExpMove ±1.9%（近端） | Rank 90%
量化视角： IV 历史高位（Rank 90%，期权偏贵）｜期限结构倒挂（Term 0.75，近月 IV 高于远月）｜保护溢价显著（Skew 25.2pp，Put 明显贵于 Call）｜⚠️ 重点观察：存量 Call 重（OI比 0.60）+ 当日成交偏 Put（P/C量 4.03）——结构背离，买/卖方向不可观测——观察点，非方向信号
   ⇒ Put/Call Volume: 4.03×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 0.60×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-18（1D）±1.9% ｜ 12-24（7D）±3.2% ｜ 12-31（14D）±5.3% ｜ 01-08（22D）±7.5%
   ⇒ IV–VIX Spread: +23.0pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) nan | GEX Change vs 上次快照 nan | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 待盘点 ｜ IV 有效性: VALID 436 / LOW 198 / INVALID 65
结构观察区: NO_CROSS
Put Wall 150（弱结构｜现价高于该位 6.9%）
最近结构参考: Put Wall 150（现价高于该位 6.9%）
量化视角： 正 Gamma（nan万，无历史分位）｜GEX 变化（nan万）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 150（Put Wall，弱结构） / 145（MaxPain，仅结算参考）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 154.0P — Vol 18 | 最新价 $1.54 | OI 223→2938 (ΔOI +2715张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2715张（+1217.5% vs前日OI），连续性待观察（方向未知）
12-31 162.0P — Vol 142 | 最新价 $7.30 | OI 70→157 (ΔOI +87张) | ΔOI/Volume 61.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增87张（+124.3% vs前日OI），连续性待观察（方向未知）
12-24 140.0P — Vol 2 | 最新价 $0.09 | OI 294→362 (ΔOI +68张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增68张（+23.1% vs前日OI），值得跟踪（方向未知）
12-24 157.0P — Vol 77 | 最新价 $2.86 | OI 6→74 (ΔOI +68张) | ΔOI/Volume 88.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增68张（+1133.3% vs前日OI），连续性待观察（方向未知）
12-18 163.0C — Vol 161 | 最新价 $0.14 | OI 527→586 (ΔOI +59张) | ΔOI/Volume 36.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增59张（+11.2% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 2,997 张（Put 2,938 / Call 59），跨 3 个期限｜近端保护（3 档，距现价 ≤5%，权利金合计约 $1M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-18  C +0.1k / P +2.7k ｜ Activity HIGH ｜ 1D
12-24  C +1 / P +0.1k ｜ Activity MEDIUM △ ｜ 7D
12-31  C +18 / P +87 ｜ Activity MEDIUM △ ｜ 14D
01-08  C +0 / P +0 ｜ Activity LOW ｜ 22D

📆 12-18 Forward Structure
存量OI: C 176.0k / P 105.8k，今日变化ΔOI: C +0.1k / P +2.7k，平值价格ATM: C $1.39 / P $1.60 ｜ ATM IV 44.4%，净 delta 敞口 -21k shares
Top ΔOI: P 154 +2,715 ｜ C 163 +59 ｜ C 162 +50
仓位参考: Max Pain 145 ｜ Put Wall 150（-6.5%，弱）（OI 5.4k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 44.4%｜历史 Rank 90%（近端代理）｜IV/RV 1.42×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 20,505 股

12-24（MEDIUM △）Top ΔOI: 157P +68 ｜ 175C +1
12-24（MEDIUM △）仓位参考: Max Pain 155 ｜ Call Wall 155（-3.4%，弱）（OI 0.3k） ｜ Put Wall 160（-0.3%，弱）（OI 0.1k）

12-31（MEDIUM △）Top ΔOI: 162P +87 ｜ 166C +18
12-31（MEDIUM △）仓位参考: Max Pain 160 ｜ Put Wall 150（-6.5%，弱）（OI 0.3k）

01-08（Activity LOW）仓位参考: Max Pain 158 ｜ Call Wall 170（+6.0%，弱）（OI 50） ｜ Put Wall 150（-6.5%，弱）（OI 26）

📅 事件差分（观察，非因果）: 12-18（1D）ATM IV 44.4% vs 12-24 39.1%（差 +5.3pp）——覆盖 新屋开工、建筑许可 Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location ? | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 3 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-17/XBI_morning.json