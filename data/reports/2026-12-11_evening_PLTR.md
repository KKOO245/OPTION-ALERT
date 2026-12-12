# 期权晚报 2026-12-11（快照 21:00 ET）

📊 市场环境

SPY $705.29 ｜ QQQ $640.57
VIX 23.25 ↓11.4%（5D +7.3%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 24.5（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-12 01:04） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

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

Options: P/C成交量 0.40 | OI比 1.06 | ATM IV 57.3% | Skew 6.9pp | Term 0.92 | ExpMove ±6.3%（近端） | Rank 54%
量化视角： IV 中性（Rank 54%）｜期限结构正常（Term 0.92）｜保护溢价显著（Skew 6.9pp，Put 明显贵于 Call）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.40×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 1.06×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-18（7D）±6.3% ｜ 12-24（13D）±8.4% ｜ 12-31（20D）±9.8% ｜ 01-08（28D）±11.7%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 31,680,402 | GEX Change vs 上次快照 -15,273,822 | Flip: Primary Flip: 165.57（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 414 / LOW 108 / INVALID 112
结构观察区: Primary Flip 165.57（全链重定价，覆盖 100%）
最近结构参考: Flip 166（现价高于该位 8.6%）
量化视角： 正 Gamma（3168万，无历史分位）｜正 Gamma 减弱（1527万）｜现价位于 Flip 上方 8.61%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 140（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 166（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 195.0C — Vol 2,600 | 最新价 $1.01 | OI 6065→7593 (ΔOI +1528张) | ΔOI/Volume 58.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1528张（+25.2% vs前日OI），连续性待观察（方向未知）
12-18 200.0C — Vol 3,204 | 最新价 $0.48 | OI 13185→13978 (ΔOI +793张) | ΔOI/Volume 24.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增793张（+6.0% vs前日OI），连续性待观察（方向未知）
12-18 175.0P — Vol 3,578 | 最新价 $3.65 | OI 4187→4921 (ΔOI +734张) | ΔOI/Volume 20.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增734张（+17.5% vs前日OI），连续性待观察（方向未知）
01-15 180.0P — Vol 337 | 最新价 $11.50 | OI 8059→8788 (ΔOI +729张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增729张（+9.1% vs前日OI），值得跟踪（方向未知）
01-15 190.0C — Vol 860 | 最新价 $7.62 | OI 10781→11432 (ΔOI +651张) | ΔOI/Volume 75.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增651张（+6.0% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 4,435 张（Put 1,463 / Call 2,972），跨 2 个期限｜近端保护（2 档，距现价 ≤5%，权利金合计约 $1M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-18  C +0.9k / P +2.9k ｜ Activity MEDIUM △ ｜ 7D
12-24  C +0.6k / P +1.0k ｜ Activity HIGH ｜ 13D
12-31  C -0.3k / P +0.7k ｜ Activity HIGH ｜ 20D
01-08  C +0.6k / P +0.5k ｜ Activity HIGH ｜ 28D

📆 12-18 Forward Structure
存量OI: C 268.0k / P 283.7k，今日变化ΔOI: C +0.9k / P +2.9k，平值价格ATM: C $5.65 / P $5.64 ｜ ATM IV 57.3%，净 delta 敞口 -300k shares
Top ΔOI: C 195 +1,528 ｜ P 175 +734
仓位参考: Max Pain 140 ｜ Call Wall 190（+5.7%，弱）（OI 11.6k） ｜ Put Wall 170（-5.5%，弱）（OI 6.8k）
量化解读： 存量两侧均衡｜ATM IV 57.3%｜历史 Rank 54%（近端代理）｜IV/RV 0.94×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 299,508 股

📆 12-24 Forward Structure
存量OI: C 14.5k / P 9.8k，今日变化ΔOI: C +0.6k / P +1.0k，平值价格ATM: C $7.65 / P $7.38 ｜ ATM IV 55.5%，净 delta 敞口 -2k shares
Top ΔOI: C 150 +283 ｜ P 190 +243 ｜ P 170 +190
仓位参考: Max Pain 170 ｜ Call Wall 190（+5.7%，弱）（OI 1.6k） ｜ Put Wall 170（-5.5%，弱）（OI 0.6k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 55.5%｜历史 Rank 54%（近端代理）｜IV/RV 0.91×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 2,012 股

📆 12-31 Forward Structure
存量OI: C 15.9k / P 11.0k，今日变化ΔOI: C -0.3k / P +0.7k，平值价格ATM: C $9.05 / P $8.60 ｜ ATM IV 53.4%，净 delta 敞口 -14k shares
Top ΔOI: P 175 +212
仓位参考: Max Pain 175 ｜ Call Wall 195（+8.4%，弱）（OI 1.4k） ｜ Put Wall 170（-5.5%，弱）（OI 1.3k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 53.4%｜历史 Rank 54%（近端代理）｜IV/RV 0.88×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 14,434 股

📆 01-08 Forward Structure
存量OI: C 9.8k / P 3.1k，今日变化ΔOI: C +0.6k / P +0.5k，平值价格ATM: C $11.00 / P $10.10 ｜ ATM IV 52.8%，净 delta 敞口 16k shares
Top ΔOI: C 185 +296 ｜ C 195 +220
仓位参考: Max Pain 175 ｜ Call Wall 180（+0.1%）（OI 2.5k） ｜ Put Wall 180（+0.1%，弱）（OI 0.4k）
量化解读： 存量 Call 重｜ATM IV 52.8%｜历史 Rank 54%（近端代理）｜IV/RV 0.87×（近似）｜净 delta 敞口 正 16,002 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-11/PLTR_evening.json