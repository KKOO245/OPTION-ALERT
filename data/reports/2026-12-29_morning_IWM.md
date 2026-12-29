# 期权晨报 2026-12-29（快照 10:21 ET）

📊 市场环境

SPY $737.48 ｜ QQQ $678.34
VIX 15.54 ↑0.7%（5D -8.6%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 51.4（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-29 15:20） ｜ ΔOI 口径：基准重建（中间有数据缺口，ΔOI 不计算）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览: 今日无重点项（机械检查 highlight_v1）


## IWM---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
IWM  昨收 267.21 → 今开 266.83（-0.1%） | 较昨收变动（含盘初走势） ｜ 今日高 267.69 ｜ 低 266.53

Options: P/C成交量 0.69 | OI比 0.93 | ATM IV 16.7% | Skew 0.4pp | Term 0.93 | ExpMove ±0.7%（近端） | Rank 15%
量化视角： IV 历史低位（Rank 15%，期权偏便宜）｜期限结构正常（Term 0.93）｜保护溢价薄（Skew 0.4pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.69×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.93×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-30（1D）±0.7% ｜ 12-31（2D）±1.0% ｜ 01-04（6D）±1.2% ｜ 01-05（7D）±1.4%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -381,487,912 | GEX Change vs 上次快照 -24,117,393 | Flip: Primary Flip: 270.87（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 96%（带内） ｜ IV 有效性: VALID 1094 / LOW 261 / INVALID 2649
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 270.87（全链重定价，覆盖 96%）
Put Wall 250（弱结构｜现价高于该位 6.9%） | Call Wall 280（弱结构｜现价低于该位 4.5%）
最近结构参考: Flip 271（现价低于该位 1.3%）
量化视角： 负 Gamma（3.81亿，无历史分位）｜负 Gamma 加深（2412万）｜现价位于 Flip 下方 1.31%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 250（Put Wall，弱结构） / 267（MaxPain，仅结算参考）；上方 280（Call Wall，弱结构）。
• Gamma 区域：切换参考 271（全链重定价，覆盖 96%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
🎯 今日到期（0DTE）
存量OI: C 23.5k / P 22.0k，今日成交量: C 79.5k / P 54.7k，平值价格ATM: C $0.68 / P $0.34 ｜ ATM IV 16.7%，预期波动 ±0.4%，Max Pain 267

📆 Forward Expiration Structure

12-30  C N/A / P N/A ｜ Activity N/A ｜ 1D
12-31  C N/A / P N/A ｜ Activity N/A ｜ 2D
01-04  C N/A / P N/A ｜ Activity N/A ｜ 6D
01-05  C N/A / P N/A ｜ Activity N/A ｜ 7D
※ ΔOI 口径：基准重建（中间有数据缺口，ΔOI 不计算） —— 上次可用快照为 2026-12-24，中间缺 2 个交易日；ΔOI 是 3 天累计值而非日环比，不出数

📆 12-30 Forward Structure
存量OI: C 11.9k / P 11.5k，今日变化ΔOI: 不计算（基准重建，见上方口径说明），平值价格ATM: C $1.11 / P $0.72 ｜ ATM IV 14.4%
仓位参考: Max Pain 267 ｜ Call Wall 267（-0.1%）（OI 2.9k） ｜ Put Wall 265（-0.9%）（OI 2.6k）
量化解读： 存量两侧均衡｜ATM IV 14.4%｜历史 Rank 15%（近端代理）｜IV/RV 0.72×（近似）｜期限倒挂（近端 IV > 远月）

12-31（Activity LOW）仓位参考: Max Pain 265 ｜ Call Wall 280（+4.7%，弱）（OI 14.8k） ｜ Put Wall 260（-2.7%，弱）（OI 35.7k）

01-04（Activity LOW）仓位参考: Max Pain 267 ｜ Call Wall 269（+0.6%）（OI 2.3k） ｜ Put Wall 252（-5.7%）（OI 1.2k）

01-05（Activity LOW）仓位参考: Max Pain 268 ｜ Call Wall 280（+4.7%）（OI 0.6k） ｜ Put Wall 267（-0.1%，弱）（OI 0.5k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-29/IWM_morning.json