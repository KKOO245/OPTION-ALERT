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


## TSLA---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
TSLA  昨收 393.52 → 今开 399.25（+1.5%） | 较昨收变动（含盘初走势） ｜ 今日高 399.50 ｜ 低 393.00

Options: P/C成交量 0.40 | OI比 0.57 | ATM IV 18.4% | Skew 0.9pp | Term 2.17 | ExpMove ±1.6%（近端） | Rank 20%
量化视角： IV 历史低位（Rank 20%，期权偏便宜）｜期限结构正常偏陡（Term 2.17）｜保护溢价薄（Skew 0.9pp）｜存量 Call 偏重（OI比 0.57）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.40×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.57×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-28（3D）±1.6% ｜ 12-30（5D）±2.8% ｜ 12-31（6D）±3.3% ｜ 01-04（10D）±4.0%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 82,243,196 | GEX Change vs 上次快照 -8,450,279 | Flip: Primary Flip: 375.75（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 993 / LOW 341 / INVALID 1158
结构观察区: Primary Flip 375.75（全链重定价，覆盖 100%）
最近结构参考: Flip 376（现价高于该位 4.4%）
量化视角： 正 Gamma（8224万，无历史分位）｜正 Gamma 减弱（845万）｜现价位于 Flip 上方 4.36%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 388（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 376（全链重定价，覆盖 100%）。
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
存量OI: C 23.3k / P 13.2k，今日变化ΔOI: C +0 / P +0，平值价格ATM: C $3.56 / P $2.63 ｜ ATM IV 18.4%，净 delta 敞口 0 shares
仓位参考: Max Pain 388 ｜ Call Wall 400（+2.0%，弱）（OI 2.8k） ｜ Put Wall 385（-1.8%，弱）（OI 1.2k）
量化解读： 存量 Call 重｜ATM IV 18.4%｜历史 Rank 20%（近端代理）｜IV/RV 0.37×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 0 股

12-30（Activity LOW）仓位参考: Max Pain 398 ｜ Call Wall 397.5（+1.4%）（OI 5.3k） ｜ Put Wall 400（+2.0%）（OI 2.7k）

12-31（Activity LOW）仓位参考: Max Pain 380 ｜ Call Wall 400（+2.0%，弱）（OI 12.4k） ｜ Put Wall 390（-0.5%，弱）（OI 5.1k）

01-04（Activity LOW）仓位参考: Max Pain 385 ｜ Call Wall 390（-0.5%）（OI 1.3k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-25/TSLA_morning.json