# 期权晨报 2026-12-29（快照 10:21 ET）

📊 市场环境

SPY $736.06 ｜ QQQ $674.72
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


## SNDK---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SNDK  昨收 87.70 → 今开 86.15（-1.8%） | 较昨收变动（含盘初走势） ｜ 今日高 88.77 ｜ 低 85.62

Options: P/C成交量 0.64 | OI比 0.66 | ATM IV 78.1% | Skew 1.6pp | Term 1.07 | ExpMove ±4.8%（近端） | Rank 31%
量化视角： IV 中性（Rank 31%）｜期限结构正常（Term 1.07）｜保护溢价薄（Skew 1.6pp）｜存量 Call 偏重（OI比 0.66）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.64×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.66×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-31（2D）±4.8% ｜ 01-08（10D）±10.7% ｜ 01-15（17D）±14.1% ｜ 01-22（24D）±16.2%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 7,416,600 | GEX Change vs 上次快照 -1,703,268 | Flip: Primary Flip: 85.37（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 466 / LOW 446 / INVALID 358
结构观察区: Primary Flip 85.37（全链重定价，覆盖 99%）
最近结构参考: Flip 85（现价高于该位 1.4%）
量化视角： 正 Gamma（742万，无历史分位）｜正 Gamma 减弱（170万）｜现价位于 Flip 上方 1.40%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 88（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 85（全链重定价，覆盖 99%）。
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
存量OI: C 137.7k / P 90.6k，今日变化ΔOI: 不计算（基准重建，见上方口径说明），平值价格ATM: C $2.15 / P $2.05 ｜ ATM IV 78.1%
仓位参考: Max Pain 88 ｜ Call Wall 90（+4.0%，弱）（OI 10.9k） ｜ Put Wall 88.75（+2.5%，弱）（OI 8.7k）
量化解读： 存量 Call 重｜ATM IV 78.1%｜历史 Rank 31%（近端代理）｜IV/RV 0.85×（近似）

01-08（Activity LOW）仓位参考: Max Pain 88 ｜ Call Wall 90（+4.0%，弱）（OI 2.6k） ｜ Put Wall 80（-7.6%，弱）（OI 3.2k）

01-15（Activity LOW）仓位参考: Max Pain 91 ｜ Call Wall 88.75（+2.5%，弱）（OI 22.8k） ｜ Put Wall 87.5（+1.1%，弱）（OI 23.1k）

01-22（Activity LOW）仓位参考: Max Pain 90 ｜ Call Wall 90（+4.0%，弱）（OI 1.4k） ｜ Put Wall 85（-1.8%，弱）（OI 0.8k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-29/SNDK_morning.json