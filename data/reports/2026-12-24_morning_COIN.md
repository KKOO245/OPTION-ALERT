# 期权晨报 2026-12-24（快照 10:20 ET）

📊 市场环境

SPY $739.54 ｜ QQQ $680.84
VIX 15.22 ↓2.9%（5D -25.3%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 54.3（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-24 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-31 98C ΔOI +8,595（距现价 -3.7%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-31 98C ΔOI +8,595 占该期限总 OI 11.1%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## COIN---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
COIN  昨收 98.23 → 今开 101.21（+3.0%） | 较昨收变动（含盘初走势） ｜ 今日高 102.96 ｜ 低 99.06

Options: P/C成交量 0.08 | OI比 0.60 | ATM IV 111.8% | Skew -2.3pp | Term 0.62 | ExpMove ±6.9%（近端） | Rank 91%
量化视角： IV 历史高位（Rank 91%，期权偏贵）｜期限结构倒挂（Term 0.62，近月 IV 高于远月）｜Put 保护异常便宜（Skew -2.3pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.60）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.08×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.60×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-31（7D）±6.9% ｜ 01-08（15D）±5.2% ｜ 01-15（22D）±14.1% ｜ 01-22（29D）±15.6%
   ⇒ IV–VIX Spread: +96.6pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 24,403,167 | GEX Change vs 上次快照 -9,895,950 | Flip: Primary Flip: 91.73（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 81%（带内） ｜ IV 有效性: VALID 356 / LOW 211 / INVALID 353
结构观察区: Primary Flip 91.73（全链重定价，覆盖 81%）
Call Wall 100（弱结构｜现价高于该位 1.7%）
最近结构参考: Call Wall 100（现价高于该位 1.7%）
量化视角： 正 Gamma（2440万，无历史分位）｜正 Gamma 减弱（990万）｜现价位于 Flip 上方 10.91%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 92（MaxPain，仅结算参考） / 100（Call Wall，弱结构）。
• Gamma 区域：切换参考 92（全链重定价，覆盖 81%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 98.0C — Vol 8,786 | 最新价 $3.61 | OI 201→8796 (ΔOI +8595张) | ΔOI/Volume 97.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8595张（+4276.1% vs前日OI），连续性待观察（方向未知）
12-31 96.5C — Vol 6,073 | 最新价 $4.40 | OI 70→6041 (ΔOI +5971张) | ΔOI/Volume 98.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5971张（+8530.0% vs前日OI），连续性待观察（方向未知）
12-31 100.0C — Vol 7,493 | 最新价 $2.85 | OI 1730→7409 (ΔOI +5679张) | ΔOI/Volume 75.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5679张（+328.3% vs前日OI），连续性待观察（方向未知）
12-31 95.0P — Vol 5,473 | 最新价 $2.09 | OI 336→5369 (ΔOI +5033张) | ΔOI/Volume 92.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5033张（+1497.9% vs前日OI），连续性待观察（方向未知）
12-31 91.0P — Vol 5,666 | 最新价 $1.07 | OI 542→5391 (ΔOI +4849张) | ΔOI/Volume 85.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4849张（+894.6% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 30,127 张（Put 9,882 / Call 20,245），跨 1 个期限｜有实质成本保护 2 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 59.4k / P 35.8k，今日成交量: C 17.9k / P 1.5k，平值价格ATM: C $0.70 / P $1.12 ｜ ATM IV 111.8%，预期波动 ±1.8%，Max Pain 92
Top ΔOI: C 95 -3,125 ｜ C 99 -2,694 ｜ C 94 -1,527

📆 Forward Expiration Structure

12-31  C +29.9k / P +12.2k ｜ Activity HIGH ｜ 7D
01-08  C +0.7k / P +1.6k ｜ Activity HIGH ｜ 15D
01-15  C +0.4k / P +0.2k ｜ Activity MEDIUM △ ｜ 22D
01-22  C +0.1k / P +0.1k ｜ Activity LOW ｜ 29D

📆 12-31 Forward Structure
存量OI: C 50.0k / P 27.6k，今日变化ΔOI: C +29.9k / P +12.2k，平值价格ATM: C $3.40 / P $3.61 ｜ ATM IV 61.6%，净 delta 敞口 1.7M shares
Top ΔOI: C 98 +8,595 ｜ C 96 +5,971 ｜ C 100 +5,679
仓位参考: Max Pain 95 ｜ Call Wall 98（-3.7%，弱）（OI 8.8k） ｜ Put Wall 95（-6.6%，弱）（OI 5.4k）
量化解读： 存量 Call 重｜ATM IV 61.6%｜历史 Rank 91%（近端代理）｜IV/RV 0.81×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 1,674,558 股

📆 01-08 Forward Structure
存量OI: C 7.5k / P 9.8k，今日变化ΔOI: C +0.7k / P +1.6k，平值价格ATM: C $5.31 / P $0.00 ｜ ATM IV 69.6%，净 delta 敞口 25k shares
Top ΔOI: C 105 +103
仓位参考: Max Pain 95 ｜ Call Wall 95（-6.6%）（OI 1.5k）
量化解读： 存量 Put 重｜ATM IV 69.6%｜历史 Rank 91%（近端代理）｜IV/RV 0.92×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 24,995 股

01-15（MEDIUM △）Top ΔOI: 85P -536 ｜ 98P +223
01-15（MEDIUM △）仓位参考: Max Pain 110 ｜ Call Wall 100（-1.7%，弱）（OI 4.1k） ｜ Put Wall 100（-1.7%，弱）（OI 4.3k）

01-22（Activity LOW）仓位参考: Max Pain 95 ｜ Call Wall 105（+3.2%，弱）（OI 1.2k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location near_call_concentration | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-24/COIN_morning.json