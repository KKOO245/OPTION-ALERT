# 期权晨报 2026-12-22（快照 10:20 ET）

📊 市场环境

SPY $728.78 ｜ QQQ $669.19
VIX 17.99 ↑5.8%（5D -29.2%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 44.1（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-22 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-23 08:30　【高】Personal Spending MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】PCE 物价 Price Index MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】Personal Income MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.7
- 周三 12-23 08:30　【高】GDP 增速 Rate QoQ Final　预测 4.3 ｜ 实际 待公布 ｜ 前值 2.2
- 周三 12-23 08:30　【高】耐用品订单 Orders MoM　预测 -0.6 ｜ 实际 待公布 ｜ 前值 0.2

🔍 重点速览
🟡 **近现价集中开仓**: 12-23 77C ΔOI +665（距现价 +0.9%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-30 76P ΔOI +190 占该期限总 OI 22.2%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## GDX---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
GDX  昨收 76.47 → 今开 75.49（-1.3%） | 较昨收变动（含盘初走势） ｜ 今日高 77.08 ｜ 低 75.34

Options: P/C成交量 0.12 | OI比 0.89 | ATM IV 46.8% | Skew -0.9pp | Term 0.88 | ExpMove ±2.2%（近端） | Rank 71%
量化视角： IV 中性（Rank 71%）｜期限结构倒挂（Term 0.88，近月 IV 高于远月）｜Put 保护异常便宜（Skew -0.9pp，Put IV < Call IV）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.12×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.89×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-23（1D）±2.2% ｜ 12-24（2D）±3.0% ｜ 12-28（6D）±4.3% ｜ 12-30（8D）±5.2%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 29,666,050 | GEX Change vs 上次快照 -897,205 | Flip: Primary Flip: 75.07（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 98%（带内） ｜ IV 有效性: VALID 522 / LOW 200 / INVALID 534
结构观察区: Primary Flip 75.07（全链重定价，覆盖 98%）
Put Wall 74（弱结构｜现价高于该位 3.2%） | Call Wall 80（现价低于该位 4.6%）
最近结构参考: Flip 75（现价高于该位 1.7%）
量化视角： 正 Gamma（2967万，无历史分位）｜正 Gamma 减弱（90万）｜现价位于 Flip 上方 1.69%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 74（Put Wall，弱结构）；上方 77（MaxPain，仅结算参考） / 80（Call Wall）。
• Gamma 区域：切换参考 75（全链重定价，覆盖 98%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 80.0C — Vol 15,213 | 最新价 $2.08 | OI 82528→90142 (ΔOI +7614张) | ΔOI/Volume 50.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7614张（+9.2% vs前日OI），连续性待观察（方向未知）
01-15 76.0P — Vol 2,178 | 最新价 $3.22 | OI 4007→5900 (ΔOI +1893张) | ΔOI/Volume 86.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1893张（+47.2% vs前日OI），连续性待观察（方向未知）
12-31 67.0P — Vol 1,851 | 最新价 $0.08 | OI 1673→3454 (ΔOI +1781张) | ΔOI/Volume 96.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1781张（+106.5% vs前日OI），连续性待观察（方向未知）
12-31 70.0P — Vol 1,778 | 最新价 $0.30 | OI 1980→3733 (ΔOI +1753张) | ΔOI/Volume 98.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1753张（+88.5% vs前日OI），连续性待观察（方向未知）
12-31 85.0C — Vol 1,408 | 最新价 $0.14 | OI 823→1906 (ΔOI +1083张) | ΔOI/Volume 76.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1083张（+131.6% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 14,124 张（Put 5,427 / Call 8,697），跨 2 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $1M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-23  C +1.5k / P +1.5k ｜ Activity HIGH ｜ 1D
12-24  C +1.1k / P -0.6k ｜ Activity MEDIUM △ ｜ 2D
12-28  C +0.3k / P +0.3k ｜ Activity MEDIUM △ ｜ 6D
12-30  C +0.2k / P +0.2k ｜ Activity MEDIUM △ ｜ 8D

📆 12-23 Forward Structure
存量OI: C 4.6k / P 4.1k，今日变化ΔOI: C +1.5k / P +1.5k，平值价格ATM: C $1.07 / P $0.62 ｜ ATM IV 46.8%，净 delta 敞口 20k shares
Top ΔOI: C 77 +665 ｜ P 75 +612 ｜ C 78 +435
仓位参考: Max Pain 77 ｜ Call Wall 79（+3.5%）（OI 2.3k） ｜ Put Wall 73（-4.4%）（OI 2.2k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 46.8%｜历史 Rank 71%（近端代理）｜IV/RV 1.34×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 19,540 股

12-24（MEDIUM △）Top ΔOI: 80C +620 ｜ 70P -578
12-24（MEDIUM △）仓位参考: Max Pain 77 ｜ Call Wall 78（+2.2%，弱）（OI 15.4k） ｜ Put Wall 80（+4.8%，弱）（OI 2.6k）

12-28（MEDIUM △）Top ΔOI: 78C +85 ｜ 75C +79
12-28（MEDIUM △）仓位参考: Max Pain 77 ｜ Call Wall 78（+2.2%，弱）（OI 0.1k） ｜ Put Wall 75（-1.8%）（OI 0.2k）

12-30（MEDIUM △）Top ΔOI: 76P +190 ｜ 80C +102
12-30（MEDIUM △）仓位参考: Max Pain 77 ｜ Call Wall 80（+4.8%，弱）（OI 0.1k） ｜ Put Wall 76（-0.4%）（OI 0.2k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-22/GDX_morning.json