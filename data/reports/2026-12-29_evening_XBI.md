# 期权晚报 2026-12-29（快照 16:40 ET）

📊 市场环境

SPY $736.27 ｜ QQQ $674.72
VIX 15.55 ↑0.8%（5D -8.5%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 49.2（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-11-26 01:05） —— 已自动降级 ｜ ΔOI 口径：基准重建（中间有数据缺口，ΔOI 不计算）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览: 今日无重点项（机械检查 highlight_v1）


## XBI---YAHOO

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
XBI: 今开 154.95 → 收盘 154.72（-0.1%） ｜ 今日高 156.65 ｜ 低 154.17 ｜ 昨收 155.30 → 收盘 154.72（-0.4%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.52 | OI比 1.61 | ATM IV 32.8% | Skew 12.0pp | Term 0.94 | ExpMove ±1.6%（近端） | Rank 45%
量化视角： IV 中性（Rank 45%）｜期限结构正常（Term 0.94）｜保护溢价显著（Skew 12.0pp，Put 明显贵于 Call）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.52×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 1.61×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 12-31（2D）±1.6% ｜ 01-08（10D）±3.5% ｜ 01-15（17D）±4.8% ｜ 01-22（24D）±5.6%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -11,362,979 | GEX Change vs 上次快照 2,877,842 | Flip: Primary Flip: 158.75（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 93%（带内） ｜ IV 有效性: VALID 287 / LOW 150 / INVALID 37
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 158.75（全链重定价，覆盖 93%）
Put Wall 150（弱结构｜现价高于该位 3.1%）
最近结构参考: Flip 159（现价低于该位 2.5%）
量化视角： 负 Gamma（1136万，无历史分位）｜负 Gamma 缓解（+288万）｜现价位于 Flip 下方 2.54%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 150（Put Wall，弱结构）；上方 158（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 159（全链重定价，覆盖 93%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-31  C N/A / P N/A ｜ Activity N/A ｜ 2D
01-08  C N/A / P N/A ｜ Activity N/A ｜ 10D
01-15  C N/A / P N/A ｜ Activity N/A ｜ 17D
01-22  C N/A / P N/A ｜ Activity N/A ｜ 24D
※ ΔOI 口径：基准重建（中间有数据缺口，ΔOI 不计算） —— 上次可用快照为 2026-12-24，中间缺 2 个交易日；ΔOI 是 3 天累计值而非日环比，不出数

📆 12-31 Forward Structure
存量OI: C 3.7k / P 6.0k，今日变化ΔOI: 不计算（基准重建，见上方口径说明），平值价格ATM: C $1.27 / P $1.20 ｜ ATM IV 32.8%
仓位参考: Max Pain 158 ｜ Call Wall 162（+4.7%，弱）（OI 0.5k） ｜ Put Wall 154（-0.5%，弱）（OI 1.0k）
量化解读： 存量 Put 重｜ATM IV 32.8%｜历史 Rank 45%（近端代理）｜IV/RV 1.45×（近似）｜期限倒挂（近端 IV > 远月）

01-08（Activity LOW）仓位参考: Max Pain 158 ｜ Call Wall 160（+3.4%）（OI 0.3k） ｜ Put Wall 152（-1.8%，弱）（OI 0.4k）

01-15（Activity LOW）仓位参考: Max Pain 152 ｜ Put Wall 150（-3.1%，弱）（OI 7.8k）

01-22（Activity LOW）仓位参考: Max Pain 158 ｜ Call Wall 161（+4.1%，弱）（OI 88） ｜ Put Wall 151（-2.4%，弱）（OI 69）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-29/XBI_evening.json