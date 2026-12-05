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


## SPY

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SPY: 今开 734.11 → 收盘 728.08（-0.8%） ｜ 今日高 736.20 ｜ 低 725.66 ｜ 昨收 739.18 → 收盘 728.08（-1.5%）
Target 等待验证: 3D 收盘涨跌 <= -0.02（3D） — PENDING（评估日 ≈ 2026-12-09，窗口结束前不做对错判定）

Options: P/C成交量 1.07 | OI比 1.08 | ATM IV 13.6% | Skew 2.9pp | Term 1.25 | ExpMove ±1.0%（近端） | Rank 53%
量化视角： IV 中性（Rank 53%）｜期限结构正常偏陡（Term 1.25）｜保护溢价中性（Skew 2.9pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 1.07×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 1.08×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量接近均衡
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 38% ｜ P/C OI(近端) 3%
量化视角的组合解读： Gamma 处于历史中位（GEX 分位 38%）｜近端持仓极端 Call 重（P/C OI 分位 3%，历史极低区）——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-07（3D）±1.0% ｜ 12-08（4D）±1.3% ｜ 12-09（5D）±1.7% ｜ 12-10（6D）±2.0%
   ⇒ IV–VIX Spread: -8.1pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -787,131,853 | GEX Change vs 上次快照 -252,037,820 | Flip: Primary Flip: 738.93（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 2957 / LOW 223 / INVALID 2636
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 738.93（全链重定价，覆盖 99%）
最近结构参考: Flip 739（现价低于该位 1.5%）
量化视角： 负 Gamma（7.87亿，历史分位 38%，中性区）｜负 Gamma 加深（2.52亿）｜现价位于 Flip 下方 1.47%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 735（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 739（全链重定价，覆盖 99%）。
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
存量OI: C 121.0k / P 130.9k，今日变化ΔOI: C +0 / P +0，平值价格ATM: C $3.46 / P $3.78 ｜ ATM IV 13.6%，净 delta 敞口 0 shares
仓位参考: Max Pain 735 ｜ Call Wall 740（+1.6%，弱）（OI 6.7k） ｜ Put Wall 710（-2.5%，弱）（OI 7.0k）
量化解读： 存量两侧均衡｜ATM IV 13.6%｜历史 Rank 53%（近端代理）｜IV/RV 0.53×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 0 股

12-08（Activity LOW）仓位参考: Max Pain 735 ｜ Call Wall 749（+2.9%，弱）（OI 4.0k） ｜ Put Wall 715（-1.8%，弱）（OI 5.9k）

12-09（Activity LOW）仓位参考: Max Pain 738 ｜ Call Wall 747（+2.6%，弱）（OI 5.8k）

12-10（Activity LOW）仓位参考: Max Pain 740 ｜ Call Wall 745（+2.3%，弱）（OI 5.0k） ｜ Put Wall 730（+0.3%，弱）（OI 40.3k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 1（? put_buy_confirmation）
验证状态: N=111 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=111）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-04/SPY_evening.json