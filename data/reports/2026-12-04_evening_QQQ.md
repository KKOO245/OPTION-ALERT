# 期权晚报 2026-12-04（快照 16:40 ET）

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

🔍 重点速览
🟡 **近现价集中开仓**: 12-07 649P ΔOI +4,516（距现价 -0.8%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）

📌 周末待办：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull
• 数据归档：明天（周六）10:30 自动运行，请保持电脑开机；若未自动运行，手动执行：D:\git\python\python.exe C:\Users\Kody\Documents\Codex\2026-08-17\xian\work\OPTION-ALERT\scripts\archive_eod.py


## QQQ

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
QQQ: 今开 660.78 → 收盘 654.41（-1.0%） ｜ 今日高 663.90 ｜ 低 652.06 ｜ 昨收 672.16 → 收盘 654.41（-2.6%）
Target 等待验证: 3D 收盘涨跌 <= -0.02（3D） — PENDING（评估日 ≈ 2026-12-09，窗口结束前不做对错判定）

Options: P/C成交量 0.92 | OI比 2.03 | ATM IV 48.7% | Skew 3.1pp | Term 0.55 | ExpMove ±1.6%（近端） | Rank 98%
量化视角： IV 历史高位（Rank 98%，期权偏贵）｜期限结构倒挂（Term 0.55，近月 IV 高于远月）｜保护溢价中性（Skew 3.1pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.92×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 2.03×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Put-dominant
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 23% ｜ P/C OI(近端) 78%
量化视角的组合解读： Gamma 异常偏负（GEX 分位 23%）｜近端持仓结构中性（P/C OI 分位 78%）——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-07（3D）±1.6% ｜ 12-08（4D）±2.2% ｜ 12-09（5D）±2.7% ｜ 12-10（6D）±3.1%
   ⇒ IV–VIX Spread: +27.0pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -425,594,562 | GEX Change vs 上次快照 -38,363,723 | Flip: Primary Flip: 669.27（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 93%（带内） ｜ IV 有效性: VALID 3217 / LOW 508 / INVALID 3361
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 669.27（全链重定价，覆盖 93%）
Put Wall 650（弱结构｜现价高于该位 0.7%）
最近结构参考: Put Wall 650（现价高于该位 0.7%）
量化视角： 负 Gamma（4.26亿，历史分位偏负区，比 77% 的交易日更负）｜负 Gamma 加深（3836万）｜现价位于 Flip 下方 2.22%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 650（Put Wall，弱结构）；上方 661（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 669（全链重定价，覆盖 93%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-07  C +23.3k / P +41.5k ｜ Activity HIGH ｜ 3D
12-08  C +6.4k / P +21.0k ｜ Activity HIGH ｜ 4D
12-09  C +4.7k / P +12.0k ｜ Activity HIGH ｜ 5D
12-10  C +9.1k / P +24.1k ｜ Activity HIGH ｜ 6D

📆 12-07 Forward Structure
存量OI: C 57.8k / P 130.3k，今日变化ΔOI: C +23.3k / P +41.5k，平值价格ATM: C $5.30 / P $5.23 ｜ ATM IV 22.1%，净 delta 敞口 -1.7M shares
Top ΔOI: P 649 +4,516 ｜ P 661 +4,507 ｜ C 670 +4,346
仓位参考: Max Pain 665 ｜ Call Wall 670（+2.4%，弱）（OI 6.7k） ｜ Put Wall 661（+1.0%，弱）（OI 12.1k）
量化解读： 存量 Put 重｜ATM IV 22.1%｜历史 Rank 98%（近端代理）｜IV/RV 0.56×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 1,692,304 股

📆 12-08 Forward Structure
存量OI: C 26.2k / P 69.7k，今日变化ΔOI: C +6.4k / P +21.0k，平值价格ATM: C $7.09 / P $7.08 ｜ ATM IV 25.8%，净 delta 敞口 -864k shares
Top ΔOI: P 660 +7,636 ｜ P 650 +1,406
仓位参考: Max Pain 664 ｜ Call Wall 670（+2.4%，弱）（OI 1.2k） ｜ Put Wall 660（+0.9%，弱）（OI 8.2k）
量化解读： 存量 Put 重｜ATM IV 25.8%｜历史 Rank 98%（近端代理）｜IV/RV 0.65×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 863,857 股

📆 12-09 Forward Structure
存量OI: C 28.3k / P 48.4k，今日变化ΔOI: C +4.7k / P +12.0k，平值价格ATM: C $8.60 / P $9.04 ｜ ATM IV 28.5%，净 delta 敞口 -359k shares
Top ΔOI: P 580 +3,415 ｜ C 700 +1,253 ｜ P 665 +1,004
仓位参考: Max Pain 665 ｜ Call Wall 665（+1.6%）（OI 3.8k） ｜ Put Wall 650（-0.7%，弱）（OI 2.6k）
量化解读： 存量 Put 重｜ATM IV 28.5%｜历史 Rank 98%（近端代理）｜IV/RV 0.72×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 358,844 股

📆 12-10 Forward Structure
存量OI: C 15.4k / P 33.5k，今日变化ΔOI: C +9.1k / P +24.1k，平值价格ATM: C $9.78 / P $10.51 ｜ ATM IV 29.9%，净 delta 敞口 -607k shares
Top ΔOI: P 585 +3,342 ｜ P 565 +2,954 ｜ P 667 +2,540
仓位参考: Max Pain 667 ｜ Call Wall 670（+2.4%，弱）（OI 1.2k） ｜ Put Wall 667（+1.9%，弱）（OI 2.5k）
量化解读： 存量 Put 重｜ATM IV 29.9%｜历史 Rank 98%（近端代理）｜IV/RV 0.76×（近似）｜净 delta 敞口 负 606,941 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location near_put_concentration | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 1（? put_buy_confirmation）
验证状态: N=111 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=111）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-04/QQQ_evening.json