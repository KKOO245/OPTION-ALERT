# 期权晨报 2026-12-29（快照 10:21 ET）

📊 市场环境

SPY $736.01 ｜ QQQ $674.72
VIX 15.54 ↑0.7%（5D -8.6%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 49.2（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-29 15:20） ｜ ΔOI 口径：基准重建（中间有数据缺口，ΔOI 不计算）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览: 今日无重点项（机械检查 highlight_v1）


## GDX---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
GDX  昨收 76.66 → 今开 76.69（+0.0%） | 较昨收变动（含盘初走势） ｜ 今日高 76.88 ｜ 低 76.06

Options: P/C成交量 0.75 | OI比 1.00 | ATM IV 42.9% | Skew 1.6pp | Term 0.93 | ExpMove ±2.2%（近端） | Rank 62%
量化视角： IV 中性（Rank 62%）｜期限结构正常（Term 0.93）｜保护溢价薄（Skew 1.6pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.75×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 1.00×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-30（1D）±2.2% ｜ 12-31（2D）±2.8% ｜ 01-04（6D）±3.8% ｜ 01-06（8D）±5.0%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 15,735,646 | GEX Change vs 上次快照 -5,528,003 | Flip: Primary Flip: 75.81（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 98%（带内） ｜ IV 有效性: VALID 447 / LOW 182 / INVALID 601
结构观察区: Primary Flip 75.81（全链重定价，覆盖 98%）
Put Wall 74（弱结构｜现价高于该位 3.2%） | Call Wall 80（现价低于该位 4.5%）
最近结构参考: Flip 76（现价高于该位 0.7%）
量化视角： 正 Gamma（1574万，无历史分位）｜正 Gamma 减弱（553万）｜现价位于 Flip 上方 0.75%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 74（Put Wall，弱结构） / 76（MaxPain，仅结算参考）；上方 80（Call Wall）。
• Gamma 区域：切换参考 76（全链重定价，覆盖 98%）。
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
存量OI: C 4.2k / P 4.2k，今日变化ΔOI: 不计算（基准重建，见上方口径说明），平值价格ATM: C $1.06 / P $0.61 ｜ ATM IV 42.9%
仓位参考: Max Pain 76 ｜ Call Wall 79（+3.4%）（OI 2.4k） ｜ Put Wall 73（-4.4%）（OI 2.3k）
量化解读： 存量两侧均衡｜ATM IV 42.9%｜历史 Rank 62%（近端代理）｜IV/RV 1.29×（近似）｜期限倒挂（近端 IV > 远月）

12-31（Activity LOW）仓位参考: Max Pain 77 ｜ Call Wall 80（+4.7%，弱）（OI 21.4k） ｜ Put Wall 72（-5.7%）（OI 5.7k）

01-04（Activity LOW）仓位参考: Max Pain 77 ｜ Call Wall 80（+4.7%）（OI 0.2k） ｜ Put Wall 72（-5.7%，弱）（OI 0.2k）

01-06（Activity LOW）仓位参考: Max Pain 75 ｜ Call Wall 81（+6.0%，弱）（OI 84） ｜ Put Wall 72（-5.7%，弱）（OI 8）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-29/GDX_morning.json