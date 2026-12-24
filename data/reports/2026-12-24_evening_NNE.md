# 期权晚报 2026-12-24（快照 16:40 ET）

📊 市场环境

SPY $740.23 ｜ QQQ $680.84
VIX 14.82 ↓5.5%（5D -27.3%） ｜ Vol Regime: LOW
CNN 恐惧贪婪 54.3（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-11-23 15:59） —— 已自动降级 ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览: 今日无重点项（机械检查 highlight_v1）


## NNE---YAHOO

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
NNE: 今开 7.58 → 收盘 7.90（+4.2%） ｜ 今日高 8.19 ｜ 低 7.55 ｜ 昨收 7.72 → 收盘 7.90（+2.3%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.49 | OI比 0.41 | ATM IV 71.1% | Skew 12.7pp | Term 1.18 | ExpMove ±7.6%（近端） | Rank 5%
量化视角： IV 历史低位（Rank 5%，期权偏便宜）｜期限结构正常偏陡（Term 1.18）｜保护溢价显著（Skew 12.7pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.41）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.49×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.41×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-31（7D）±7.6% ｜ 01-08（15D）±14.8% ｜ 01-15（22D）±16.7% ｜ 01-22（29D）±24.7%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 653,325 | GEX Change vs 上次快照 -131,355 | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 85%（带内） ｜ IV 有效性: VALID 123 / LOW 104 / INVALID 34
结构观察区: NO_CROSS
量化视角： 正 Gamma（65万，无历史分位）｜正 Gamma 减弱（13万）｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 8（MaxPain，仅结算参考）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 5.0P — Vol 10 | 最新价 $0.04 | OI 0→10 (ΔOI +10张) | ΔOI/Volume 100.0% | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增10张（前日OI缺失），值得跟踪（方向未知）
01-22 7.0C — Vol 8 | 最新价 $0.87 | OI 2→11 (ΔOI +9张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增9张（+450.0% vs前日OI），值得跟踪（方向未知）
01-08 8.5P — Vol 3 | 最新价 $1.47 | OI 1→6 (ΔOI +5张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增5张（+500.0% vs前日OI），值得跟踪（方向未知）
量化视角： 3 个事件合计 ΔOI ≈ 24 张（Put 15 / Call 9），跨 3 个期限｜有实质成本保护 1 档（权利金 >$1，买/卖方向不可观测）｜远端彩票/名义（1 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-31  C +0 / P +0 ｜ Activity LOW ｜ 7D
01-08  C +0 / P +0 ｜ Activity LOW ｜ 15D
01-15  C +0 / P -40 ｜ Activity LOW ｜ 22D
01-22  C +0 / P +0 ｜ Activity LOW ｜ 29D

📆 12-31 Forward Structure
存量OI: C 0.9k / P 0.2k，今日变化ΔOI: C +0 / P +0，平值价格ATM: C $0.26 / P $0.34 ｜ ATM IV 63.3%，净 delta 敞口 0 shares
仓位参考: Max Pain 8 ｜ Put Wall 8（+1.3%，弱）（OI 20）
量化解读： 存量 Call 重｜ATM IV 63.3%｜历史 Rank 5%（近端代理）｜IV/RV 0.57×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 0 股

01-08（Activity LOW）仓位参考: Max Pain 6 ｜ Call Wall 8.5（+7.6%，弱）（OI 59） ｜ Put Wall 8（+1.3%，弱）（OI 6）

01-15（Activity LOW）仓位参考: Max Pain 13

01-22（Activity LOW）仓位参考: Max Pain 8 ｜ Call Wall 8.5（+7.6%，弱）（OI 36） ｜ Put Wall 8（+1.3%）（OI 95）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-24/NNE_evening.json