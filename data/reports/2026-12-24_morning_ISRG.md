# 期权晨报 2026-12-24（快照 10:20 ET）

📊 市场环境

SPY $740.23 ｜ QQQ $680.84
VIX 15.22 ↓2.9%（5D -25.3%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 54.3（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-11-23 15:15） —— 已自动降级 ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览: 今日无重点项（机械检查 highlight_v1）


## ISRG---YAHOO

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
ISRG  昨收 436.00 → 今开 438.80（+0.6%） | 较昨收变动（含盘初走势） ｜ 今日高 439.08 ｜ 低 436.07

Options: P/C成交量 0.38 | OI比 0.63 | ATM IV 28.5% | Skew -20.6pp | Term 1.50 | ExpMove ±6.3%（近端） | Rank 8%
量化视角： IV 历史低位（Rank 8%，期权偏便宜）｜期限结构正常偏陡（Term 1.50）｜Put 保护异常便宜（Skew -20.6pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.63）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.38×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.63×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-31（7D）±6.3% ｜ 01-08（15D）±5.8% ｜ 01-15（22D）±7.3%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 1,748,286 | GEX Change vs 上次快照 271,915 | Flip: Primary Flip: 422.70（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 95%（带内） ｜ IV 有效性: VALID 248 / LOW 185 / INVALID 47
结构观察区: Primary Flip 422.70（全链重定价，覆盖 95%）
Call Wall 480（现价低于该位 8.6%）
最近结构参考: Flip 423（现价高于该位 3.8%）
量化视角： 正 Gamma（175万，无历史分位）｜正 Gamma 增强（+27万）｜现价位于 Flip 上方 3.77%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 415（MaxPain，仅结算参考）；上方 480（Call Wall）。
• Gamma 区域：切换参考 423（全链重定价，覆盖 95%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
🎯 今日到期（0DTE）
存量OI: C 1.3k / P 0.8k，今日成交量: C 0.7k / P 0.3k，平值价格ATM: C $1.75 / P N/A ｜ ATM IV 28.5%，Max Pain 415

📆 Forward Expiration Structure

12-31  C +0 / P +0 ｜ Activity LOW ｜ 7D
01-08  C +0 / P +0 ｜ Activity LOW ｜ 15D
01-15  C +0 / P +0 ｜ Activity LOW ｜ 22D
01-22  C +0 / P +0 ｜ Activity LOW ｜ 29D

📆 12-31 Forward Structure
存量OI: C 0.9k / P 1.0k，今日变化ΔOI: C +0 / P +0，平值价格ATM: C $5.70 / P $22.10 ｜ ATM IV 26.7%，净 delta 敞口 0 shares
仓位参考: Max Pain 420 ｜ Call Wall 450（+2.6%）（OI 0.2k） ｜ Put Wall 400（-8.8%）（OI 0.3k）
量化解读： 存量两侧均衡｜ATM IV 26.7%｜历史 Rank 8%（近端代理）｜IV/RV 0.95×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 0 股

01-08（Activity LOW）仓位参考: Max Pain 410 ｜ Call Wall 445（+1.4%，弱）（OI 87） ｜ Put Wall 400（-8.8%，弱）（OI 16）

01-15（Activity LOW）仓位参考: Max Pain 430 ｜ Call Wall 480（+9.4%）（OI 2.0k） ｜ Put Wall 400（-8.8%，弱）（OI 0.8k）

01-22（Activity LOW）仓位参考: Max Pain 415 ｜ Call Wall 460（+4.9%，弱）（OI 97）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-24/ISRG_morning.json