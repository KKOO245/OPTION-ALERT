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


## QQQ---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
QQQ  昨收 680.84 → 今开 679.05（-0.3%） | 较昨收变动（含盘初走势） ｜ 今日高 683.49 ｜ 低 678.54

Options: P/C成交量 0.69 | OI比 1.64 | ATM IV 8.2% | Skew 1.7pp | Term 2.07 | ExpMove ±0.7%（近端） | Rank 3%
量化视角： IV 历史低位（Rank 3%，期权偏便宜）｜期限结构正常偏陡（Term 2.07）｜保护溢价薄（Skew 1.7pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.69×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 1.64×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Put-dominant
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 89% ｜ P/C OI(近端) 51%
量化视角的组合解读： Gamma 异常偏正（GEX 分位 89%）｜近端持仓结构中性（P/C OI 分位 51%）——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-28（3D）±0.7% ｜ 12-29（4D）±1.0% ｜ 12-30（5D）±1.3% ｜ 12-31（6D）±0.0%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 472,347,278 | GEX Change vs 上次快照 -44,613,680 | Flip: Primary Flip: 669.58（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 97%（带内） ｜ IV 有效性: VALID 2284 / LOW 424 / INVALID 2662
结构观察区: Primary Flip 669.58（全链重定价，覆盖 97%）
Call Wall 700（弱结构｜现价低于该位 2.9%）
最近结构参考: Flip 670（现价高于该位 1.5%）
量化视角： 正 Gamma（4.72亿，历史分位偏正区，比 89% 的交易日更正）｜正 Gamma 减弱（4461万）｜现价位于 Flip 上方 1.52%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 669（MaxPain，仅结算参考）；上方 700（Call Wall，弱结构）。
• Gamma 区域：切换参考 670（全链重定价，覆盖 97%）。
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
存量OI: C 68.6k / P 112.6k，今日变化ΔOI: C +0 / P +0，平值价格ATM: C $2.39 / P $2.36 ｜ ATM IV 8.2%，净 delta 敞口 0 shares
仓位参考: Max Pain 669 ｜ Call Wall 690（+1.5%，弱）（OI 6.7k） ｜ Put Wall 670（-1.4%，弱）（OI 9.4k）
量化解读： 存量 Put 重｜ATM IV 8.2%｜历史 Rank 3%（近端代理）｜IV/RV 0.26×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 0 股

12-29（Activity LOW）仓位参考: Max Pain 665 ｜ Call Wall 670（-1.4%）（OI 18.3k） ｜ Put Wall 665（-2.2%）（OI 21.2k）

12-30（Activity LOW）仓位参考: Max Pain 667 ｜ Call Wall 695（+2.2%，弱）（OI 4.7k） ｜ Put Wall 660（-2.9%，弱）（OI 1.7k）

12-31（Activity LOW）仓位参考: Max Pain 665 ｜ Call Wall 700（+3.0%，弱）（OI 26.2k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-25/QQQ_morning.json