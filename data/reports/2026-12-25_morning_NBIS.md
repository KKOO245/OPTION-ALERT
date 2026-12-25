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


## NBIS---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
NBIS  昨收 95.17 → 今开 94.85（-0.3%） | 较昨收变动（含盘初走势） ｜ 今日高 97.60 ｜ 低 94.52

Options: P/C成交量 1.06 | OI比 0.57 | ATM IV 70.3% | Skew 1.1pp | Term 1.19 | ExpMove ±7.8%（近端） | Rank 3%
量化视角： IV 历史低位（Rank 3%，期权偏便宜）｜期限结构正常偏陡（Term 1.19）｜保护溢价薄（Skew 1.1pp）｜存量 Call 偏重（OI比 0.57）——观察点，非方向信号
   ⇒ Put/Call Volume: 1.06×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.57×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-31（6D）±7.8% ｜ 01-08（14D）±12.4% ｜ 01-15（21D）±16.3% ｜ 01-22（28D）±19.5%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 5,256,349 | GEX Change vs 上次快照 -317,857 | Flip: Primary Flip: 90.60（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 393 / LOW 80 / INVALID 137
结构观察区: Primary Flip 90.60（全链重定价，覆盖 100%）
最近结构参考: Flip 91（现价高于该位 4.7%）
量化视角： 正 Gamma（526万，无历史分位）｜正 Gamma 减弱（32万）｜现价位于 Flip 上方 4.74%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 95（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 91（全链重定价，覆盖 100%）。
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
存量OI: C 43.4k / P 24.8k，今日变化ΔOI: C +0 / P +0，平值价格ATM: C $3.75 / P $3.65 ｜ ATM IV 70.3%，净 delta 敞口 0 shares
仓位参考: Max Pain 95 ｜ Call Wall 100（+5.4%，弱）（OI 5.4k） ｜ Put Wall 95（+0.1%，弱）（OI 2.2k）
量化解读： 存量 Call 重｜ATM IV 70.3%｜历史 Rank 3%（近端代理）｜IV/RV 0.61×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 0 股

01-08（Activity LOW）仓位参考: Max Pain 96 ｜ Call Wall 100（+5.4%，弱）（OI 0.7k） ｜ Put Wall 90（-5.2%，弱）（OI 1.1k）

01-15（Activity LOW）仓位参考: Max Pain 100 ｜ Call Wall 100（+5.4%，弱）（OI 10.8k） ｜ Put Wall 100（+5.4%，弱）（OI 10.2k）

01-22（Activity LOW）仓位参考: Max Pain 100 ｜ Call Wall 100（+5.4%，弱）（OI 0.3k） ｜ Put Wall 100（+5.4%，弱）（OI 0.4k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-25/NBIS_morning.json