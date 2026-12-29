# 期权晚报 2026-12-29（快照 16:40 ET）

📊 市场环境

SPY $736.27 ｜ QQQ $674.72
VIX 15.55 ↑0.8%（5D -8.5%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 49.2（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-29 21:40） ｜ ΔOI 口径：基准重建（中间有数据缺口，ΔOI 不计算）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🔴 **Gamma Regime 切换**: POSITIVE → NEGATIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）


## GDX---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
GDX: 今开 76.69 → 收盘 75.25（-1.9%） ｜ 今日高 76.88 ｜ 低 75.19 ｜ 昨收 76.66 → 收盘 75.25（-1.8%）
Target 等待验证: 3D 收盘涨跌 <= -0.02（3D） — PENDING（评估日 ≈ 2027-01-01，窗口结束前不做对错判定）

Options: P/C成交量 0.65 | OI比 1.00 | ATM IV 43.7% | Skew -3.4pp | Term 0.92 | ExpMove ±1.9%（近端） | Rank 64%
量化视角： IV 中性（Rank 64%）｜期限结构正常（Term 0.92）｜Put 保护异常便宜（Skew -3.4pp，Put IV < Call IV）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.65×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 1.00×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-30（1D）±1.9% ｜ 12-31（2D）±2.8% ｜ 01-04（6D）±3.5% ｜ 01-06（8D）±4.5%
   ⇒ IV–VIX Spread: +28.1pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -9,383,559 | GEX Change vs 上次快照 -25,119,205 | Flip: Primary Flip: 75.59（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 95%（带内） ｜ IV 有效性: VALID 419 / LOW 196 / INVALID 615
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 75.59（全链重定价，覆盖 95%）
Put Wall 74（弱结构｜现价高于该位 1.7%） | Call Wall 80（现价低于该位 5.9%）
最近结构参考: Flip 76（现价低于该位 0.4%）
量化视角： 负 Gamma（938万，无历史分位）｜由正转负（2512万）｜现价位于 Flip 下方 0.45%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 74（Put Wall，弱结构）；上方 76（MaxPain，仅结算参考） / 80（Call Wall）。
• Gamma 区域：切换参考 76（全链重定价，覆盖 95%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-30  C N/A / P N/A ｜ Activity N/A ｜ 1D
12-31  C N/A / P N/A ｜ Activity N/A ｜ 2D
01-04  C N/A / P N/A ｜ Activity N/A ｜ 6D
01-06  C N/A / P N/A ｜ Activity N/A ｜ 8D
※ ΔOI 口径：基准重建（中间有数据缺口，ΔOI 不计算） —— 上次可用快照为 2026-12-24，中间缺 2 个交易日；ΔOI 是 3 天累计值而非日环比，不出数

📆 12-30 Forward Structure
存量OI: C 4.2k / P 4.2k，今日变化ΔOI: 不计算（基准重建，见上方口径说明），平值价格ATM: C $0.85 / P $0.54 ｜ ATM IV 43.7%
仓位参考: Max Pain 76 ｜ Call Wall 79（+5.0%）（OI 2.4k） ｜ Put Wall 73（-3.0%）（OI 2.3k）
量化解读： 存量两侧均衡｜ATM IV 43.7%｜历史 Rank 64%（近端代理）｜IV/RV 1.31×（近似）｜期限倒挂（近端 IV > 远月）

12-31（Activity LOW）仓位参考: Max Pain 77 ｜ Call Wall 80（+6.3%，弱）（OI 21.4k） ｜ Put Wall 72（-4.3%）（OI 5.7k）

01-04（Activity LOW）仓位参考: Max Pain 77 ｜ Call Wall 80（+6.3%）（OI 0.2k） ｜ Put Wall 72（-4.3%，弱）（OI 0.2k）

01-06（Activity LOW）仓位参考: Max Pain 75 ｜ Call Wall 80（+6.3%，弱）（OI 47） ｜ Put Wall 72（-4.3%，弱）（OI 8）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location near_put_concentration | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 1（? put_buy_confirmation）
验证状态: N=141 ｜ OOS Lift N/A ｜ CI 下界 N/A
历史验证卡（独立Episode）: 命中率 41.1%（95% CI 27.2%-55.0%） ｜ 同标的×月基率 39.2% ｜ 超额 +1.9pp
证据等级: 观察级：与基率不可区分（不可作为信号）
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，未达验证资格（N=141）：regimes=0 < 2；OOS Lift N/A < +5pp；95% CI 下界 N/A 未 > 0；OOS 不可计算（规则冻结后数据不足）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-29/GDX_evening.json