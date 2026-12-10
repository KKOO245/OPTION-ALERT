# 期权晨报 2026-12-10（快照 10:20 ET）

📊 市场环境

SPY $702.45 ｜ QQQ $632.60
VIX 21.64 ↑4.4%（5D +17.2%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 24.1（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-10 15:21） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周四 12-10 08:30　【高】Core Inflation Rate MoM　预测 0.2 ｜ 实际 0.2 ｜ 前值 0.3　✅ 今日已公布
- 周四 12-10 08:30　【高】Core Inflation Rate YoY　预测 2.9 ｜ 实际 2.9 ｜ 前值 2.6　✅ 今日已公布
- 周四 12-10 08:30　【高】Inflation Rate MoM　预测 -0.1 ｜ 实际 -0.1 ｜ 前值 0.4　✅ 今日已公布
- 周四 12-10 08:30　【高】Inflation Rate YoY　预测 3.7 ｜ 实际 3.7 ｜ 前值 3.7　✅ 今日已公布

🔍 重点速览
🟡 **事件差分**: 12-11 ATM IV 67.3% vs 12-18 55.5%（差 +11.9pp）
   ⇒ 覆盖事件的期限隐含波动相对相邻期限偏高（观察，非因果）
🟡 **近现价集中开仓**: 12-11 187P ΔOI +1,005（距现价 -0.6%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## PLTR---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
PLTR  昨收 188.41 → 今开 187.19（-0.6%） | 较昨收变动（含盘初走势） ｜ 今日高 192.22 ｜ 低 186.73

Options: P/C成交量 0.33 | OI比 0.61 | ATM IV 67.4% | Skew 6.6pp | Term 0.72 | ExpMove ±3.2%（近端） | Rank 74%
量化视角： IV 中性（Rank 74%）｜期限结构倒挂（Term 0.72，近月 IV 高于远月）｜保护溢价显著（Skew 6.6pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.61）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.33×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.61×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-11（1D）±3.2% ｜ 12-18（8D）±6.5% ｜ 12-24（14D）±8.4% ｜ 12-31（21D）±9.4%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 98,164,510 | GEX Change vs 上次快照 -69,653 | Flip: Primary Flip: 170.84（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 494 / LOW 187 / INVALID 203
结构观察区: Primary Flip 170.84（全链重定价，覆盖 99%）
Call Wall 200（弱结构｜现价低于该位 5.6%）
最近结构参考: Call Wall 200（现价低于该位 5.6%）
量化视角： 正 Gamma（9816万，无历史分位）｜正 Gamma 减弱（7万）｜现价位于 Flip 上方 10.47%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 178（MaxPain，仅结算参考）；上方 200（Call Wall，弱结构）。
• Gamma 区域：切换参考 171（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 187.5P — Vol 3,121 | 最新价 $3.22 | OI 250→1255 (ΔOI +1005张) | ΔOI/Volume 32.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1005张（+402.0% vs前日OI），连续性待观察（方向未知）
12-11 200.0C — Vol 4,903 | 最新价 $0.41 | OI 5747→6715 (ΔOI +968张) | ΔOI/Volume 19.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增968张（+16.8% vs前日OI），连续性待观察（方向未知）
12-11 195.0C — Vol 5,691 | 最新价 $1.25 | OI 13992→14907 (ΔOI +915张) | ΔOI/Volume 16.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增915张（+6.5% vs前日OI），连续性待观察（方向未知）
12-11 175.0P — Vol 3,956 | 最新价 $0.39 | OI 2652→3490 (ΔOI +838张) | ΔOI/Volume 21.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增838张（+31.6% vs前日OI），连续性待观察（方向未知）
12-11 185.0P — Vol 3,611 | 最新价 $2.28 | OI 651→1402 (ΔOI +751张) | ΔOI/Volume 20.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增751张（+115.4% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 4,477 张（Put 2,594 / Call 1,883），跨 1 个期限｜近端保护（2 档，距现价 ≤5%，权利金合计约 $0M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-11  C +1.6k / P +3.6k ｜ Activity HIGH ｜ 1D
12-18  C +0.6k / P +0.1k ｜ Activity MEDIUM △ ｜ 8D
12-24  C +1.2k / P +1.0k ｜ Activity HIGH ｜ 14D
12-31  C +1.1k / P +0.6k ｜ Activity HIGH ｜ 21D

📆 12-11 Forward Structure
存量OI: C 93.0k / P 57.0k，今日变化ΔOI: C +1.6k / P +3.6k，平值价格ATM: C $3.60 / P $2.45 ｜ ATM IV 67.3%，净 delta 敞口 -219k shares
Top ΔOI: P 187 +1,005 ｜ C 200 +968 ｜ C 195 +915
仓位参考: Max Pain 178 ｜ Call Wall 195（+3.3%，弱）（OI 14.9k） ｜ Put Wall 170（-9.9%，弱）（OI 6.1k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 67.3%｜历史 Rank 74%（近端代理）｜IV/RV 1.14×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 219,233 股

12-18（MEDIUM △）Top ΔOI: 175P -726 ｜ 192C +644
12-18（MEDIUM △）仓位参考: Max Pain 140 ｜ Call Wall 200（+6.0%，弱）（OI 13.2k） ｜ Put Wall 170（-9.9%，弱）（OI 6.7k）

📆 12-24 Forward Structure
存量OI: C 13.9k / P 8.8k，今日变化ΔOI: C +1.2k / P +1.0k，平值价格ATM: C $8.83 / P $7.10 ｜ ATM IV 52.7%，净 delta 敞口 23k shares
Top ΔOI: C 190 +337
仓位参考: Max Pain 170 ｜ Call Wall 200（+6.0%，弱）（OI 2.3k） ｜ Put Wall 170（-9.9%，弱）（OI 0.4k）
量化解读： 存量 Call 重｜ATM IV 52.7%｜历史 Rank 74%（近端代理）｜IV/RV 0.89×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 23,447 股

📆 12-31 Forward Structure
存量OI: C 16.2k / P 10.3k，今日变化ΔOI: C +1.1k / P +0.6k，平值价格ATM: C $8.65 / P $9.09 ｜ ATM IV 49.9%，净 delta 敞口 15k shares
Top ΔOI: C 210 +309 ｜ C 195 +213
仓位参考: Max Pain 170 ｜ Call Wall 200（+6.0%，弱）（OI 2.1k） ｜ Put Wall 170（-9.9%，弱）（OI 1.4k）
量化解读： 存量 Call 重｜ATM IV 49.9%｜历史 Rank 74%（近端代理）｜IV/RV 0.84×（近似）｜净 delta 敞口 正 14,584 股

📅 事件差分（观察，非因果）: 12-11（1D）ATM IV 67.3% vs 12-18 55.5%（差 +11.9pp）——覆盖 Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-10/PLTR_morning.json