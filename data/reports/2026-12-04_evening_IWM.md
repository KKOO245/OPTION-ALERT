# 期权晚报 2026-12-04（快照 21:00 ET）

📊 市场环境

SPY $728.08 ｜ QQQ $654.41
VIX 21.67 ↑17.4%（5D -9.0%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 39.8（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据来源：全部更新自 2026-12-04

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周五 12-04 08:30　【高】Non Farm Payrolls　预测 90 ｜ 实际 -6 ｜ 前值 144　✅ 今日已公布
- 周五 12-04 08:30　【高】失业率　预测 4.1 ｜ 实际 4 ｜ 前值 4.1　✅ 今日已公布
- 周五 12-04 10:00　【高】密歇根消费者信心 Consumer Sentiment Prel　预测 53 ｜ 实际 55.7 ｜ 前值 51　✅ 今日已公布

🔍 重点速览: 今日无重点项（机械检查 highlight_v1）

📌 周末待办：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull
• 数据归档：明天（周六）10:30 自动运行，请保持电脑开机；若未自动运行，手动执行：D:\git\python\python.exe C:\Users\Kody\Documents\Codex\2026-08-17\xian\work\OPTION-ALERT\scripts\archive_eod.py


## IWM

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
IWM: 今开 277.01 → 收盘 275.80（-0.4%） ｜ 今日高 278.25 ｜ 低 275.25 ｜ 昨收 276.71 → 收盘 275.80（-0.3%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 1.30 | OI比 1.03 | ATM IV 13.4% | Skew 3.0pp | Term 1.42 | ExpMove ±1.0%（近端） | Rank 0%
量化视角： IV 历史低位（Rank 0%，期权偏便宜）｜期限结构正常偏陡（Term 1.42）｜保护溢价中性（Skew 3.0pp）｜当日成交偏 Put（P/C量 1.30）——观察点，非方向信号
   ⇒ Put/Call Volume: 1.30×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 1.03×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-07（3D）±1.0% ｜ 12-08（4D）±1.3% ｜ 12-09（5D）±1.8% ｜ 12-10（6D）±2.0%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -433,554,679 | GEX Change vs 上次快照 -91,299,125 | Flip: Primary Flip: 281.53（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 96%（带内） ｜ IV 有效性: VALID 1203 / LOW 137 / INVALID 1352
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 281.53（全链重定价，覆盖 96%）
Put Wall 250（弱结构｜现价高于该位 10.3%） | Call Wall 300（弱结构｜现价低于该位 8.1%）
最近结构参考: Flip 282（现价低于该位 2.0%）
量化视角： 负 Gamma（4.34亿，无历史分位）｜负 Gamma 加深（9130万）｜现价位于 Flip 下方 2.04%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 250（Put Wall，弱结构） / 274（MaxPain，仅结算参考）；上方 300（Call Wall，弱结构）。
• Gamma 区域：切换参考 282（全链重定价，覆盖 96%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-07  C +0 / P +0 ｜ Activity LOW ｜ 3D
12-08  C +0 / P +0 ｜ Activity LOW ｜ 4D
12-09  C +0 / P +0 ｜ Activity LOW ｜ 5D
12-10  C +0 / P +0 ｜ Activity LOW ｜ 6D

📆 12-07 Forward Structure
存量OI: C 18.0k / P 18.5k，今日变化ΔOI: C +0 / P +0，平值价格ATM: C $1.22 / P $1.46 ｜ ATM IV 13.4%，净 delta 敞口 0 shares
仓位参考: Max Pain 274 ｜ Call Wall 282（+2.2%，弱）（OI 2.3k） ｜ Put Wall 267（-3.2%）（OI 3.2k）
量化解读： 存量两侧均衡｜ATM IV 13.4%｜历史 Rank 0%（近端代理）｜IV/RV 0.59×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 0 股

12-08（Activity LOW）仓位参考: Max Pain 274 ｜ Call Wall 281（+1.9%，弱）（OI 2.3k） ｜ Put Wall 252.5（-8.4%）（OI 2.3k）

12-09（Activity LOW）仓位参考: Max Pain 274 ｜ Call Wall 286（+3.7%）（OI 2.4k） ｜ Put Wall 270（-2.1%）（OI 1.2k）

12-10（Activity LOW）仓位参考: Max Pain 276 ｜ Call Wall 287（+4.1%）（OI 5.6k） ｜ Put Wall 268（-2.8%）（OI 16.2k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-04/IWM_evening.json