# 期权晚报 2026-12-24（快照 16:40 ET）

📊 市场环境

SPY $740.23 ｜ QQQ $680.84
VIX 14.82 ↓5.5%（5D -27.3%） ｜ Vol Regime: LOW
CNN 恐惧贪婪 54.3（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-11-26 01:05） —— 已自动降级 ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览: 今日无重点项（机械检查 highlight_v1）


## XBI---YAHOO

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
XBI: 今开 157.48 → 收盘 157.14（-0.2%） ｜ 今日高 158.51 ｜ 低 156.50 ｜ 昨收 157.14 → 收盘 157.14（+0.0%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.58 | OI比 1.84 | ATM IV 22.0% | Skew 49.2pp | Term 1.15 | ExpMove ±2.6%（近端） | Rank 3%
量化视角： IV 历史低位（Rank 3%，期权偏便宜）｜期限结构正常偏陡（Term 1.15）｜保护溢价显著（Skew 49.2pp，Put 明显贵于 Call）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.58×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 1.84×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 12-31（7D）±2.6% ｜ 01-08（15D）±5.4% ｜ 01-15（22D）±5.1%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -12,139,103 | GEX Change vs 上次快照 -7,976,062 | Flip: Primary Flip: 159.80（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 92%（带内） ｜ IV 有效性: VALID 298 / LOW 171 / INVALID 54
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 159.80（全链重定价，覆盖 92%）
Put Wall 150（弱结构｜现价高于该位 4.8%）
最近结构参考: Flip 160（现价低于该位 1.7%）
量化视角： 负 Gamma（1214万，无历史分位）｜负 Gamma 加深（798万）｜现价位于 Flip 下方 1.66%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 150（Put Wall，弱结构）；上方 158（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 160（全链重定价，覆盖 92%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 159.0P — Vol 290 | 最新价 $5.61 | OI 54→344 (ΔOI +290张) | ΔOI/Volume 100.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增290张（+537.0% vs前日OI），连续性待观察（方向未知）
12-31 160.0C — Vol 59 | 最新价 $1.00 | OI 71→203 (ΔOI +132张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增132张（+185.9% vs前日OI），值得跟踪（方向未知）
01-15 145.0C — Vol 20 | 最新价 $11.55 | OI 290→300 (ΔOI +10张) | ΔOI/Volume 50.0% | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增10张（+3.5% vs前日OI），值得跟踪（方向未知）
01-22 164.0C — Vol 2 | 最新价 $1.91 | OI 7→16 (ΔOI +9张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增9张（+128.6% vs前日OI），值得跟踪（方向未知）
量化视角： 4 个事件合计 ΔOI ≈ 441 张（Put 290 / Call 151），跨 3 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $0M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-31  C +0 / P +0 ｜ Activity LOW ｜ 7D
01-08  C +0 / P +0 ｜ Activity LOW ｜ 15D
01-15  C +0 / P +0 ｜ Activity LOW ｜ 22D
01-22  C +0 / P +0 ｜ Activity LOW ｜ 29D

📆 12-31 Forward Structure
存量OI: C 2.6k / P 3.5k，今日变化ΔOI: C +0 / P +0，平值价格ATM: C $2.13 / P $1.90 ｜ ATM IV 23.2%，净 delta 敞口 0 shares
仓位参考: Max Pain 160 ｜ Call Wall 160（+1.8%，弱）（OI 0.2k） ｜ Put Wall 155（-1.4%，弱）（OI 0.6k）
量化解读： 存量 Put 重｜ATM IV 23.2%｜历史 Rank 3%（近端代理）｜IV/RV 0.95×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 0 股

01-08（Activity LOW）仓位参考: Max Pain 158 ｜ Call Wall 160（+1.8%）（OI 0.3k） ｜ Put Wall 155（-1.4%，弱）（OI 0.1k）

01-15（Activity LOW）仓位参考: Max Pain 150 ｜ Call Wall 165（+5.0%，弱）（OI 5.0k） ｜ Put Wall 150（-4.5%，弱）（OI 7.7k）

01-22（Activity LOW）仓位参考: Max Pain 157 ｜ Call Wall 161（+2.5%，弱）（OI 56） ｜ Put Wall 155（-1.4%）（OI 52）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-24/XBI_evening.json