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


## TSLA---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
TSLA: 今开 385.70 → 收盘 384.24（-0.4%） ｜ 今日高 389.60 ｜ 低 382.97 ｜ 昨收 385.83 → 收盘 384.24（-0.4%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.55 | OI比 0.74 | ATM IV 33.0% | Skew 1.3pp | Term 1.70 | ExpMove ±1.4%（近端） | Rank 6%
量化视角： IV 历史低位（Rank 6%，期权偏便宜）｜期限结构正常偏陡（Term 1.70）｜保护溢价薄（Skew 1.3pp）｜存量 Call 偏重（OI比 0.74）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.55×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.74×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-30（1D）±1.4% ｜ 12-31（2D）±0.0% ｜ 01-04（6D）±3.3% ｜ 01-06（8D）±4.1%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 58,449,383 | GEX Change vs 上次快照 -45,591,224 | Flip: Primary Flip: 378.19（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 98%（带内） ｜ IV 有效性: VALID 929 / LOW 355 / INVALID 1538
结构观察区: Primary Flip 378.19（全链重定价，覆盖 98%）
最近结构参考: Flip 378（现价高于该位 1.6%）
量化视角： 正 Gamma（5845万，无历史分位）｜正 Gamma 减弱（4559万）｜现价位于 Flip 上方 1.60%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 385（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 378（全链重定价，覆盖 98%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-30  C N/A / P N/A ｜ Activity N/A ｜ 1D
12-31  C N/A / P N/A ｜ Activity N/A ｜ 2D
01-04  C N/A / P N/A ｜ Activity N/A ｜ 6D
01-06  C N/A / P N/A ｜ Activity N/A ｜ 8D
※ ΔOI 口径：基准重建（中间有数据缺口，ΔOI 不计算） —— 上次可用快照为 2026-12-24，中间缺 2 个交易日；ΔOI 是 3 天累计值而非日环比，不出数

📆 12-30 Forward Structure
存量OI: C 33.6k / P 24.9k，今日变化ΔOI: 不计算（基准重建，见上方口径说明），平值价格ATM: C $2.25 / P $3.10 ｜ ATM IV 33.0%
仓位参考: Max Pain 385 ｜ Call Wall 397.5（+3.5%，弱）（OI 6.2k） ｜ Put Wall 380（-1.1%，弱）（OI 2.3k）
量化解读： 存量 Call 重｜ATM IV 33.0%｜历史 Rank 6%（近端代理）｜IV/RV 0.67×（近似）｜期限正常（远月高于近端）

12-31（Activity LOW）仓位参考: Max Pain 385 ｜ Call Wall 400（+4.1%，弱）（OI 22.0k）

01-04（Activity LOW）仓位参考: Max Pain 385 ｜ Call Wall 395（+2.8%）（OI 5.6k） ｜ Put Wall 347.5（-9.6%，弱）（OI 1.7k）

01-06（Activity LOW）仓位参考: Max Pain 380 ｜ Call Wall 400（+4.1%）（OI 2.6k） ｜ Put Wall 350（-8.9%，弱）（OI 0.1k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-29/TSLA_evening.json