# 期权晨报 2026-12-25（快照 10:20 ET）

📊 市场环境

SPY $740.23 ｜ QQQ $680.84
VIX 14.82 ↑0.0%（5D -14.8%） ｜ Vol Regime: LOW
CNN 恐惧贪婪 54.3（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-11-26 01:05） —— 已自动降级 ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览: 今日无重点项（机械检查 highlight_v1）

📌 周末待办（详情见今晚晚报）：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull
• 月度备份：把 D:\git\EXTERNAL DATA\OPTION-ALERT-DB\options_eod.db 拷贝到网盘/移动盘保存


## XBI---YAHOO

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
XBI  昨收 157.14 → 今开 157.48（+0.2%） | 较昨收变动（含盘初走势） ｜ 今日高 158.53 ｜ 低 156.50

Options: P/C成交量 0.33 | OI比 1.32 | ATM IV 24.8% | Skew 1.7pp | Term 1.04 | ExpMove ±2.6%（近端） | Rank 8%
量化视角： IV 历史低位（Rank 8%，期权偏便宜）｜期限结构正常（Term 1.04）｜保护溢价薄（Skew 1.7pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.33×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 1.32×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 12-31（6D）±2.6% ｜ 01-08（14D）±5.4% ｜ 01-15（21D）±5.1%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -1,590,737 | GEX Change vs 上次快照 0 | Flip: Primary Flip: 157.91（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 94%（带内） ｜ IV 有效性: VALID 261 / LOW 118 / INVALID 45
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 157.91（全链重定价，覆盖 94%）
Put Wall 150（弱结构｜现价高于该位 4.8%）
最近结构参考: Flip 158（现价低于该位 0.5%）
量化视角： 负 Gamma（159万，无历史分位）｜负 Gamma 加深（0万）｜现价位于 Flip 下方 0.49%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 150（Put Wall，弱结构）；上方 160（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 158（全链重定价，覆盖 94%）。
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
存量OI: C 2.6k / P 3.5k，今日变化ΔOI: C +0 / P +0，平值价格ATM: C $2.13 / P $1.90 ｜ ATM IV 24.8%，净 delta 敞口 0 shares
仓位参考: Max Pain 160 ｜ Call Wall 160（+1.8%，弱）（OI 0.2k） ｜ Put Wall 155（-1.4%，弱）（OI 0.6k）
量化解读： 存量 Put 重｜ATM IV 24.8%｜历史 Rank 8%（近端代理）｜IV/RV 1.01×（近似）｜净 delta 敞口 正 0 股

01-08（Activity LOW）仓位参考: Max Pain 158 ｜ Call Wall 160（+1.8%）（OI 0.3k） ｜ Put Wall 155（-1.4%，弱）（OI 0.1k）

01-15（Activity LOW）仓位参考: Max Pain 150 ｜ Call Wall 165（+5.0%，弱）（OI 5.0k） ｜ Put Wall 150（-4.5%，弱）（OI 7.7k）

01-22（Activity LOW）仓位参考: Max Pain 157 ｜ Call Wall 161（+2.5%，弱）（OI 56） ｜ Put Wall 155（-1.4%）（OI 52）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-25/XBI_morning.json