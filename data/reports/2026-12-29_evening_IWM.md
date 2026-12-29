# 期权晚报 2026-12-29（快照 16:40 ET）

📊 市场环境

SPY $736.27 ｜ QQQ $674.72
VIX 15.55 ↑0.8%（5D -8.5%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 49.2（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-29 21:40） ｜ ΔOI 口径：基准重建（中间有数据缺口，ΔOI 不计算）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览: 今日无重点项（机械检查 highlight_v1）


## IWM---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
IWM: 今开 266.83 → 收盘 266.58（-0.1%） ｜ 今日高 267.69 ｜ 低 265.70 ｜ 昨收 267.21 → 收盘 266.58（-0.2%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 1.31 | OI比 0.93 | ATM IV 20.7% | Skew -2.4pp | Term 0.75 | ExpMove ±0.6%（近端） | Rank 30%
量化视角： IV 中性（Rank 30%）｜期限结构倒挂（Term 0.75，近月 IV 高于远月）｜Put 保护异常便宜（Skew -2.4pp，Put IV < Call IV）｜当日成交偏 Put（P/C量 1.31）——观察点，非方向信号
   ⇒ Put/Call Volume: 1.31×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 0.93×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-30（1D）±0.6% ｜ 12-31（2D）±0.9% ｜ 01-04（6D）±1.1% ｜ 01-05（7D）±1.3%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -446,190,233 | GEX Change vs 上次快照 -64,702,322 | Flip: Primary Flip: 270.79（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 93%（带内） ｜ IV 有效性: VALID 1054 / LOW 298 / INVALID 2652
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 270.79（全链重定价，覆盖 93%）
Put Wall 250（弱结构｜现价高于该位 6.6%） | Call Wall 280（弱结构｜现价低于该位 4.8%）
最近结构参考: Flip 271（现价低于该位 1.6%）
量化视角： 负 Gamma（4.46亿，无历史分位）｜负 Gamma 加深（6470万）｜现价位于 Flip 下方 1.56%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 250（Put Wall，弱结构）；上方 267（MaxPain，仅结算参考） / 280（Call Wall，弱结构）。
• Gamma 区域：切换参考 271（全链重定价，覆盖 93%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-30  C N/A / P N/A ｜ Activity N/A ｜ 1D
12-31  C N/A / P N/A ｜ Activity N/A ｜ 2D
01-04  C N/A / P N/A ｜ Activity N/A ｜ 6D
01-05  C N/A / P N/A ｜ Activity N/A ｜ 7D
※ ΔOI 口径：基准重建（中间有数据缺口，ΔOI 不计算） —— 上次可用快照为 2026-12-24，中间缺 2 个交易日；ΔOI 是 3 天累计值而非日环比，不出数

📆 12-30 Forward Structure
存量OI: C 11.9k / P 11.5k，今日变化ΔOI: 不计算（基准重建，见上方口径说明），平值价格ATM: C $0.56 / P $1.03 ｜ ATM IV 13.7%
仓位参考: Max Pain 267 ｜ Call Wall 267（+0.2%）（OI 2.9k） ｜ Put Wall 265（-0.6%）（OI 2.6k）
量化解读： 存量两侧均衡｜ATM IV 13.7%｜历史 Rank 30%（近端代理）｜IV/RV 0.69×（近似）｜期限倒挂（近端 IV > 远月）

12-31（Activity LOW）仓位参考: Max Pain 265 ｜ Call Wall 280（+5.0%，弱）（OI 14.8k） ｜ Put Wall 260（-2.5%，弱）（OI 35.7k）

01-04（Activity LOW）仓位参考: Max Pain 267 ｜ Call Wall 269（+0.9%）（OI 2.3k） ｜ Put Wall 252（-5.5%）（OI 1.2k）

01-05（Activity LOW）仓位参考: Max Pain 268 ｜ Call Wall 280（+5.0%）（OI 0.6k） ｜ Put Wall 267（+0.2%，弱）（OI 0.5k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-29/IWM_evening.json