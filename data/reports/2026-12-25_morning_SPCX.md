# 期权晨报 2026-12-25（快照 10:20 ET）

📊 市场环境

SPY $740.23 ｜ QQQ $680.84
VIX 14.82 ↑0.0%（5D -14.8%） ｜ Vol Regime: LOW
CNN 恐惧贪婪 54.3（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-25 01:04） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览: 今日无重点项（机械检查 highlight_v1）

📌 周末待办（详情见今晚晚报）：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull
• 月度备份：把 D:\git\EXTERNAL DATA\OPTION-ALERT-DB\options_eod.db 拷贝到网盘/移动盘保存


## SPCX---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SPCX  昨收 155.15 → 今开 156.47（+0.9%） | 较昨收变动（含盘初走势） ｜ 今日高 157.20 ｜ 低 154.90

Options: P/C成交量 0.52 | OI比 0.99 | ATM IV 20.1% | Skew -0.0pp | Term 2.20 | ExpMove ±1.7%（近端） | Rank 50%
量化视角： IV 中性（Rank 50%）｜期限结构正常偏陡（Term 2.20）｜Put 保护异常便宜（Skew -0.0pp，Put IV < Call IV）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.52×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.99×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-28（3D）±1.7% ｜ 12-30（5D）±2.9% ｜ 12-31（6D）±0.0% ｜ 01-04（10D）±3.9%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 107,646,560 | GEX Change vs 上次快照 -1,968,076 | Flip: Primary Flip: 147.04（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 555 / LOW 208 / INVALID 1255
结构观察区: Primary Flip 147.04（全链重定价，覆盖 99%）
Call Wall 160（弱结构｜现价低于该位 3.1%）
最近结构参考: Call Wall 160（现价低于该位 3.1%）
量化视角： 正 Gamma（1.08亿，无历史分位）｜正 Gamma 减弱（197万）｜现价位于 Flip 上方 5.41%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 150（MaxPain，仅结算参考）；上方 160（Call Wall，弱结构）。
• Gamma 区域：切换参考 147（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-28  C +0 / P +0 ｜ Activity LOW ｜ 3D
12-30  C +0 / P +0 ｜ Activity LOW ｜ 5D
12-31  C +0 / P +0 ｜ Activity LOW ｜ 6D
01-04  C +0 / P +0 ｜ Activity LOW ｜ 10D

📆 12-28 Forward Structure
存量OI: C 32.9k / P 32.4k，今日变化ΔOI: C +0 / P +0，平值价格ATM: C $1.38 / P $1.27 ｜ ATM IV 20.1%，净 delta 敞口 0 shares
仓位参考: Max Pain 150 ｜ Call Wall 160（+3.2%，弱）（OI 6.1k） ｜ Put Wall 140（-9.7%，弱）（OI 10.6k）
量化解读： 存量两侧均衡｜ATM IV 20.1%｜历史 Rank 50%（近端代理）｜IV/RV 0.55×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 0 股

12-30（Activity LOW）仓位参考: Max Pain 150 ｜ Call Wall 160（+3.2%，弱）（OI 2.0k） ｜ Put Wall 150（-3.2%，弱）（OI 0.8k）

12-31（Activity LOW）仓位参考: Max Pain 145 ｜ Call Wall 150（-3.2%，弱）（OI 16.0k） ｜ Put Wall 155（+0.0%，弱）（OI 11.4k）

01-04（Activity LOW）仓位参考: Max Pain 150 ｜ Call Wall 160（+3.2%）（OI 1.0k） ｜ Put Wall 150（-3.2%，弱）（OI 0.6k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-25/SPCX_morning.json