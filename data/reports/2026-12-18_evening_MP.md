# 期权晚报 2026-12-18（快照 16:41 ET）

📊 市场环境

SPY $727.39 ｜ QQQ $677.90
VIX 17.39 ↓14.7%（5D -25.2%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 40.4（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-11-23 17:05） —— 已自动降级 ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-24 34C ΔOI +124（距现价 -3.2%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）

📌 周末待办：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull
• 数据归档：明天（周六）10:30 自动运行，请保持电脑开机；若未自动运行，手动执行：D:\git\python\python.exe C:\Users\Kody\Documents\Codex\2026-08-17\xian\work\OPTION-ALERT\scripts\archive_eod.py


## MP---YAHOO

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
MP: 今开 32.57 → 收盘 35.11（+7.8%） ｜ 今日高 35.23 ｜ 低 32.55 ｜ 昨收 33.20 → 收盘 35.11（+5.8%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.55 | OI比 0.37 | ATM IV 41.2% | Skew -81.0pp | Term 1.52 | ExpMove ±6.7%（近端） | Rank 2%
量化视角： IV 历史低位（Rank 2%，期权偏便宜）｜期限结构正常偏陡（Term 1.52）｜Put 保护异常便宜（Skew -81.0pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.37）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.55×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.37×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-24（6D）±6.7% ｜ 12-31（13D）±9.4% ｜ 01-08（21D）±13.6% ｜ 01-15（28D）±13.6%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) nan | GEX Change vs 上次快照 nan | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 待盘点 ｜ IV 有效性: VALID 245 / LOW 119 / INVALID 27
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: NO_CROSS
量化视角： 正 Gamma（nan万，无历史分位）｜GEX 变化（nan万）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 40（MaxPain，仅结算参考）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-24 39.5C — Vol 32 | 最新价 $0.06 | OI 0→111 (ΔOI +111张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: LOW | 完整度: HIGH
   ⇒ 净增111张（量数据缺失），以日内换手为主
量化视角： 1 个事件合计 ΔOI ≈ 111 张（Put 0 / Call 111），跨 1 个期限——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +0.2k / P +71 ｜ Activity MEDIUM △ ｜ 6D
12-31  C +0.1k / P +49 ｜ Activity MEDIUM △ ｜ 13D
01-08  C +71 / P +0.1k ｜ Activity HIGH ｜ 21D
01-15  C +0.2k / P -0.2k ｜ Activity MEDIUM △ ｜ 28D

📆 12-24 Forward Structure
存量OI: C 2.5k / P 3.7k，今日变化ΔOI: C +0.2k / P +71，平值价格ATM: C $1.16 / P $1.18 ｜ ATM IV 55.9%，净 delta 敞口 7k shares
Top ΔOI: C 34 +124 ｜ P 32 +54
仓位参考: Max Pain 39 ｜ Call Wall 34（-3.2%，弱）（OI 0.1k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 55.9%｜历史 Rank 2%（近端代理）｜IV/RV 1.00×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 7,397 股

12-31（MEDIUM △）Top ΔOI: 35C +96 ｜ 34C +61
12-31（MEDIUM △）仓位参考: Max Pain 37 ｜ Call Wall 35（-0.3%，弱）（OI 0.1k） ｜ Put Wall 35（-0.3%）（OI 0.1k）

📆 01-08 Forward Structure
存量OI: C 1.0k / P 0.7k，今日变化ΔOI: C +71 / P +0.1k，平值价格ATM: C $2.01 / P $2.75 ｜ ATM IV 64.0%，净 delta 敞口 -6k shares
Top ΔOI: P 33 +61 ｜ C 38 +30
仓位参考: Max Pain 40 ｜ Call Wall 38（+8.2%，弱）（OI 81） ｜ Put Wall 33（-6.0%）（OI 0.1k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 64.0%｜历史 Rank 2%（近端代理）｜IV/RV 1.14×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 5,789 股

01-15（MEDIUM △）Top ΔOI: 35P -141 ｜ 45P -102
01-15（MEDIUM △）仓位参考: Max Pain 42 ｜ Call Wall 35（-0.3%，弱）（OI 3.2k） ｜ Put Wall 35（-0.3%，弱）（OI 6.3k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-18/MP_evening.json