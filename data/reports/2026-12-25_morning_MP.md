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


## MP---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
MP  昨收 41.56 → 今开 37.65（-9.4%） | 较昨收变动（含盘初走势） ｜ 今日高 41.90 ｜ 低 36.80

Options: P/C成交量 0.50 | OI比 0.39 | ATM IV 80.3% | Skew -9.9pp | Term 0.82 | ExpMove ±8.7%（近端） | Rank 71%
量化视角： IV 中性（Rank 71%）｜期限结构倒挂（Term 0.82，近月 IV 高于远月）｜Put 保护异常便宜（Skew -9.9pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.39）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.50×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.39×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-31（6D）±8.7% ｜ 01-08（14D）±14.8% ｜ 01-15（21D）±16.5% ｜ 01-22（28D）±16.9%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 10,750,550 | GEX Change vs 上次快照 1,602,582 | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 243 / LOW 64 / INVALID 175
结构观察区: NO_CROSS
Put Wall 40（弱结构｜现价高于该位 7.5%）
最近结构参考: Put Wall 40（现价高于该位 7.5%）
量化视角： 正 Gamma（1075万，无历史分位）｜正 Gamma 增强（+160万）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 40（Put Wall，弱结构） / 38（MaxPain，仅结算参考）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-31  C +0 / P +0 ｜ Activity LOW ｜ 6D
01-08  C +0 / P +0 ｜ Activity LOW ｜ 14D
01-15  C +0 / P +0 ｜ Activity LOW ｜ 21D
01-22  C +0 / P +0 ｜ Activity LOW ｜ 28D

📆 12-31 Forward Structure
存量OI: C 17.9k / P 7.0k，今日变化ΔOI: C +0 / P +0，平值价格ATM: C $1.23 / P $2.50 ｜ ATM IV 80.3%，净 delta 敞口 0 shares
仓位参考: Max Pain 38 ｜ Call Wall 45（+4.7%，弱）（OI 2.0k） ｜ Put Wall 44（+2.3%，弱）（OI 0.6k）
量化解读： 存量 Call 重｜ATM IV 80.3%｜历史 Rank 71%（近端代理）｜IV/RV 1.08×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 0 股

01-08（Activity LOW）仓位参考: Max Pain 38 ｜ Call Wall 45（+4.7%，弱）（OI 6.1k） ｜ Put Wall 42（-2.3%，弱）（OI 0.3k）

01-15（Activity LOW）仓位参考: Max Pain 40 ｜ Call Wall 45（+4.7%，弱）（OI 11.2k） ｜ Put Wall 40（-7.0%，弱）（OI 9.9k）

01-22（Activity LOW）仓位参考: Max Pain 38 ｜ Call Wall 39（-9.3%，弱）（OI 0.5k） ｜ Put Wall 39（-9.3%）（OI 0.1k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-25/MP_morning.json