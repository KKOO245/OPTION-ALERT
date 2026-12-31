# 期权晨报 2026-12-31（快照 10:20 ET）

📊 市场环境

SPY $725.20 ｜ QQQ $661.56
VIX 17.55 ↑4.3%（5D +11.9%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 41.7（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-11-26 01:05） —— 已自动降级 ｜ ΔOI 口径：基准重建（中间有数据缺口，ΔOI 不计算）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览: 今日无重点项（机械检查 highlight_v1）


## XBI---YAHOO

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
XBI  昨收 154.72 → 今开 152.27（-1.6%） | 较昨收变动（含盘初走势） ｜ 今日高 152.97 ｜ 低 150.87
⚠️ 标的停更 1 个交易日：以下对比基于 2026-12-29 晚报，趋势与 OI 增仓指标需 1 个交易日数据恢复

Options: P/C成交量 0.94 | OI比 1.64 | ATM IV 34.8% | Skew -16.0pp | Term 0.83 | ExpMove ±1.0% | Rank 56%
量化视角： IV 中性（Rank 56%）｜期限结构倒挂（Term 0.83，近月 IV 高于远月）｜Put 保护异常便宜（Skew -16.0pp，Put IV < Call IV）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.94×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 1.64×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Put-dominant
   ⇒ IV–VIX Spread: +17.2pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -18,348,972 | GEX Change vs 上次快照 -6,116,361 | Flip: Primary Flip: 158.20（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 94%（带内） ｜ IV 有效性: VALID 286 / LOW 151 / INVALID 37
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 158.20（全链重定价，覆盖 94%）
Put Wall 150（弱结构｜现价高于该位 0.7%）
最近结构参考: Put Wall 150（现价高于该位 0.7%）
量化视角： 负 Gamma（1835万，无历史分位）｜负 Gamma 加深（612万）｜现价位于 Flip 下方 4.55%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 150（Put Wall，弱结构）；上方 158（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 158（全链重定价，覆盖 94%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- ⚠️ OI 增仓/异动基于 2026-12-29 快照对比（标的停更 1 个交易日），前几日数据可能失真，请谨慎解读
- 无中高变动事件（全部低等级）
🎯 今日到期（0DTE）
存量OI: C 3.7k / P 6.1k，今日成交量: C 2.5k / P 2.3k，平值价格ATM: C $0.80 / P $0.67 ｜ ATM IV 34.8%，预期波动 ±1.0%，Max Pain 158

📆 Forward Expiration Structure

01-08  C N/A / P N/A ｜ Activity N/A ｜ 8D
01-15  C N/A / P N/A ｜ Activity N/A ｜ 15D
01-22  C N/A / P N/A ｜ Activity N/A ｜ 22D
01-29  C N/A / P N/A ｜ Activity N/A ｜ 29D
※ ΔOI 口径：基准重建（中间有数据缺口，ΔOI 不计算） —— 上次可用快照为 2026-12-29，中间缺 1 个交易日；ΔOI 是 2 天累计值而非日环比，不出数

📆 01-08 Forward Structure
存量OI: C 2.7k / P 3.3k，今日变化ΔOI: 不计算（基准重建，见上方口径说明），ATM IV 31.5%
仓位参考: Max Pain 146 ｜ Call Wall 145（-4.0%）（OI 1.7k） ｜ Put Wall 146（-3.3%）（OI 0.9k）
量化解读： 存量 Put 重｜ATM IV 31.5%｜历史 Rank 56%（近端代理）｜IV/RV 1.40×（近似）｜期限倒挂（近端 IV > 远月）

01-15（Activity LOW）仓位参考: Max Pain 152 ｜ Put Wall 150（-0.7%，弱）（OI 7.8k）

01-22（Activity LOW）仓位参考: Max Pain 158 ｜ Call Wall 160（+6.0%，弱）（OI 26） ｜ Put Wall 151（+0.0%，弱）（OI 69）

01-29（Activity LOW）仓位参考: Max Pain 155 ｜ Put Wall 150（-0.7%，弱）（OI 0.2k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location near_put_concentration | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 1（? put_buy_confirmation）
验证状态: N=141 ｜ OOS Lift N/A ｜ CI 下界 N/A
历史验证卡（独立Episode）: 命中率 41.1%（95% CI 27.2%-55.0%） ｜ 同标的×月基率 39.3% ｜ 超额 +1.9pp
证据等级: 观察级：与基率不可区分（不可作为信号）
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，未达验证资格（N=141）：regimes=0 < 2；OOS Lift N/A < +5pp；95% CI 下界 N/A 未 > 0；OOS 不可计算（规则冻结后数据不足）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-31/XBI_morning.json