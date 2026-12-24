# 期权晚报 2026-12-24（快照 16:40 ET）

📊 市场环境

SPY $740.23 ｜ QQQ $680.84
VIX 14.82 ↓5.5%（5D -27.3%） ｜ Vol Regime: LOW
CNN 恐惧贪婪 54.3（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-24 21:40） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-31 210C ΔOI +10,365（距现价 +0.9%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-31 210C ΔOI +10,365 占该期限总 OI 11.6%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## PLTR---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
PLTR: 今开 207.58 → 收盘 208.16（+0.3%） ｜ 今日高 209.55 ｜ 低 206.94 ｜ 昨收 207.83 → 收盘 208.16（+0.2%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.25 | OI比 0.43 | ATM IV 29.7% | Skew -17.4pp | Term 1.33 | ExpMove ±3.6%（近端） | Rank 60%
量化视角： IV 中性（Rank 60%）｜期限结构正常偏陡（Term 1.33）｜Put 保护异常便宜（Skew -17.4pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.43）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.25×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.43×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-31（7D）±3.6% ｜ 01-08（15D）±6.0% ｜ 01-15（22D）±7.9% ｜ 01-22（29D）±9.0%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 84,782,540 | GEX Change vs 上次快照 -30,840,878 | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 80%（带内） ｜ IV 有效性: VALID 361 / LOW 127 / INVALID 208
结构观察区: NO_CROSS
Call Wall 200（弱结构｜现价高于该位 4.1%）
最近结构参考: Call Wall 200（现价高于该位 4.1%）
量化视角： 正 Gamma（8478万，无历史分位）｜正 Gamma 减弱（3084万）｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 190（MaxPain，仅结算参考） / 200（Call Wall，弱结构）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 240.0C — Vol 2,612 | 最新价 $0.63 | OI 9216→10746 (ΔOI +1530张) | ΔOI/Volume 58.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1530张（+16.6% vs前日OI），连续性待观察（方向未知）
01-15 150.0P — Vol 908 | 最新价 $0.22 | OI 14664→15781 (ΔOI +1117张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增1117张（+7.6% vs前日OI），值得跟踪（方向未知）
量化视角： 2 个事件合计 ΔOI ≈ 2,647 张（Put 1,117 / Call 1,530），跨 1 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-31  C +23.1k / P +6.8k ｜ Activity HIGH ｜ 7D
01-08  C +2.1k / P +3.5k ｜ Activity HIGH ｜ 15D
01-15  C +2.7k / P +1.2k ｜ Activity HIGH ｜ 22D
01-22  C +0.7k / P +0.4k ｜ Activity HIGH ｜ 29D

📆 12-31 Forward Structure
存量OI: C 54.6k / P 34.6k，今日变化ΔOI: C +23.1k / P +6.8k，平值价格ATM: C $4.02 / P $3.40 ｜ ATM IV 31.6%，净 delta 敞口 679k shares
Top ΔOI: C 210 +10,365 ｜ C 215 +9,490 ｜ P 192 +1,839
仓位参考: Max Pain 195 ｜ Call Wall 210（+0.9%，弱）（OI 14.0k） ｜ Put Wall 190（-8.7%，弱）（OI 3.1k）
量化解读： 存量 Call 重｜ATM IV 31.6%｜历史 Rank 60%（近端代理）｜IV/RV 0.64×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 679,271 股

📆 01-08 Forward Structure
存量OI: C 20.0k / P 16.2k，今日变化ΔOI: C +2.1k / P +3.5k，平值价格ATM: C $6.73 / P $5.80 ｜ ATM IV 36.4%，净 delta 敞口 3k shares
Top ΔOI: P 195 +929 ｜ C 225 +635
仓位参考: Max Pain 185 ｜ Call Wall 220（+5.7%，弱）（OI 1.9k） ｜ Put Wall 195（-6.3%，弱）（OI 1.5k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 36.4%｜历史 Rank 60%（近端代理）｜IV/RV 0.74×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 3,281 股

📆 01-15 Forward Structure
存量OI: C 354.0k / P 427.3k，今日变化ΔOI: C +2.7k / P +1.2k，平值价格ATM: C $8.77 / P $7.63 ｜ ATM IV 39.6%，净 delta 敞口 -10k shares
Top ΔOI: C 240 +1,799 ｜ C 215 +1,021
仓位参考: Max Pain 145 ｜ Call Wall 200（-3.9%，弱）（OI 25.6k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 39.6%｜历史 Rank 60%（近端代理）｜IV/RV 0.80×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 9,782 股

📆 01-22 Forward Structure
存量OI: C 16.3k / P 5.0k，今日变化ΔOI: C +0.7k / P +0.4k，平值价格ATM: C $8.80 / P $9.85 ｜ ATM IV 39.6%，净 delta 敞口 9k shares
Top ΔOI: C 220 +97
仓位参考: Max Pain 165 ｜ Call Wall 205（-1.5%，弱）（OI 3.1k） ｜ Put Wall 200（-3.9%，弱）（OI 0.4k）
量化解读： 存量 Call 重｜ATM IV 39.6%｜历史 Rank 60%（近端代理）｜IV/RV 0.80×（近似）｜净 delta 敞口 正 8,713 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-24/PLTR_evening.json