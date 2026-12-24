# 期权晨报 2026-12-24（快照 10:20 ET）

📊 市场环境

SPY $739.47 ｜ QQQ $682.57
VIX 15.22 ↓2.9%（5D -25.3%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 54.1（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-24 15:21） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-31 210C ΔOI +10,365（距现价 +0.7%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-31 210C ΔOI +10,365 占该期限总 OI 11.6%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## PLTR---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
PLTR  昨收 207.83 → 今开 207.58（-0.1%） | 较昨收变动（含盘初走势） ｜ 今日高 209.55 ｜ 低 206.94

Options: P/C成交量 0.27 | OI比 0.43 | ATM IV 49.6% | Skew -2.7pp | Term 0.80 | ExpMove ±3.8%（近端） | Rank 24%
量化视角： IV 历史低位（Rank 24%，期权偏便宜）｜期限结构倒挂（Term 0.80，近月 IV 高于远月）｜Put 保护异常便宜（Skew -2.7pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.43）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.27×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.43×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-31（7D）±3.8% ｜ 01-08（15D）±6.2% ｜ 01-15（22D）±7.6% ｜ 01-22（29D）±8.7%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 115,623,417 | GEX Change vs 上次快照 9,110,352 | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 93%（带内） ｜ IV 有效性: VALID 398 / LOW 141 / INVALID 157
结构观察区: NO_CROSS
Call Wall 200（弱结构｜现价高于该位 4.2%）
最近结构参考: Call Wall 200（现价高于该位 4.2%）
量化视角： 正 Gamma（1.16亿，无历史分位）｜正 Gamma 增强（+911万）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 190（MaxPain，仅结算参考） / 200（Call Wall，弱结构）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 210.0C — Vol 12,894 | 最新价 $3.45 | OI 3628→13993 (ΔOI +10365张) | ΔOI/Volume 80.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增10365张（+285.7% vs前日OI），连续性待观察（方向未知）
12-31 215.0C — Vol 14,876 | 最新价 $1.65 | OI 2410→11900 (ΔOI +9490张) | ΔOI/Volume 63.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9490张（+393.8% vs前日OI），连续性待观察（方向未知）
12-31 192.5P — Vol 2,144 | 最新价 $0.58 | OI 702→2541 (ΔOI +1839张) | ΔOI/Volume 85.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1839张（+262.0% vs前日OI），连续性待观察（方向未知）
01-15 240.0C — Vol 2,612 | 最新价 $0.63 | OI 10746→12545 (ΔOI +1799张) | ΔOI/Volume 68.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1799张（+16.7% vs前日OI），连续性待观察（方向未知）
12-24 210.0C — Vol 19,589 | 最新价 $0.70 | OI 7054→8532 (ΔOI +1478张) | ΔOI/Volume 7.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1478张（+20.9% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 24,971 张（Put 1,839 / Call 23,132），跨 3 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 111.1k / P 48.3k，今日成交量: C 24.0k / P 6.4k，平值价格ATM: C $1.31 / P $0.43 ｜ ATM IV 49.6%，预期波动 ±0.8%，Max Pain 190
Top ΔOI: C 205 -4,062 ｜ C 200 -3,780 ｜ C 210 +1,478

📆 Forward Expiration Structure

12-31  C +23.1k / P +6.8k ｜ Activity HIGH ｜ 7D
01-08  C +2.1k / P +3.5k ｜ Activity HIGH ｜ 15D
01-15  C +2.7k / P +1.2k ｜ Activity HIGH ｜ 22D
01-22  C +0.7k / P +0.4k ｜ Activity MEDIUM △ ｜ 29D

📆 12-31 Forward Structure
存量OI: C 54.6k / P 34.6k，今日变化ΔOI: C +23.1k / P +6.8k，平值价格ATM: C $4.60 / P $3.25 ｜ ATM IV 32.7%，净 delta 敞口 701k shares
Top ΔOI: C 210 +10,365 ｜ C 215 +9,490 ｜ P 192 +1,839
仓位参考: Max Pain 195 ｜ Call Wall 210（+0.7%，弱）（OI 14.0k） ｜ Put Wall 190（-8.9%，弱）（OI 3.1k）
量化解读： 存量 Call 重｜ATM IV 32.7%｜历史 Rank 24%（近端代理）｜IV/RV 0.66×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 701,326 股

📆 01-08 Forward Structure
存量OI: C 20.0k / P 16.2k，今日变化ΔOI: C +2.1k / P +3.5k，平值价格ATM: C $7.34 / P $5.60 ｜ ATM IV 37.2%，净 delta 敞口 3k shares
Top ΔOI: P 195 +929 ｜ C 225 +635
仓位参考: Max Pain 185 ｜ Call Wall 220（+5.5%，弱）（OI 1.9k） ｜ Put Wall 195（-6.5%，弱）（OI 1.5k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 37.2%｜历史 Rank 24%（近端代理）｜IV/RV 0.75×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 3,416 股

📆 01-15 Forward Structure
存量OI: C 354.0k / P 427.3k，今日变化ΔOI: C +2.7k / P +1.2k，平值价格ATM: C $8.79 / P $7.00 ｜ ATM IV 39.6%，净 delta 敞口 -8k shares
Top ΔOI: C 240 +1,799 ｜ C 215 +1,021
仓位参考: Max Pain 145 ｜ Call Wall 200（-4.1%，弱）（OI 25.6k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 39.6%｜历史 Rank 24%（近端代理）｜IV/RV 0.80×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 8,141 股

01-22（MEDIUM △）Top ΔOI: 220C +97
01-22（MEDIUM △）仓位参考: Max Pain 165 ｜ Call Wall 205（-1.7%，弱）（OI 3.1k） ｜ Put Wall 200（-4.1%，弱）（OI 0.4k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-24/PLTR_morning.json