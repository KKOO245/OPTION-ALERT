# 期权晚报 2026-12-24（快照 21:01 ET）

📊 市场环境

SPY $740.23 ｜ QQQ $680.84
VIX 14.82 ↓5.5%（5D -27.3%） ｜ Vol Regime: LOW
CNN 恐惧贪婪 54.3（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-11-23 15:15） —— 已自动降级 ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览: 今日无重点项（机械检查 highlight_v1）


## ISRG---YAHOO

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
ISRG: 今开 438.80 → 收盘 438.28（-0.1%） ｜ 今日高 440.00 ｜ 低 436.07 ｜ 昨收 436.00 → 收盘 438.28（+0.5%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 1.11 | OI比 1.14 | ATM IV 26.9% | Skew 1.1pp | Term 1.58 | ExpMove ±2.6%（近端） | Rank 7%
量化视角： IV 历史低位（Rank 7%，期权偏便宜）｜期限结构正常偏陡（Term 1.58）｜保护溢价薄（Skew 1.1pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 1.11×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 1.14×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-31（7D）±2.6% ｜ 01-08（15D）±5.7% ｜ 01-15（22D）±7.2%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 1,183,171 | GEX Change vs 上次快照 -565,115 | Flip: Primary Flip: 425.20（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 98%（带内） ｜ IV 有效性: VALID 222 / LOW 120 / INVALID 37
结构观察区: Primary Flip 425.20（全链重定价，覆盖 98%）
Call Wall 480（现价低于该位 8.7%）
最近结构参考: Flip 425（现价高于该位 3.1%）
量化视角： 正 Gamma（118万，无历史分位）｜正 Gamma 减弱（57万）｜现价位于 Flip 上方 3.08%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 420（MaxPain，仅结算参考）；上方 480（Call Wall）。
• Gamma 区域：切换参考 425（全链重定价，覆盖 98%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 515.0P — Vol 0 | 最新价 $107.00 | OI 0→1 (ΔOI +1张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: LOW | 完整度: HIGH
   ⇒ 净增1张（量数据缺失），以日内换手为主
量化视角： 1 个事件合计 ΔOI ≈ 1 张（Put 1 / Call 0），跨 1 个期限｜有实质成本保护 1 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-31  C +0 / P +0 ｜ Activity LOW ｜ 7D
01-08  C +0 / P +0 ｜ Activity LOW ｜ 15D
01-15  C +0 / P +1 ｜ Activity LOW ｜ 22D
01-22  C +0 / P +0 ｜ Activity LOW ｜ 29D

📆 12-31 Forward Structure
存量OI: C 0.9k / P 1.0k，今日变化ΔOI: C +0 / P +0，平值价格ATM: C $5.00 / P $6.60 ｜ ATM IV 26.9%，净 delta 敞口 0 shares
仓位参考: Max Pain 420 ｜ Call Wall 450（+2.7%）（OI 0.2k） ｜ Put Wall 400（-8.7%）（OI 0.3k）
量化解读： 存量两侧均衡｜ATM IV 26.9%｜历史 Rank 7%（近端代理）｜IV/RV 0.95×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 0 股

01-08（Activity LOW）仓位参考: Max Pain 410 ｜ Call Wall 445（+1.5%，弱）（OI 87） ｜ Put Wall 400（-8.7%，弱）（OI 16）

01-15（Activity LOW）仓位参考: Max Pain 430 ｜ Call Wall 480（+9.5%）（OI 2.0k） ｜ Put Wall 400（-8.7%，弱）（OI 0.8k）

01-22（Activity LOW）仓位参考: Max Pain 415 ｜ Call Wall 460（+5.0%，弱）（OI 97）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-24/ISRG_evening.json