# 期权晚报 2026-12-21（快照 21:35 ET）

📊 市场环境

SPY $731.48 ｜ QQQ $677.99
VIX 17.00 ↓2.2%（5D -30.9%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 40.1（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-22 01:04） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-23 08:30　【高】Personal Spending MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】PCE 物价 Price Index MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】Personal Income MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.7
- 周三 12-23 08:30　【高】GDP 增速 Rate QoQ Final　预测 4.3 ｜ 实际 待公布 ｜ 前值 2.2
- 周三 12-23 08:30　【高】耐用品订单 Orders MoM　预测 -0.6 ｜ 实际 待公布 ｜ 前值 0.2

🔍 重点速览
🟡 **近现价集中开仓**: 12-23 79C ΔOI +2,234（距现价 +3.3%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-23 79C ΔOI +2,234 占该期限总 OI 39.1%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## GDX---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
GDX: 今开 75.67 → 收盘 76.47（+1.1%） ｜ 今日高 76.76 ｜ 低 75.17 ｜ 昨收 77.07 → 收盘 76.47（-0.8%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.84 | OI比 0.83 | ATM IV 42.4% | Skew -0.8pp | Term 0.96 | ExpMove ±2.9%（近端） | Rank 60%
量化视角： IV 中性（Rank 60%）｜期限结构正常（Term 0.96）｜Put 保护异常便宜（Skew -0.8pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.83）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.84×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.83×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-23（2D）±2.9% ｜ 12-24（3D）±2.9% ｜ 12-28（7D）±4.0% ｜ 12-30（9D）±4.8%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 30,563,254 | GEX Change vs 上次快照 7,007,329 | Flip: Primary Flip: 75.18（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 513 / LOW 188 / INVALID 475
结构观察区: Primary Flip 75.18（全链重定价，覆盖 99%）
Put Wall 74（弱结构｜现价高于该位 3.3%） | Call Wall 80（现价低于该位 4.4%）
最近结构参考: Flip 75（现价高于该位 1.7%）
量化视角： 正 Gamma（3056万，无历史分位）｜正 Gamma 增强（+701万）｜现价位于 Flip 上方 1.71%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 74（Put Wall，弱结构）；上方 77（MaxPain，仅结算参考） / 80（Call Wall）。
• Gamma 区域：切换参考 75（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 80.0C — Vol 15,213 | 最新价 $2.08 | OI 26076→82528 (ΔOI +56452张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增56452张（+216.5% vs前日OI），连续性待观察（方向未知）
12-24 80.0C — Vol 1,045 | 最新价 $0.19 | OI 919→10806 (ΔOI +9887张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9887张（+1075.8% vs前日OI），连续性待观察（方向未知）
12-24 77.0C — Vol 197 | 最新价 $0.96 | OI 420→10287 (ΔOI +9867张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9867张（+2349.3% vs前日OI），连续性待观察（方向未知）
12-24 78.5C — Vol 38 | 最新价 $0.41 | OI 5065→12262 (ΔOI +7197张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7197张（+142.1% vs前日OI），连续性待观察（方向未知）
12-24 81.0C — Vol 42 | 最新价 $0.11 | OI 10217→15126 (ΔOI +4909张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4909张（+48.0% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 88,312 张（Put 0 / Call 88,312），跨 2 个期限——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-23  C +2.5k / P +2.4k ｜ Activity HIGH ｜ 2D
12-24  C +36.9k / P +1.4k ｜ Activity HIGH ｜ 3D
12-28  C +96 / P +0.3k ｜ Activity HIGH ｜ 7D
12-30  C +0.3k / P +0.1k ｜ Activity HIGH ｜ 9D

📆 12-23 Forward Structure
存量OI: C 3.1k / P 2.6k，今日变化ΔOI: C +2.5k / P +2.4k，平值价格ATM: C $1.29 / P $0.92 ｜ ATM IV 42.4%，净 delta 敞口 23k shares
Top ΔOI: C 79 +2,234 ｜ P 73 +2,208 ｜ C 77 +135
仓位参考: Max Pain 77 ｜ Call Wall 79（+3.3%）（OI 2.3k） ｜ Put Wall 73（-4.5%）（OI 2.2k）
量化解读： 存量 Call 重｜ATM IV 42.4%｜历史 Rank 60%（近端代理）｜IV/RV 1.21×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 23,426 股

📆 12-24 Forward Structure
存量OI: C 89.7k / P 11.8k，今日变化ΔOI: C +36.9k / P +1.4k，平值价格ATM: C $1.11 / P $1.14 ｜ ATM IV 45.8%，净 delta 敞口 854k shares
Top ΔOI: C 80 +9,887 ｜ C 77 +9,867 ｜ C 78 +7,197
仓位参考: Max Pain 77 ｜ Call Wall 78（+2.0%，弱）（OI 15.3k） ｜ Put Wall 80（+4.6%，弱）（OI 2.6k）
量化解读： 存量 Call 重｜ATM IV 45.8%｜历史 Rank 60%（近端代理）｜IV/RV 1.31×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 853,632 股

📆 12-28 Forward Structure
存量OI: C 0.3k / P 0.4k，今日变化ΔOI: C +96 / P +0.3k，平值价格ATM: C $1.68 / P $1.38 ｜ ATM IV 35.8%，净 delta 敞口 -8k shares
Top ΔOI: P 75 +220 ｜ C 80 +27
仓位参考: Max Pain 77 ｜ Call Wall 80（+4.6%）（OI 0.1k） ｜ Put Wall 75（-1.9%）（OI 0.2k）
量化解读： 存量两侧均衡｜ATM IV 35.8%｜历史 Rank 60%（近端代理）｜IV/RV 1.02×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 8,361 股

📆 12-30 Forward Structure
存量OI: C 0.3k / P 0.2k，今日变化ΔOI: C +0.3k / P +0.1k，平值价格ATM: C $2.00 / P $1.67 ｜ ATM IV 40.6%，净 delta 敞口 2k shares
Top ΔOI: C 82 +176 ｜ C 81 +28 ｜ C 80 +27
仓位参考: Max Pain 77 ｜ Put Wall 74（-3.2%，弱）（OI 15）
量化解读： 存量 Call 重｜ATM IV 40.6%｜历史 Rank 60%（近端代理）｜IV/RV 1.16×（近似）｜净 delta 敞口 正 2,329 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-21/GDX_evening.json