# 期权晚报 2026-12-24（快照 16:40 ET）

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

Options: P/C成交量 0.38 | OI比 0.63 | ATM IV 19.5% | Skew -27.2pp | Term 2.14 | ExpMove ±2.6%（近端） | Rank 7%
量化视角： IV 历史低位（Rank 7%，期权偏便宜）｜期限结构正常偏陡（Term 2.14）｜Put 保护异常便宜（Skew -27.2pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.63）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.38×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.63×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-31（7D）±2.6% ｜ 01-08（15D）±5.7% ｜ 01-15（22D）±7.2%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 1,927,253 | GEX Change vs 上次快照 178,968 | Flip: Primary Flip: 422.56（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 95%（带内） ｜ IV 有效性: VALID 245 / LOW 187 / INVALID 48
结构观察区: Primary Flip 422.56（全链重定价，覆盖 95%）
Call Wall 480（现价低于该位 8.7%）
最近结构参考: Flip 423（现价高于该位 3.7%）
量化视角： 正 Gamma（193万，无历史分位）｜正 Gamma 增强（+18万）｜现价位于 Flip 上方 3.72%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 415（MaxPain，仅结算参考）；上方 480（Call Wall）。
• Gamma 区域：切换参考 423（全链重定价，覆盖 95%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 510.0C — Vol 5 | 最新价 $0.70 | OI 112→312 (ΔOI +200张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增200张（+178.6% vs前日OI），值得跟踪（方向未知）
01-22 415.0P — Vol 26 | 最新价 $8.94 | OI 1→148 (ΔOI +147张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增147张（+14700.0% vs前日OI），值得跟踪（方向未知）
12-31 450.0C — Vol 10 | 最新价 $2.25 | OI 89→194 (ΔOI +105张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增105张（+118.0% vs前日OI），值得跟踪（方向未知）
01-15 460.0C — Vol 29 | 最新价 $6.67 | OI 292→370 (ΔOI +78张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增78张（+26.7% vs前日OI），值得跟踪（方向未知）
01-22 460.0C — Vol 17 | 最新价 $8.60 | OI 45→97 (ΔOI +52张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增52张（+115.6% vs前日OI），值得跟踪（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 582 张（Put 147 / Call 435），跨 3 个期限｜有实质成本保护 1 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-31  C +0 / P +0 ｜ Activity LOW ｜ 7D
01-08  C +0 / P +0 ｜ Activity LOW ｜ 15D
01-15  C +0 / P -1 ｜ Activity LOW ｜ 22D
01-22  C +0 / P +0 ｜ Activity LOW ｜ 29D

📆 12-31 Forward Structure
存量OI: C 0.9k / P 1.0k，今日变化ΔOI: C +0 / P +0，平值价格ATM: C $5.00 / P $6.60 ｜ ATM IV 25.1%，净 delta 敞口 0 shares
仓位参考: Max Pain 420 ｜ Call Wall 450（+2.7%）（OI 0.2k） ｜ Put Wall 400（-8.7%）（OI 0.3k）
量化解读： 存量两侧均衡｜ATM IV 25.1%｜历史 Rank 7%（近端代理）｜IV/RV 0.89×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 0 股

01-08（Activity LOW）仓位参考: Max Pain 410 ｜ Call Wall 445（+1.5%，弱）（OI 87） ｜ Put Wall 400（-8.7%，弱）（OI 16）

01-15（Activity LOW）仓位参考: Max Pain 430 ｜ Call Wall 480（+9.5%）（OI 2.0k） ｜ Put Wall 400（-8.7%，弱）（OI 0.8k）

01-22（Activity LOW）仓位参考: Max Pain 415 ｜ Call Wall 460（+5.0%，弱）（OI 97）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-24/ISRG_evening.json