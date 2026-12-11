# 期权晚报 2026-12-11（快照 16:40 ET）

📊 市场环境

SPY $705.29 ｜ QQQ $640.57
VIX 23.25 ↓11.4%（5D +7.3%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 24.5（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-11 21:40） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-18 175P ΔOI +734（距现价 -2.7%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）

📌 周末待办：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull


## PLTR---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
PLTR: 今开 178.29 → 收盘 179.83（+0.9%） ｜ 今日高 181.00 ｜ 低 173.11 ｜ 昨收 180.87 → 收盘 179.83（-0.6%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.59 | OI比 0.62 | ATM IV 71.1% | Skew 7.4pp | Term 0.74 | ExpMove ±6.3%（近端） | Rank 79%
量化视角： IV 历史高位（Rank 79%，期权偏贵）｜期限结构倒挂（Term 0.74，近月 IV 高于远月）｜保护溢价显著（Skew 7.4pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.62）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.59×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.62×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-18（7D）±6.3% ｜ 12-24（13D）±8.4% ｜ 12-31（20D）±9.8% ｜ 01-08（28D）±11.7%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 46,888,143 | GEX Change vs 上次快照 -66,081 | Flip: Primary Flip: 162.27（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 88%（带内） ｜ IV 有效性: VALID 428 / LOW 132 / INVALID 324
结构观察区: Primary Flip 162.27（全链重定价，覆盖 88%）
最近结构参考: Flip 162（现价高于该位 10.8%）
量化视角： 正 Gamma（4689万，无历史分位）｜正 Gamma 减弱（7万）｜现价位于 Flip 上方 10.82%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 178（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 162（全链重定价，覆盖 88%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-18  C +0.9k / P +2.9k ｜ Activity MEDIUM △ ｜ 7D
12-24  C +0.6k / P +1.0k ｜ Activity HIGH ｜ 13D
12-31  C -0.3k / P +0.7k ｜ Activity HIGH ｜ 20D
01-08  C +0.6k / P +0.5k ｜ Activity HIGH ｜ 28D

📆 12-18 Forward Structure
存量OI: C 268.0k / P 283.7k，今日变化ΔOI: C +0.9k / P +2.9k，平值价格ATM: C $5.65 / P $5.64 ｜ ATM IV 57.3%，净 delta 敞口 -300k shares
Top ΔOI: C 195 +1,528 ｜ P 175 +734
仓位参考: Max Pain 140 ｜ Call Wall 190（+5.7%，弱）（OI 11.6k） ｜ Put Wall 170（-5.5%，弱）（OI 6.8k）
量化解读： 存量两侧均衡｜ATM IV 57.3%｜历史 Rank 79%（近端代理）｜IV/RV 0.94×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 299,508 股

📆 12-24 Forward Structure
存量OI: C 14.5k / P 9.8k，今日变化ΔOI: C +0.6k / P +1.0k，平值价格ATM: C $7.65 / P $7.38 ｜ ATM IV 55.5%，净 delta 敞口 -2k shares
Top ΔOI: C 150 +283 ｜ P 190 +243 ｜ P 170 +190
仓位参考: Max Pain 170 ｜ Call Wall 190（+5.7%，弱）（OI 1.6k） ｜ Put Wall 170（-5.5%，弱）（OI 0.6k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 55.5%｜历史 Rank 79%（近端代理）｜IV/RV 0.91×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 2,012 股

📆 12-31 Forward Structure
存量OI: C 15.9k / P 11.0k，今日变化ΔOI: C -0.3k / P +0.7k，平值价格ATM: C $9.05 / P $8.60 ｜ ATM IV 53.4%，净 delta 敞口 -14k shares
Top ΔOI: P 175 +212
仓位参考: Max Pain 175 ｜ Call Wall 195（+8.4%，弱）（OI 1.4k） ｜ Put Wall 170（-5.5%，弱）（OI 1.3k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 53.4%｜历史 Rank 79%（近端代理）｜IV/RV 0.88×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 14,434 股

📆 01-08 Forward Structure
存量OI: C 9.8k / P 3.1k，今日变化ΔOI: C +0.6k / P +0.5k，平值价格ATM: C $11.00 / P $10.10 ｜ ATM IV 52.8%，净 delta 敞口 16k shares
Top ΔOI: C 185 +296 ｜ C 195 +220
仓位参考: Max Pain 175 ｜ Call Wall 180（+0.1%）（OI 2.5k） ｜ Put Wall 180（+0.1%，弱）（OI 0.4k）
量化解读： 存量 Call 重｜ATM IV 52.8%｜历史 Rank 79%（近端代理）｜IV/RV 0.87×（近似）｜净 delta 敞口 正 16,002 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-11/PLTR_evening.json