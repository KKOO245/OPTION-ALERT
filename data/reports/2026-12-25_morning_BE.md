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


## BE---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
BE  昨收 212.42 → 今开 217.54（+2.4%） | 较昨收变动（含盘初走势） ｜ 今日高 220.74 ｜ 低 211.35

Options: P/C成交量 0.73 | OI比 0.48 | ATM IV 59.3% | Skew 1.8pp | Term 1.18 | ExpMove ±6.8%（近端） | Rank 10%
量化视角： IV 历史低位（Rank 10%，期权偏便宜）｜期限结构正常偏陡（Term 1.18）｜保护溢价薄（Skew 1.8pp）｜存量 Call 偏重（OI比 0.48）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.73×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.48×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-31（6D）±6.8% ｜ 01-08（14D）±10.8% ｜ 01-15（21D）±13.9% ｜ 01-22（28D）±15.9%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 6,330,428 | GEX Change vs 上次快照 -175,766 | Flip: Primary Flip: 197.56（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 388 / LOW 104 / INVALID 194
结构观察区: Primary Flip 197.56（全链重定价，覆盖 100%）
Call Wall 200（弱结构｜现价高于该位 6.0%）
最近结构参考: Call Wall 200（现价高于该位 6.0%）
量化视角： 正 Gamma（633万，无历史分位）｜正 Gamma 减弱（18万）｜现价位于 Flip 上方 7.31%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 200（MaxPain，仅结算参考） / 200（Call Wall，弱结构）。
• Gamma 区域：切换参考 198（全链重定价，覆盖 100%）。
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
存量OI: C 26.0k / P 12.6k，今日变化ΔOI: C +0 / P +0，平值价格ATM: C $7.00 / P $7.30 ｜ ATM IV 59.3%，净 delta 敞口 0 shares
仓位参考: Max Pain 200 ｜ Call Wall 230（+8.5%，弱）（OI 2.7k） ｜ Put Wall 200（-5.7%，弱）（OI 1.1k）
量化解读： 存量 Call 重｜ATM IV 59.3%｜历史 Rank 10%（近端代理）｜IV/RV 0.70×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 0 股

01-08（Activity LOW）仓位参考: Max Pain 200 ｜ Call Wall 210（-0.9%，弱）（OI 0.7k） ｜ Put Wall 215（+1.4%，弱）（OI 0.3k）

01-15（Activity LOW）仓位参考: Max Pain 170 ｜ Call Wall 200（-5.7%，弱）（OI 8.8k） ｜ Put Wall 200（-5.7%，弱）（OI 4.5k）

01-22（Activity LOW）仓位参考: Max Pain 200 ｜ Call Wall 220（+3.8%，弱）（OI 0.3k） ｜ Put Wall 200（-5.7%，弱）（OI 84）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-25/BE_morning.json