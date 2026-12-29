# 期权晨报 2026-12-29（快照 10:21 ET）

📊 市场环境

SPY $736.06 ｜ QQQ $674.72
VIX 15.54 ↑0.7%（5D -8.6%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 49.2（neutral）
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
XBI  昨收 155.30 → 今开 154.95（-0.2%） | 较昨收变动（含盘初走势） ｜ 今日高 156.65 ｜ 低 154.62

Options: P/C成交量 0.99 | OI比 1.61 | ATM IV 36.3% | Skew -13.6pp | Term 0.85 | ExpMove ±1.7%（近端） | Rank 63%
量化视角： IV 中性（Rank 63%）｜期限结构倒挂（Term 0.85，近月 IV 高于远月）｜Put 保护异常便宜（Skew -13.6pp，Put IV < Call IV）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.99×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 1.61×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 12-31（2D）±1.7% ｜ 01-08（10D）±3.2% ｜ 01-15（17D）±4.9% ｜ 01-22（24D）±7.2%
   ⇒ IV–VIX Spread: +20.8pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -14,240,821 | GEX Change vs 上次快照 -5,997,015 | Flip: Primary Flip: 159.21（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 97%（带内） ｜ IV 有效性: VALID 304 / LOW 133 / INVALID 37
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 159.21（全链重定价，覆盖 97%）
Put Wall 150（弱结构｜现价高于该位 3.6%）
最近结构参考: Flip 159（现价低于该位 2.4%）
量化视角： 负 Gamma（1424万，无历史分位）｜负 Gamma 加深（600万）｜现价位于 Flip 下方 2.39%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 150（Put Wall，弱结构）；上方 158（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 159（全链重定价，覆盖 97%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-31  C N/A / P N/A ｜ Activity N/A ｜ 2D
01-08  C N/A / P N/A ｜ Activity N/A ｜ 10D
01-15  C N/A / P N/A ｜ Activity N/A ｜ 17D
01-22  C N/A / P N/A ｜ Activity N/A ｜ 24D
※ ΔOI 口径：基准重建（中间有数据缺口，ΔOI 不计算） —— 上次可用快照为 2026-12-24，中间缺 2 个交易日；ΔOI 是 3 天累计值而非日环比，不出数

📆 12-31 Forward Structure
存量OI: C 3.7k / P 6.0k，今日变化ΔOI: 不计算（基准重建，见上方口径说明），平值价格ATM: C $1.59 / P $1.06 ｜ ATM IV 36.3%
仓位参考: Max Pain 158 ｜ Call Wall 162（+4.2%，弱）（OI 0.5k） ｜ Put Wall 154（-0.9%，弱）（OI 1.0k）
量化解读： 存量 Put 重｜ATM IV 36.3%｜历史 Rank 63%（近端代理）｜IV/RV 1.60×（近似）｜期限倒挂（近端 IV > 远月）

01-08（Activity LOW）仓位参考: Max Pain 158 ｜ Call Wall 160（+3.0%）（OI 0.3k） ｜ Put Wall 152（-2.2%，弱）（OI 0.4k）

01-15（Activity LOW）仓位参考: Max Pain 152 ｜ Call Wall 165（+6.2%，弱）（OI 5.3k） ｜ Put Wall 150（-3.5%，弱）（OI 7.8k）

01-22（Activity LOW）仓位参考: Max Pain 158 ｜ Call Wall 161（+3.6%，弱）（OI 88） ｜ Put Wall 151（-2.8%，弱）（OI 69）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 1（? put_buy_confirmation）
验证状态: N=141 ｜ OOS Lift N/A ｜ CI 下界 N/A
历史验证卡（独立Episode）: 命中率 41.1%（95% CI 27.2%-55.0%） ｜ 同标的×月基率 39.2% ｜ 超额 +1.9pp
证据等级: 观察级：与基率不可区分（不可作为信号）
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，未达验证资格（N=141）：regimes=0 < 2；OOS Lift N/A < +5pp；95% CI 下界 N/A 未 > 0；OOS 不可计算（规则冻结后数据不足）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-29/XBI_morning.json