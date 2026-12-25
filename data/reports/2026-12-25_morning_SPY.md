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


## SPY---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SPY  昨收 740.23 → 今开 736.62（-0.5%） | 较昨收变动（含盘初走势） ｜ 今日高 740.47 ｜ 低 736.27

Options: P/C成交量 0.54 | OI比 0.72 | ATM IV 5.5% | Skew 0.6pp | Term 2.11 | ExpMove ±0.5%（近端） | Rank 2%
量化视角： IV 历史低位（Rank 2%，期权偏便宜）｜期限结构正常偏陡（Term 2.11）｜保护溢价薄（Skew 0.6pp）｜存量 Call 偏重（OI比 0.72）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.54×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.72×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 85% ｜ P/C OI(近端) 0%
量化视角的组合解读： Gamma 异常偏正（GEX 分位 85%）｜近端持仓极端 Call 重（P/C OI 分位 0%，历史极低区）｜⚠️ 需重点观察：持仓极端 + Gamma 异常侧组合——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-28（3D）±0.5% ｜ 12-29（4D）±0.7% ｜ 12-30（5D）±0.8% ｜ 12-31（6D）±0.0%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 1,607,121,081 | GEX Change vs 上次快照 0 | Flip: Primary Flip: 727.96（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 97%（带内） ｜ IV 有效性: VALID 2573 / LOW 498 / INVALID 2523
结构观察区: Primary Flip 727.96（全链重定价，覆盖 97%）
Call Wall 750（现价低于该位 1.3%）
最近结构参考: Call Wall 750（现价低于该位 1.3%）
量化视角： 正 Gamma（16.07亿，历史分位偏正区，比 85% 的交易日更正）｜正 Gamma 减弱（0万）｜现价位于 Flip 上方 1.69%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 725（MaxPain，仅结算参考）；上方 750（Call Wall）。
• Gamma 区域：切换参考 728（全链重定价，覆盖 97%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-28  C +0 / P +0 ｜ Activity LOW ｜ 3D
12-29  C +0 / P +0 ｜ Activity LOW ｜ 4D
12-30  C +0 / P +0 ｜ Activity LOW ｜ 5D
12-31  C +0 / P +0 ｜ Activity LOW ｜ 6D

📆 12-28 Forward Structure
存量OI: C 133.0k / P 95.4k，今日变化ΔOI: C +0 / P +0，平值价格ATM: C $1.54 / P $1.95 ｜ ATM IV 5.5%，净 delta 敞口 0 shares
仓位参考: Max Pain 725 ｜ Call Wall 736（-0.6%，弱）（OI 10.4k） ｜ Put Wall 725（-2.1%，弱）（OI 4.6k）
量化解读： 存量 Call 重｜ATM IV 5.5%｜历史 Rank 2%（近端代理）｜IV/RV 0.24×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 0 股

12-29（Activity LOW）仓位参考: Max Pain 725 ｜ Call Wall 750（+1.3%，弱）（OI 3.9k） ｜ Put Wall 724（-2.2%，弱）（OI 5.6k）

12-30（Activity LOW）仓位参考: Max Pain 727 ｜ Call Wall 725（-2.1%，弱）（OI 3.9k） ｜ Put Wall 729（-1.5%，弱）（OI 5.1k）

12-31（Activity LOW）仓位参考: Max Pain 725 ｜ Call Wall 745（+0.6%，弱）（OI 64.6k） ｜ Put Wall 730（-1.4%，弱）（OI 29.4k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-25/SPY_morning.json