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
🟡 **近现价集中开仓**: 12-28 157C ΔOI +2,916（距现价 +0.8%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-30 172C ΔOI +3,176 占该期限总 OI 16.6%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## SPCX---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SPCX  昨收 154.91 → 今开 156.51（+1.0%） | 较昨收变动（含盘初走势） ｜ 今日高 157.16 ｜ 低 155.10

Options: P/C成交量 0.27 | OI比 0.54 | ATM IV 95.7% | Skew -1.7pp | Term 0.56 | ExpMove ±2.2%（近端） | Rank 94%
量化视角： IV 历史高位（Rank 94%，期权偏贵）｜期限结构倒挂（Term 0.56，近月 IV 高于远月）｜Put 保护异常便宜（Skew -1.7pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.54）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.27×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.54×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-28（4D）±2.2% ｜ 12-30（6D）±3.2% ｜ 12-31（7D）±0.0% ｜ 01-04（11D）±4.3%
   ⇒ IV–VIX Spread: +80.5pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 218,524,521 | GEX Change vs 上次快照 -14,672,204 | Flip: Primary Flip: 147.32（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 93%（带内） ｜ IV 有效性: VALID 495 / LOW 278 / INVALID 1563
结构观察区: Primary Flip 147.32（全链重定价，覆盖 93%）
Call Wall 160（现价低于该位 2.3%）
最近结构参考: Call Wall 160（现价低于该位 2.3%）
量化视角： 正 Gamma（2.19亿，无历史分位）｜正 Gamma 减弱（1467万）｜现价位于 Flip 上方 6.07%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 150（MaxPain，仅结算参考）；上方 160（Call Wall）。
• Gamma 区域：切换参考 147（全链重定价，覆盖 93%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 155.0P — Vol 13,323 | 最新价 $3.20 | OI 407→11417 (ΔOI +11010张) | ΔOI/Volume 82.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增11010张（+2705.2% vs前日OI），连续性待观察（方向未知）
12-24 162.5C — Vol 28,453 | 最新价 $0.07 | OI 5424→11364 (ΔOI +5940张) | ΔOI/Volume 20.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5940张（+109.5% vs前日OI），连续性待观察（方向未知）
12-24 155.0P — Vol 33,750 | 最新价 $1.31 | OI 1646→5881 (ΔOI +4235张) | ΔOI/Volume 12.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4235张（+257.3% vs前日OI），连续性待观察（方向未知）
12-24 157.5P — Vol 16,431 | 最新价 $2.97 | OI 106→3495 (ΔOI +3389张) | ΔOI/Volume 20.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3389张（+3197.2% vs前日OI），连续性待观察（方向未知）
12-24 165.0C — Vol 20,228 | 最新价 $0.03 | OI 4598→7840 (ΔOI +3242张) | ΔOI/Volume 16.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3242张（+70.5% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 27,816 张（Put 18,634 / Call 9,182），跨 2 个期限｜近端保护（3 档，距现价 ≤5%，权利金合计约 $5M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 188.9k / P 102.9k，今日成交量: C 72.1k / P 19.3k，平值价格ATM: C $0.54 / P $0.45 ｜ ATM IV 95.7%，预期波动 ±0.6%，Max Pain 150
Top ΔOI: C 162 +5,940 ｜ P 155 +4,235 ｜ P 157 +3,389

📆 Forward Expiration Structure

12-28  C +13.5k / P +5.4k ｜ Activity HIGH ｜ 4D
12-30  C +6.2k / P +3.3k ｜ Activity HIGH ｜ 6D
12-31  C +9.6k / P +22.4k ｜ Activity HIGH ｜ 7D
01-04  C +2.0k / P +1.0k ｜ Activity HIGH ｜ 11D

📆 12-28 Forward Structure
存量OI: C 32.9k / P 32.4k，今日变化ΔOI: C +13.5k / P +5.4k，平值价格ATM: C $1.10 / P $2.32 ｜ ATM IV 23.8%，净 delta 敞口 30k shares
Top ΔOI: C 157 +2,916 ｜ C 165 +2,861 ｜ C 160 +2,766
仓位参考: Max Pain 150 ｜ Call Wall 160（+2.4%，弱）（OI 6.1k） ｜ Put Wall 145（-7.2%，弱）（OI 10.5k）
量化解读： 存量两侧均衡｜ATM IV 23.8%｜历史 Rank 94%（近端代理）｜IV/RV 0.65×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 29,754 股

📆 12-30 Forward Structure
存量OI: C 13.0k / P 6.1k，今日变化ΔOI: C +6.2k / P +3.3k，平值价格ATM: C $1.94 / P $3.06 ｜ ATM IV 29.7%，净 delta 敞口 -44k shares
Top ΔOI: C 165 +765 ｜ P 152 +612
仓位参考: Max Pain 150 ｜ Call Wall 160（+2.4%，弱）（OI 2.0k） ｜ Put Wall 150（-4.0%，弱）（OI 0.8k）
量化解读： 存量 Call 重｜ATM IV 29.7%｜历史 Rank 94%（近端代理）｜IV/RV 0.81×（近似）｜净 delta 敞口 负 44,192 股

📆 12-31 Forward Structure
存量OI: C 106.6k / P 110.3k，今日变化ΔOI: C +9.6k / P +22.4k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 47.9%，净 delta 敞口 -529k shares
Top ΔOI: P 155 +11,010 ｜ C 160 +2,860
仓位参考: Max Pain 145 ｜ Call Wall 150（-4.0%，弱）（OI 16.0k） ｜ Put Wall 155（-0.8%，弱）（OI 11.4k）
量化解读： 存量两侧均衡｜ATM IV 47.9%｜历史 Rank 94%（近端代理）｜IV/RV 1.31×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 529,116 股

📆 01-04 Forward Structure
存量OI: C 4.8k / P 2.6k，今日变化ΔOI: C +2.0k / P +1.0k，平值价格ATM: C $2.77 / P $4.00 ｜ ATM IV 30.4%，净 delta 敞口 17k shares
Top ΔOI: C 157 +555 ｜ C 170 +387 ｜ P 155 +376
仓位参考: Max Pain 150 ｜ Call Wall 160（+2.4%）（OI 1.0k） ｜ Put Wall 150（-4.0%，弱）（OI 0.6k）
量化解读： 存量 Call 重｜ATM IV 30.4%｜历史 Rank 94%（近端代理）｜IV/RV 0.83×（近似）｜净 delta 敞口 正 17,471 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-24/SPCX_morning.json