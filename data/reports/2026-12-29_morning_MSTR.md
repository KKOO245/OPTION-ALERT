# 期权晨报 2026-12-29（快照 10:21 ET）

📊 市场环境

SPY $737.48 ｜ QQQ $678.35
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


## MSTR---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
MSTR  昨收 63.60 → 今开 63.28（-0.5%） | 较昨收变动（含盘初走势） ｜ 今日高 65.61 ｜ 低 62.92

Options: P/C成交量 0.27 | OI比 0.84 | ATM IV 88.0% | Skew 0.5pp | Term 0.97 | ExpMove ±5.7%（近端） | Rank 60%
量化视角： IV 中性（Rank 60%）｜期限结构正常（Term 0.97）｜保护溢价薄（Skew 0.5pp）｜存量 Call 偏重（OI比 0.84）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.27×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.84×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-31（2D）±5.7% ｜ 01-08（10D）±11.4% ｜ 01-15（17D）±15.4% ｜ 01-22（24D）±17.4%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 58,159,738 | GEX Change vs 上次快照 10,014,918 | Flip: Primary Flip: 59.80（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 406 / LOW 167 / INVALID 223
结构观察区: Primary Flip 59.80（全链重定价，覆盖 100%）
Call Wall 65（现价低于该位 1.9%）
最近结构参考: Call Wall 65（现价低于该位 1.9%）
量化视角： 正 Gamma（5816万，无历史分位）｜正 Gamma 增强（+1001万）｜现价位于 Flip 上方 6.61%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 61（MaxPain，仅结算参考）；上方 65（Call Wall）。
• Gamma 区域：切换参考 60（全链重定价，覆盖 100%）。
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
存量OI: C 235.8k / P 198.7k，今日变化ΔOI: 不计算（基准重建，见上方口径说明），平值价格ATM: C $1.91 / P $1.71 ｜ ATM IV 88.0%
仓位参考: Max Pain 61 ｜ Call Wall 65（+2.0%，弱）（OI 24.0k） ｜ Put Wall 58（-9.0%，弱）（OI 9.8k）
量化解读： 存量 Call 重｜ATM IV 88.0%｜历史 Rank 60%（近端代理）｜IV/RV 1.33×（近似）｜期限倒挂（近端 IV > 远月）

01-08（Activity LOW）仓位参考: Max Pain 65 ｜ Call Wall 65（+2.0%）（OI 6.6k） ｜ Put Wall 60（-5.9%，弱）（OI 3.6k）

01-15（Activity LOW）仓位参考: Max Pain 70 ｜ Call Wall 65（+2.0%，弱）（OI 26.6k） ｜ Put Wall 60（-5.9%，弱）（OI 12.7k）

01-22（Activity LOW）仓位参考: Max Pain 70 ｜ Put Wall 60（-5.9%，弱）（OI 1.7k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-29/MSTR_morning.json