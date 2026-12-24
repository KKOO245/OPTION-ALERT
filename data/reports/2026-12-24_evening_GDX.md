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
🟡 **近现价集中开仓**: 12-28 78C ΔOI +1,088（距现价 +0.4%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-28 78C ΔOI +1,088 占该期限总 OI 33.8%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## GDX---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
GDX: 今开 77.91 → 收盘 77.72（-0.2%） ｜ 今日高 78.44 ｜ 低 77.28 ｜ 昨收 77.18 → 收盘 77.72（+0.7%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-31，窗口结束前不做对错判定）

Options: P/C成交量 0.09 | OI比 0.13 | ATM IV 50.7% | Skew 6.8pp | Term 0.78 | ExpMove ±1.9%（近端） | Rank 80%
量化视角： IV 历史高位（Rank 80%，期权偏贵）｜期限结构倒挂（Term 0.78，近月 IV 高于远月）｜保护溢价显著（Skew 6.8pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.13）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.09×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.13×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-28（4D）±1.9% ｜ 12-30（6D）±3.5% ｜ 12-31（7D）±4.1% ｜ 01-04（11D）±4.4%
   ⇒ IV–VIX Spread: +35.9pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 48,902,167 | GEX Change vs 上次快照 -52,445,391 | Flip: Primary Flip: 74.99（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 92%（带内） ｜ IV 有效性: VALID 465 / LOW 183 / INVALID 548
结构观察区: Primary Flip 74.99（全链重定价，覆盖 92%）
Put Wall 74（弱结构｜现价高于该位 5.0%） | Call Wall 80（现价低于该位 2.8%）
最近结构参考: Call Wall 80（现价低于该位 2.8%）
量化视角： 正 Gamma（4890万，无历史分位）｜正 Gamma 减弱（5245万）｜现价位于 Flip 上方 3.64%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 74（Put Wall，弱结构） / 76（MaxPain，仅结算参考）；上方 80（Call Wall）。
• Gamma 区域：切换参考 75（全链重定价，覆盖 92%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 80.0C — Vol 3,337 | 最新价 $2.07 | OI 90142→92919 (ΔOI +2777张) | ΔOI/Volume 83.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2777张（+3.1% vs前日OI），连续性待观察（方向未知）
01-15 78.5C — Vol 5 | 最新价 $2.39 | OI 14→1579 (ΔOI +1565张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1565张（+11178.6% vs前日OI），连续性待观察（方向未知）
01-15 79.5C — Vol 42 | 最新价 $2.05 | OI 26→1023 (ΔOI +997张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增997张（+3834.6% vs前日OI），连续性待观察（方向未知）
01-08 80.0P — Vol 31 | 最新价 $4.89 | OI 1416→2399 (ΔOI +983张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增983张（+69.4% vs前日OI），连续性待观察（方向未知）
01-15 83.0C — Vol 2,191 | 最新价 $1.25 | OI 4714→5634 (ΔOI +920张) | ΔOI/Volume 42.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增920张（+19.5% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 7,242 张（Put 983 / Call 6,259），跨 2 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $0M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-28  C +1.6k / P +0.1k ｜ Activity HIGH ｜ 4D
12-30  C +0.2k / P +0.3k ｜ Activity HIGH ｜ 6D
12-31  C +10.2k / P +0.8k ｜ Activity HIGH ｜ 7D
01-04  C +78 / P +0.1k ｜ Activity HIGH ｜ 11D

📆 12-28 Forward Structure
存量OI: C 2.3k / P 0.9k，今日变化ΔOI: C +1.6k / P +0.1k，平值价格ATM: C $0.58 / P $0.92 ｜ ATM IV 22.6%，净 delta 敞口 57k shares
Top ΔOI: C 78 +1,088 ｜ C 80 +405 ｜ P 77 +74
仓位参考: Max Pain 77 ｜ Call Wall 78（+0.4%）（OI 1.2k） ｜ Put Wall 75（-3.5%）（OI 0.3k）
量化解读： 存量 Call 重｜ATM IV 22.6%｜历史 Rank 80%（近端代理）｜IV/RV 0.64×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 56,577 股

📆 12-30 Forward Structure
存量OI: C 0.8k / P 0.8k，今日变化ΔOI: C +0.2k / P +0.3k，平值价格ATM: C $1.19 / P $1.50 ｜ ATM IV 32.9%，净 delta 敞口 5k shares
Top ΔOI: P 74 +204 ｜ C 80 +101 ｜ C 78 +55
仓位参考: Max Pain 76 ｜ Call Wall 80（+2.9%，弱）（OI 0.3k） ｜ Put Wall 74（-4.8%，弱）（OI 0.2k）
量化解读： 存量两侧均衡｜ATM IV 32.9%｜历史 Rank 80%（近端代理）｜IV/RV 0.94×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 4,906 股

📆 12-31 Forward Structure
存量OI: C 33.4k / P 28.7k，今日变化ΔOI: C +10.2k / P +0.8k，平值价格ATM: C $1.71 / P $1.46 ｜ ATM IV 36.0%，净 delta 敞口 458k shares
Top ΔOI: C 77 +4,878 ｜ C 79 +3,709
仓位参考: Max Pain 77 ｜ Call Wall 79（+1.6%，弱）（OI 5.9k） ｜ Put Wall 75（-3.5%，弱）（OI 3.5k）
量化解读： 存量两侧均衡｜ATM IV 36.0%｜历史 Rank 80%（近端代理）｜IV/RV 1.02×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 457,584 股

📆 01-04 Forward Structure
存量OI: C 0.2k / P 0.2k，今日变化ΔOI: C +78 / P +0.1k，平值价格ATM: C $1.69 / P $1.70 ｜ ATM IV 31.5%，净 delta 敞口 566 shares
Top ΔOI: P 74 +101 ｜ C 80 +33 ｜ C 83 +20
仓位参考: Max Pain 77 ｜ Call Wall 80（+2.9%）（OI 81） ｜ Put Wall 74（-4.8%）（OI 0.1k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 31.5%｜历史 Rank 80%（近端代理）｜IV/RV 0.90×（近似）｜净 delta 敞口 正 566 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime DOWN | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol LOW（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-24/GDX_evening.json