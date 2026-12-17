# 期权晨报 2026-12-17（快照 10:20 ET）

📊 市场环境

SPY $712.07 ｜ QQQ $658.53
VIX 21.35 ↓10.2%（5D -18.6%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 30.5（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-17 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周四 12-17 08:30　【高】新屋开工　预测 1.254 ｜ 实际 1.191 ｜ 前值 1.282　✅ 今日已公布
- 周四 12-17 08:30　【高】建筑许可 Prel　预测 1.31 ｜ 实际 1.191 ｜ 前值 1.295　✅ 今日已公布

🔍 重点速览
🔴 **事件差分**: 12-18（1D）ATM IV 61.4% vs 12-21 44.6%（差 +16.8pp），覆盖 新屋开工、建筑许可 Prel
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-18 80C ΔOI -14,031（距现价 +4.3%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## GDX---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
GDX  昨收 75.78 → 今开 76.58（+1.1%） | 较昨收变动（含盘初走势） ｜ 今日高 77.29 ｜ 低 76.08

Options: P/C成交量 0.35 | OI比 0.89 | ATM IV 61.4% | Skew -5.8pp | Term 0.72 | ExpMove ±3.9%（近端） | Rank 94%
量化视角： IV 历史高位（Rank 94%，期权偏贵）｜期限结构倒挂（Term 0.72，近月 IV 高于远月）｜Put 保护异常便宜（Skew -5.8pp，Put IV < Call IV）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.35×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.89×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-18（1D）±3.9% ｜ 12-21（4D）±5.1% ｜ 12-23（6D）±7.4% ｜ 12-24（7D）±5.1%
   ⇒ IV–VIX Spread: +40.0pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -109,574,633 | GEX Change vs 上次快照 1,892,975 | Flip: Primary Flip: 79.16（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 86%（带内） ｜ IV 有效性: VALID 617 / LOW 270 / INVALID 429
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 79.16（全链重定价，覆盖 86%）
Put Wall 75（现价高于该位 2.3%）
最近结构参考: Put Wall 75（现价高于该位 2.3%）
量化视角： 负 Gamma（1.10亿，无历史分位）｜负 Gamma 缓解（+189万）｜现价位于 Flip 下方 3.08%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 75（Put Wall）；上方 80（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 79（全链重定价，覆盖 86%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 79.5C — Vol 5,499 | 最新价 $0.25 | OI 75→5112 (ΔOI +5037张) | ΔOI/Volume 91.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5037张（+6716.0% vs前日OI），连续性待观察（方向未知）
12-18 76.5C — Vol 2,493 | 最新价 $1.27 | OI 259→2513 (ΔOI +2254张) | ΔOI/Volume 90.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2254张（+870.3% vs前日OI），连续性待观察（方向未知）
12-18 73.0P — Vol 3,283 | 最新价 $0.41 | OI 11734→13951 (ΔOI +2217张) | ΔOI/Volume 67.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2217张（+18.9% vs前日OI），连续性待观察（方向未知）
12-18 78.5C — Vol 2,364 | 最新价 $0.39 | OI 118→2291 (ΔOI +2173张) | ΔOI/Volume 91.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2173张（+1841.5% vs前日OI），连续性待观察（方向未知）
01-15 100.0C — Vol 2,257 | 最新价 $0.10 | OI 41834→43923 (ΔOI +2089张) | ΔOI/Volume 92.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2089张（+5.0% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 13,770 张（Put 2,217 / Call 11,553），跨 2 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-18  C -26.8k / P -3.1k ｜ Activity MEDIUM △ ｜ 1D
12-21  C +51 / P +0.3k ｜ Activity MEDIUM △ ｜ 4D
12-23  C +31 / P +37 ｜ Activity MEDIUM △ ｜ 6D
12-24  C +0.8k / P +1.3k ｜ Activity MEDIUM △ ｜ 7D

📆 12-18 Forward Structure
存量OI: C 434.0k / P 384.7k，今日变化ΔOI: C -26.8k / P -3.1k，平值价格ATM: C $1.15 / P $1.85 ｜ ATM IV 61.4%，净 delta 敞口 914k shares
Top ΔOI: C 80 -14,031 ｜ C 83 -8,611 ｜ C 81 -8,311
仓位参考: Max Pain 80 ｜ Call Wall 80（+4.3%，弱）（OI 15.4k） ｜ Put Wall 75（-2.2%，弱）（OI 61.6k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 61.4%｜历史 Rank 94%（近端代理）｜IV/RV 1.37×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 914,152 股

12-21（MEDIUM △）Top ΔOI: 76P +69 ｜ 76C +54
12-21（MEDIUM △）仓位参考: Max Pain 80 ｜ Call Wall 80（+4.3%）（OI 1.7k） ｜ Put Wall 74（-3.5%，弱）（OI 0.5k）

12-23（MEDIUM △）Top ΔOI: 76P +12 ｜ 79C +12
12-23（MEDIUM △）仓位参考: Max Pain 80 ｜ Call Wall 81（+5.6%，弱）（OI 0.2k） ｜ Put Wall 80（+4.3%）（OI 47）

12-24（MEDIUM △）Top ΔOI: 70P +862 ｜ 73P +217
12-24（MEDIUM △）仓位参考: Max Pain 78 ｜ Put Wall 75（-2.2%，弱）（OI 0.8k）

📅 事件差分（观察，非因果）: 12-18（1D）ATM IV 61.4% vs 12-21 44.6%（差 +16.8pp）——覆盖 新屋开工、建筑许可 Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime RANGE | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-17/GDX_morning.json