# 期权晨报 2026-12-16（快照 09:08 ET）

📊 市场环境

SPY $697.07 ｜ QQQ $638.94
VIX 24.38 ↓4.0%（5D +17.6%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 22.6（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-16 14:08） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-16 08:30　【高】零售销售 MoM　预测 0 ｜ 实际 0 ｜ 前值 0.3　✅ 今日已公布
- 周四 12-17 08:30　【高】新屋开工　预测 1.254 ｜ 实际 待公布 ｜ 前值 1.309
- 周四 12-17 08:30　【高】建筑许可 Prel　预测 1.31 ｜ 实际 待公布 ｜ 前值 1.295

🔍 重点速览
🔴 **事件差分**: 12-18（2D）ATM IV 107.7% vs 12-24 89.7%（差 +18.0pp），覆盖 零售销售 MoM、新屋开工、建筑许可 Prel
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-18 195C ΔOI +771（距现价 +4.3%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## BE---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
BE  昨收 178.16 → 今开 178.19（+0.0%） | 较昨收变动（含盘初走势） ｜ 今日高 184.55 ｜ 低 177.22

Options: P/C成交量 0.57 | OI比 0.88 | ATM IV 107.7% | Skew 8.8pp | Term 0.81 | ExpMove ±8.6%（近端） | Rank 64%
量化视角： IV 中性（Rank 64%）｜期限结构倒挂（Term 0.81，近月 IV 高于远月）｜保护溢价显著（Skew 8.8pp，Put 明显贵于 Call）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.57×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.88×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-18（2D）±8.6% ｜ 12-24（8D）±13.4% ｜ 12-31（15D）±14.5% ｜ 01-08（23D）±17.6%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -477,901 | GEX Change vs 上次快照 7,114,987 | Flip: Primary Flip: 187.67（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 557 / LOW 152 / INVALID 207
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 187.67（全链重定价，覆盖 100%）
Call Wall 200（弱结构｜现价低于该位 6.5%）
最近结构参考: Flip 188（现价低于该位 0.4%）
量化视角： 负 Gamma（48万，无历史分位）｜负 Gamma 缓解（+711万）｜现价位于 Flip 下方 0.36%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 190（MaxPain，仅结算参考） / 200（Call Wall，弱结构）。
• Gamma 区域：切换参考 188（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 200.0C — Vol 5,796 | 最新价 $1.05 | OI 6744→8425 (ΔOI +1681张) | ΔOI/Volume 29.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1681张（+24.9% vs前日OI），连续性待观察（方向未知）
12-18 195.0C — Vol 2,017 | 最新价 $1.71 | OI 2180→2951 (ΔOI +771张) | ΔOI/Volume 38.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增771张（+35.4% vs前日OI），连续性待观察（方向未知）
12-18 205.0C — Vol 1,141 | 最新价 $0.62 | OI 1768→2428 (ΔOI +660张) | ΔOI/Volume 57.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增660张（+37.3% vs前日OI），连续性待观察（方向未知）
12-24 180.0P — Vol 1,363 | 最新价 $11.25 | OI 888→1179 (ΔOI +291张) | ΔOI/Volume 21.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增291张（+32.8% vs前日OI），连续性待观察（方向未知）
12-18 207.5C — Vol 424 | 最新价 $0.51 | OI 358→598 (ΔOI +240张) | ΔOI/Volume 56.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增240张（+67.0% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 3,643 张（Put 291 / Call 3,352），跨 2 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $0M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-18  C +3.8k / P -2.4k ｜ Activity HIGH ｜ 2D
12-24  C +0.9k / P +0.5k ｜ Activity HIGH ｜ 8D
12-31  C +0.6k / P -1.1k ｜ Activity HIGH ｜ 15D
01-08  C +0.1k / P +0.3k ｜ Activity HIGH ｜ 23D

📆 12-18 Forward Structure
存量OI: C 100.5k / P 88.3k，今日变化ΔOI: C +3.8k / P -2.4k，平值价格ATM: C $3.50 / P $12.55 ｜ ATM IV 107.7%，净 delta 敞口 290k shares
Top ΔOI: C 200 +1,681 ｜ P 240 -1,134 ｜ C 195 +771
仓位参考: Max Pain 190 ｜ Call Wall 200（+7.0%，弱）（OI 8.4k） ｜ Put Wall 200（+7.0%，弱）（OI 6.8k）
量化解读： 存量两侧均衡｜ATM IV 107.7%｜历史 Rank 64%（近端代理）｜IV/RV 1.01×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 289,615 股

📆 12-24 Forward Structure
存量OI: C 12.4k / P 12.4k，今日变化ΔOI: C +0.9k / P +0.5k，平值价格ATM: C $7.25 / P $17.75 ｜ ATM IV 89.7%，净 delta 敞口 -7k shares
Top ΔOI: P 180 +291 ｜ C 180 +109
仓位参考: Max Pain 180 ｜ Call Wall 200（+7.0%，弱）（OI 0.7k） ｜ Put Wall 180（-3.7%，弱）（OI 1.2k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 89.7%｜历史 Rank 64%（近端代理）｜IV/RV 0.84×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 7,123 股

📆 12-31 Forward Structure
存量OI: C 12.3k / P 8.1k，今日变化ΔOI: C +0.6k / P -1.1k，平值价格ATM: C $10.05 / P $17.10 ｜ ATM IV 86.8%，净 delta 敞口 41k shares
Top ΔOI: P 155 -1,268 ｜ C 200 +127
仓位参考: Max Pain 190 ｜ Call Wall 200（+7.0%，弱）（OI 1.0k） ｜ Put Wall 175（-6.4%，弱）（OI 0.8k）
量化解读： 存量 Call 重｜ATM IV 86.8%｜历史 Rank 64%（近端代理）｜IV/RV 0.82×（近似）｜净 delta 敞口 正 41,360 股

📆 01-08 Forward Structure
存量OI: C 3.6k / P 3.0k，今日变化ΔOI: C +0.1k / P +0.3k，平值价格ATM: C $13.90 / P $18.95 ｜ ATM IV 87.1%，净 delta 敞口 -5k shares
Top ΔOI: P 165 +111 ｜ P 180 +57
仓位参考: Max Pain 195 ｜ Call Wall 185（-1.1%，弱）（OI 0.3k） ｜ Put Wall 190（+1.6%）（OI 0.4k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 87.1%｜历史 Rank 64%（近端代理）｜IV/RV 0.82×（近似）｜净 delta 敞口 负 4,846 股

📅 事件差分（观察，非因果）: 12-18（2D）ATM IV 107.7% vs 12-24 89.7%（差 +18.0pp）——覆盖 零售销售 MoM、新屋开工、建筑许可 Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-16/BE_morning.json