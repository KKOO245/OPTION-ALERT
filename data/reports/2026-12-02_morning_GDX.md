# 期权晨报 2026-12-02（快照 10:20 ET）

📊 市场环境

SPY $738.32 ｜ QQQ $666.26
VIX 18.99 ↓1.4%（5D -32.9%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 32.4（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据来源：全部更新自 2026-12-02

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周四 12-03 10:00　【高】ISM 非制造业 PMI　预测 54.5 ｜ 实际 待公布 ｜ 前值 54.5
- 周五 12-04 08:30　【高】Non Farm Payrolls　预测 90 ｜ 实际 待公布 ｜ 前值 165
- 周五 12-04 08:30　【高】失业率　预测 4.1 ｜ 实际 待公布 ｜ 前值 4.1
- 周五 12-04 10:00　【高】密歇根消费者信心 Consumer Sentiment Prel　预测 53 ｜ 实际 待公布 ｜ 前值 51

🔍 重点速览
🟡 **事件差分**: 12-04 ATM IV 52.6% vs 12-07 42.4%（差 +10.2pp）
   ⇒ 覆盖事件的期限隐含波动相对相邻期限偏高（观察，非因果）
🟡 **近现价集中开仓**: 12-04 82C ΔOI +826（距现价 +2.6%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-07 75P ΔOI +524 占该期限总 OI 14.5%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## GDX

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
GDX  昨收 78.14 → 今开 79.64（+1.9%） | 较昨收变动（含盘初走势） ｜ 今日高 80.18 ｜ 低 78.78

Options: P/C成交量 1.85 | OI比 0.71 | ATM IV 55.1% | Skew -0.2pp | Term 0.81 | ExpMove ±3.4%（近端） | Rank 87%
量化视角： IV 历史高位（Rank 87%，期权偏贵）｜期限结构倒挂（Term 0.81，近月 IV 高于远月）｜Put 保护异常便宜（Skew -0.2pp，Put IV < Call IV）｜⚠️ 重点观察：存量 Call 重（OI比 0.71）+ 当日成交偏 Put（P/C量 1.85）——结构背离，买/卖方向不可观测——观察点，非方向信号
   ⇒ Put/Call Volume: 1.85×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 0.71×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-04（2D）±3.4% ｜ 12-07（5D）±5.5% ｜ 12-09（7D）±6.2% ｜ 12-11（9D）±6.5%
   ⇒ IV–VIX Spread: +36.1pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 47,811,496 | GEX Change vs 上次快照 7,400,262 | Flip: Primary Flip: 75.97（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 98%（带内） ｜ IV 有效性: VALID 537 / LOW 203 / INVALID 540
结构观察区: Primary Flip 75.97（全链重定价，覆盖 98%）
Put Wall 75（弱结构｜现价高于该位 6.5%）
最近结构参考: Flip 76（现价高于该位 5.2%）
量化视角： 正 Gamma（4781万，无历史分位）｜正 Gamma 增强（+740万）｜现价位于 Flip 上方 5.19%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 75（Put Wall，弱结构） / 77（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 76（全链重定价，覆盖 98%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-02 82.0C — Vol 2,905 | 最新价 $0.04 | OI 633→2821 (ΔOI +2188张) | ΔOI/Volume 75.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2188张（+345.7% vs前日OI），连续性待观察（方向未知）
12-18 52.0P — Vol 2,054 | 最新价 $0.02 | OI 160→2204 (ΔOI +2044张) | ΔOI/Volume 99.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2044张（+1277.5% vs前日OI），连续性待观察（方向未知）
12-18 90.0C — Vol 2,364 | 最新价 $0.41 | OI 25781→27633 (ΔOI +1852张) | ΔOI/Volume 78.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1852张（+7.2% vs前日OI），连续性待观察（方向未知）
12-02 80.0C — Vol 1,876 | 最新价 $0.22 | OI 426→1404 (ΔOI +978张) | ΔOI/Volume 52.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增978张（+229.6% vs前日OI），连续性待观察（方向未知）
12-04 82.0C — Vol 1,192 | 最新价 $0.31 | OI 497→1323 (ΔOI +826张) | ΔOI/Volume 69.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增826张（+166.2% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 7,888 张（Put 2,044 / Call 5,844），跨 3 个期限｜远端彩票/名义（1 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 8.7k / P 6.2k，今日成交量: C 1.0k / P 1.8k，平值价格ATM: C $0.41 / P $0.54 ｜ ATM IV 55.1%，预期波动 ±1.2%，Max Pain 77
Top ΔOI: C 82 +2,188 ｜ C 80 +978 ｜ P 75 +697

📆 Forward Expiration Structure

12-04  C +1.5k / P +0.7k ｜ Activity MEDIUM △ ｜ 2D
12-07  C +0.5k / P +0.7k ｜ Activity HIGH ｜ 5D
12-09  C +0.1k / P +0.2k ｜ Activity HIGH ｜ 7D
12-11  C +0.2k / P +1.6k ｜ Activity MEDIUM △ ｜ 9D

📆 12-04 Forward Structure
存量OI: C 80.0k / P 31.2k，今日变化ΔOI: C +1.5k / P +0.7k，平值价格ATM: C $1.35 / P $1.35 ｜ ATM IV 52.6%，净 delta 敞口 14k shares
Top ΔOI: C 82 +826 ｜ C 83 +526 ｜ P 76 +366
仓位参考: Max Pain 76 ｜ Call Wall 76（-4.9%，弱）（OI 20.1k） ｜ Put Wall 76（-4.9%，弱）（OI 2.8k）
量化解读： 存量 Call 重｜ATM IV 52.6%｜历史 Rank 87%（近端代理）｜IV/RV 0.95×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 13,821 股

📆 12-07 Forward Structure
存量OI: C 2.0k / P 1.6k，今日变化ΔOI: C +0.5k / P +0.7k，平值价格ATM: C $1.56 / P $2.86 ｜ ATM IV 42.4%，净 delta 敞口 6k shares
Top ΔOI: P 75 +524 ｜ C 82 +307 ｜ C 84 +121
仓位参考: Max Pain 77 ｜ Call Wall 77（-3.6%）（OI 0.6k） ｜ Put Wall 75（-6.1%，弱）（OI 0.5k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 42.4%｜历史 Rank 87%（近端代理）｜IV/RV 0.76×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 5,635 股

📆 12-09 Forward Structure
存量OI: C 0.6k / P 1.1k，今日变化ΔOI: C +0.1k / P +0.2k，平值价格ATM: C $1.92 / P $3.05 ｜ ATM IV 45.5%，净 delta 敞口 127 shares
Top ΔOI: P 78 +81 ｜ P 79 +51 ｜ C 79 +50
仓位参考: Max Pain 79 ｜ Call Wall 83（+3.9%，弱）（OI 0.2k） ｜ Put Wall 78（-2.4%）（OI 0.6k）
量化解读： 存量 Put 重｜ATM IV 45.5%｜历史 Rank 87%（近端代理）｜IV/RV 0.82×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 127 股

12-11（MEDIUM △）Top ΔOI: 79P +532 ｜ 75P +472
12-11（MEDIUM △）仓位参考: Max Pain 78 ｜ Call Wall 80（+0.1%，弱）（OI 1.3k） ｜ Put Wall 75（-6.1%，弱）（OI 1.5k）

📅 事件差分（观察，非因果）: 12-04（2D）ATM IV 52.6% vs 12-07 42.4%（差 +10.2pp）——覆盖 ISM 非制造业 PMI、Non Farm Payrolls、失业率、密歇根消费者信心 Consumer Sentiment Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-02/GDX_morning.json