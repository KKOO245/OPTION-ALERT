# 期权晚报 2026-12-24（快照 21:01 ET）

📊 市场环境

SPY $740.23 ｜ QQQ $680.84
VIX 14.82 ↓5.5%（5D -27.3%） ｜ Vol Regime: LOW
CNN 恐惧贪婪 54.3（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-25 01:04） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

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

Options: P/C成交量 0.36 | OI比 0.63 | ATM IV 31.5% | Skew 2.2pp | Term 1.25 | ExpMove ±3.6%（近端） | Rank 60%
量化视角： IV 中性（Rank 60%）｜期限结构正常偏陡（Term 1.25）｜保护溢价中性（Skew 2.2pp）｜存量 Call 偏重（OI比 0.63）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.36×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.63×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-31（7D）±3.6% ｜ 01-08（15D）±6.0% ｜ 01-15（22D）±7.9% ｜ 01-22（29D）±9.0%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 63,913,651 | GEX Change vs 上次快照 -51,709,767 | Flip: Primary Flip: 177.01（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 356 / LOW 99 / INVALID 127
结构观察区: Primary Flip 177.01（全链重定价，覆盖 100%）
Call Wall 210（弱结构｜现价低于该位 0.9%）
最近结构参考: Call Wall 210（现价低于该位 0.9%）
量化视角： 正 Gamma（6391万，无历史分位）｜正 Gamma 减弱（5171万）｜现价位于 Flip 上方 17.60%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 195（MaxPain，仅结算参考）；上方 210（Call Wall，弱结构）。
• Gamma 区域：切换参考 177（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 210.0C — Vol 13,190 | 最新价 $2.81 | OI 3628→13993 (ΔOI +10365张) | ΔOI/Volume 78.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增10365张（+285.7% vs前日OI），连续性待观察（方向未知）
12-31 215.0C — Vol 15,342 | 最新价 $1.24 | OI 2410→11900 (ΔOI +9490张) | ΔOI/Volume 61.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9490张（+393.8% vs前日OI），连续性待观察（方向未知）
12-31 192.5P — Vol 404 | 最新价 $0.31 | OI 702→2541 (ΔOI +1839张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1839张（+262.0% vs前日OI），连续性待观察（方向未知）
01-15 240.0C — Vol 180 | 最新价 $0.58 | OI 10746→12545 (ΔOI +1799张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增1799张（+16.7% vs前日OI），值得跟踪（方向未知）
12-31 190.0P — Vol 2,481 | 最新价 $0.20 | OI 1762→3108 (ΔOI +1346张) | ΔOI/Volume 54.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1346张（+76.4% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 24,839 张（Put 3,185 / Call 21,654），跨 2 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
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