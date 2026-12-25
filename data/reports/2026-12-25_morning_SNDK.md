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


## SNDK---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SNDK  昨收 87.46 → 今开 86.46（-1.1%） | 较昨收变动（含盘初走势） ｜ 今日高 91.51 ｜ 低 86.44

Options: P/C成交量 0.52 | OI比 0.62 | ATM IV 64.4% | Skew 1.7pp | Term 1.19 | ExpMove ±7.1%（近端） | Rank 17%
量化视角： IV 历史低位（Rank 17%，期权偏便宜）｜期限结构正常偏陡（Term 1.19）｜保护溢价薄（Skew 1.7pp）｜存量 Call 偏重（OI比 0.62）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.52×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.62×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-31（6D）±7.1% ｜ 01-08（14D）±12.0% ｜ 01-15（21D）±11.6% ｜ 01-22（28D）±17.8%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 7,535,266 | GEX Change vs 上次快照 -527,007 | Flip: Primary Flip: 84.96（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 475 / LOW 404 / INVALID 351
结构观察区: Primary Flip 84.96（全链重定价，覆盖 100%）
最近结构参考: Flip 85（现价高于该位 2.8%）
量化视角： 正 Gamma（754万，无历史分位）｜正 Gamma 减弱（53万）｜现价位于 Flip 上方 2.75%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 89（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 85（全链重定价，覆盖 100%）。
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
存量OI: C 107.0k / P 66.4k，今日变化ΔOI: C +0 / P +0，平值价格ATM: C $3.10 / P $3.10 ｜ ATM IV 64.4%，净 delta 敞口 0 shares
仓位参考: Max Pain 89 ｜ Call Wall 92（+5.4%，弱）（OI 8.8k） ｜ Put Wall 88.75（+1.7%）（OI 8.6k）
量化解读： 存量 Call 重｜ATM IV 64.4%｜历史 Rank 17%（近端代理）｜IV/RV 0.65×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 0 股

01-08（Activity LOW）仓位参考: Max Pain 90 ｜ Call Wall 90（+3.1%，弱）（OI 1.7k） ｜ Put Wall 80（-8.4%，弱）（OI 2.5k）

01-15（Activity LOW）仓位参考: Max Pain 92 ｜ Call Wall 88.75（+1.7%，弱）（OI 23.3k） ｜ Put Wall 87.5（+0.2%，弱）（OI 23.3k）

01-22（Activity LOW）仓位参考: Max Pain 90 ｜ Call Wall 90（+3.1%，弱）（OI 1.2k） ｜ Put Wall 85（-2.6%，弱）（OI 0.7k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-25/SNDK_morning.json