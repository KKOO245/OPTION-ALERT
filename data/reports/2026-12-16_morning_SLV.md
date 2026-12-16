# 期权晨报 2026-12-16（快照 09:08 ET）

📊 市场环境

SPY $697.07 ｜ QQQ $638.94
VIX 24.38 ↓4.0%（5D +17.6%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 22.6（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-16 14:08） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-16 08:30　【高】零售销售 MoM　预测 0 ｜ 实际 0 ｜ 前值 0.3　✅ 今日已公布
- 周四 12-17 08:30　【高】新屋开工　预测 1.254 ｜ 实际 待公布 ｜ 前值 1.309
- 周四 12-17 08:30　【高】建筑许可 Prel　预测 1.31 ｜ 实际 待公布 ｜ 前值 1.295

🔍 重点速览
🟡 **近现价集中开仓**: 12-18 37P ΔOI +1,792（距现价 -2.8%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SLV---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SLV  昨收 38.58 → 今开 38.36（-0.6%） | 较昨收变动（含盘初走势） ｜ 今日高 39.17 ｜ 低 38.30

Options: P/C成交量 0.72 | OI比 0.68 | ATM IV 60.2% | Skew 2.6pp | Term 0.85 | ExpMove ±0.0%（近端） | Rank 88%
量化视角： IV 历史高位（Rank 88%，期权偏贵）｜期限结构倒挂（Term 0.85，近月 IV 高于远月）｜保护溢价中性（Skew 2.6pp）｜存量 Call 偏重（OI比 0.68）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.72×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.68×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-18（2D）±0.0% ｜ 12-21（5D）±5.7% ｜ 12-23（7D）±6.6% ｜ 12-24（8D）±0.0%
   ⇒ IV–VIX Spread: +35.8pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 19,744,199 | GEX Change vs 上次快照 -13,268,288 | Flip: Primary Flip: 37.54（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 853 / LOW 290 / INVALID 815
结构观察区: Primary Flip 37.54（全链重定价，覆盖 99%）
Put Wall 35（弱结构｜现价高于该位 8.8%）
最近结构参考: Flip 38（现价高于该位 1.4%）
量化视角： 正 Gamma（1974万，无历史分位）｜正 Gamma 减弱（1327万）｜现价位于 Flip 上方 1.42%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 35（Put Wall，弱结构）；上方 38（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 38（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 44.5C — Vol 5,681 | 最新价 $0.57 | OI 1682→7310 (ΔOI +5628张) | ΔOI/Volume 99.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5628张（+334.6% vs前日OI），连续性待观察（方向未知）
01-15 46.5C — Vol 5,466 | 最新价 $0.38 | OI 3361→8801 (ΔOI +5440张) | ΔOI/Volume 99.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5440张（+161.9% vs前日OI），连续性待观察（方向未知）
12-18 40.0C — Vol 18,485 | 最新价 $0.35 | OI 13019→17371 (ΔOI +4352张) | ΔOI/Volume 23.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4352张（+33.4% vs前日OI），连续性待观察（方向未知）
12-31 39.0C — Vol 3,623 | 最新价 $1.44 | OI 542→3834 (ΔOI +3292张) | ΔOI/Volume 90.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3292张（+607.4% vs前日OI），连续性待观察（方向未知）
01-08 50.0C — Vol 2,698 | 最新价 $0.10 | OI 7287→9903 (ΔOI +2616张) | ΔOI/Volume 97.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2616张（+35.9% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 21,328 张（Put 0 / Call 21,328），跨 4 个期限——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 24.2k / P 16.4k，今日成交量: C 16.0k / P 11.6k，平值价格ATM: C $0.86 / P $0.23 ｜ ATM IV 60.2%，预期波动 ±2.9%，Max Pain 38
Top ΔOI: C 40 +1,198 ｜ P 38 +870 ｜ P 38 +821

📆 Forward Expiration Structure

12-18  C +7.3k / P +19 ｜ Activity HIGH ｜ 2D
12-21  C +0.8k / P +0.6k ｜ Activity HIGH ｜ 5D
12-23  C +0.5k / P +0.4k ｜ Activity HIGH ｜ 7D
12-24  C +1.2k / P +0.3k ｜ Activity HIGH ｜ 8D

📆 12-18 Forward Structure
存量OI: C 588.8k / P 228.9k，今日变化ΔOI: C +7.3k / P +19，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 0.0%，净 delta 敞口 353k shares
Top ΔOI: C 40 +4,352 ｜ P 37 +1,792 ｜ P 38 -826
仓位参考: Max Pain 42 ｜ Call Wall 40（+5.1%，弱）（OI 17.4k） ｜ Put Wall 35（-8.1%，弱）（OI 20.9k）
量化解读： 存量 Call 重｜净 delta 敞口 正 353,364 股

📆 12-21 Forward Structure
存量OI: C 10.8k / P 6.3k，今日变化ΔOI: C +0.8k / P +0.6k，平值价格ATM: C $1.43 / P $0.75 ｜ ATM IV 52.0%，净 delta 敞口 4k shares
Top ΔOI: C 41 +375 ｜ P 35 +320 ｜ C 41 +85
仓位参考: Max Pain 40 ｜ Call Wall 40.5（+6.4%，弱）（OI 1.6k） ｜ Put Wall 35.5（-6.8%，弱）（OI 1.5k）
量化解读： 存量 Call 重｜ATM IV 52.0%｜历史 Rank 88%（近端代理）｜IV/RV 1.03×（近似）｜净 delta 敞口 正 3,595 股

📆 12-23 Forward Structure
存量OI: C 4.2k / P 1.6k，今日变化ΔOI: C +0.5k / P +0.4k，平值价格ATM: C $1.58 / P $0.92 ｜ ATM IV 53.3%，净 delta 敞口 2k shares
Top ΔOI: C 41 +101
仓位参考: Max Pain 39 ｜ Call Wall 40（+5.1%）（OI 2.1k） ｜ Put Wall 38.5（+1.1%）（OI 0.5k）
量化解读： 存量 Call 重｜ATM IV 53.3%｜历史 Rank 88%（近端代理）｜IV/RV 1.06×（近似）｜净 delta 敞口 正 2,364 股

📆 12-24 Forward Structure
存量OI: C 36.8k / P 21.5k，今日变化ΔOI: C +1.2k / P +0.3k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 0.0%，净 delta 敞口 11k shares
Top ΔOI: P 37 +286
仓位参考: Max Pain 40 ｜ Call Wall 41（+7.7%，弱）（OI 2.3k） ｜ Put Wall 35（-8.1%）（OI 7.8k）
量化解读： 存量 Call 重｜净 delta 敞口 正 10,741 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-16/SLV_morning.json