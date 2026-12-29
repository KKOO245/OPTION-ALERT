# 期权晨报 2026-12-29（快照 10:21 ET）

📊 市场环境

SPY $737.48 ｜ QQQ $678.14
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


## PLTR---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
PLTR  昨收 206.82 → 今开 207.09（+0.1%） | 较昨收变动（含盘初走势） ｜ 今日高 209.10 ｜ 低 206.84

Options: P/C成交量 0.35 | OI比 0.46 | ATM IV 38.9% | Skew 2.3pp | Term 1.07 | ExpMove ±2.4%（近端） | Rank 4%
量化视角： IV 历史低位（Rank 4%，期权偏便宜）｜期限结构正常（Term 1.07）｜保护溢价中性（Skew 2.3pp）｜存量 Call 偏重（OI比 0.46）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.35×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.46×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-31（2D）±2.4% ｜ 01-08（10D）±5.1% ｜ 01-15（17D）±6.9% ｜ 01-22（24D）±8.1%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 90,201,999 | GEX Change vs 上次快照 10,361,602 | Flip: Primary Flip: 189.78（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 98%（带内） ｜ IV 有效性: VALID 344 / LOW 129 / INVALID 191
结构观察区: Primary Flip 189.78（全链重定价，覆盖 98%）
Call Wall 210（弱结构｜现价低于该位 1.1%）
最近结构参考: Call Wall 210（现价低于该位 1.1%）
量化视角： 正 Gamma（9020万，无历史分位）｜正 Gamma 增强（+1036万）｜现价位于 Flip 上方 9.46%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 200（MaxPain，仅结算参考）；上方 210（Call Wall，弱结构）。
• Gamma 区域：切换参考 190（全链重定价，覆盖 98%）。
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
存量OI: C 93.9k / P 43.6k，今日变化ΔOI: 不计算（基准重建，见上方口径说明），平值价格ATM: C $2.78 / P $2.29 ｜ ATM IV 38.9%
仓位参考: Max Pain 200 ｜ Call Wall 215（+3.5%，弱）（OI 21.6k） ｜ Put Wall 200（-3.7%，弱）（OI 4.1k）
量化解读： 存量 Call 重｜ATM IV 38.9%｜历史 Rank 4%（近端代理）｜IV/RV 0.91×（近似）

01-08（Activity LOW）仓位参考: Max Pain 190 ｜ Call Wall 215（+3.5%，弱）（OI 2.3k） ｜ Put Wall 195（-6.1%，弱）（OI 1.7k）

01-15（Activity LOW）仓位参考: Max Pain 145 ｜ Call Wall 200（-3.7%，弱）（OI 25.6k）

01-22（Activity LOW）仓位参考: Max Pain 175 ｜ Call Wall 205（-1.3%，弱）（OI 3.1k） ｜ Put Wall 200（-3.7%，弱）（OI 0.5k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-29/PLTR_morning.json