# 期权晨报 2026-12-29（快照 10:21 ET）

📊 市场环境

SPY $737.48 ｜ QQQ $678.34
VIX 15.54 ↑0.7%（5D -8.6%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 51.4（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-29 15:20） ｜ ΔOI 口径：基准重建（中间有数据缺口，ΔOI 不计算）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览: 今日无重点项（机械检查 highlight_v1）


## MP---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
MP  昨收 42.09 → 今开 42.50（+1.0%） | 较昨收变动（含盘初走势） ｜ 今日高 44.73 ｜ 低 42.50

Options: P/C成交量 0.28 | OI比 0.45 | ATM IV 99.9% | Skew 4.0pp | Term 0.78 | ExpMove ±6.3%（近端） | Rank 92%
量化视角： IV 历史高位（Rank 92%，期权偏贵）｜期限结构倒挂（Term 0.78，近月 IV 高于远月）｜保护溢价中性（Skew 4.0pp）｜存量 Call 偏重（OI比 0.45）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.28×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.45×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-31（2D）±6.3% ｜ 01-08（10D）±11.1% ｜ 01-15（17D）±16.2% ｜ 01-22（24D）±16.9%
   ⇒ IV–VIX Spread: +84.4pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 13,458,749 | GEX Change vs 上次快照 2,605,632 | Flip: Primary Flip: 38.52（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 97%（带内） ｜ IV 有效性: VALID 243 / LOW 94 / INVALID 217
结构观察区: Primary Flip 38.52（全链重定价，覆盖 97%）
Put Wall 40（弱结构｜现价高于该位 10.5%） | Call Wall 45（弱结构｜现价低于该位 1.8%）
最近结构参考: Call Wall 45（现价低于该位 1.8%）
量化视角： 正 Gamma（1346万，无历史分位）｜正 Gamma 增强（+261万）｜现价位于 Flip 上方 14.72%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 40（Put Wall，弱结构） / 39（MaxPain，仅结算参考）；上方 45（Call Wall，弱结构）。
• Gamma 区域：切换参考 39（全链重定价，覆盖 97%）。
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
存量OI: C 27.2k / P 12.2k，今日变化ΔOI: 不计算（基准重建，见上方口径说明），平值价格ATM: C $1.50 / P $1.30 ｜ ATM IV 99.9%
仓位参考: Max Pain 39 ｜ Call Wall 45（+1.8%，弱）（OI 2.9k） ｜ Put Wall 40（-9.5%，弱）（OI 1.7k）
量化解读： 存量 Call 重｜ATM IV 99.9%｜历史 Rank 92%（近端代理）｜IV/RV 1.36×（近似）｜期限倒挂（近端 IV > 远月）

01-08（Activity LOW）仓位参考: Max Pain 38 ｜ Call Wall 45（+1.8%，弱）（OI 5.4k） ｜ Put Wall 42（-5.0%，弱）（OI 0.3k）

01-15（Activity LOW）仓位参考: Max Pain 40 ｜ Call Wall 45（+1.8%，弱）（OI 10.3k） ｜ Put Wall 40（-9.5%，弱）（OI 9.8k）

01-22（Activity LOW）仓位参考: Max Pain 38 ｜ Call Wall 42（-5.0%，弱）（OI 0.5k） ｜ Put Wall 43（-2.7%，弱）（OI 76）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location near_call_concentration | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 0
验证状态: N=135 ｜ OOS Lift N/A ｜ CI 下界 N/A
历史验证卡（独立Episode）: 命中率 31.1%（95% CI 22.1%-40.1%） ｜ 同标的×月基率 23.4% ｜ 超额 +7.7pp
证据等级: 观察级：与基率不可区分（不可作为信号）
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，未达验证资格（N=135）：regimes=0 < 2；OOS Lift N/A < +5pp；95% CI 下界 N/A 未 > 0；OOS 不可计算（规则冻结后数据不足）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-29/MP_morning.json