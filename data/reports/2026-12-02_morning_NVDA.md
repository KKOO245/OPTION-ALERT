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
🔴 **事件差分**: 12-04（2D）ATM IV 98.1% vs 12-07 67.2%（差 +30.9pp），覆盖 ISM 非制造业 PMI、Non Farm Payrolls、失业率、密歇根消费者信心 Consumer Sentiment Prel
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-09 155C ΔOI +3,927（距现价 +3.0%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## NVDA

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
NVDA  昨收 156.67 → 今开 153.07（-2.3%） | 较昨收变动（含盘初走势） ｜ 今日高 153.27 ｜ 低 149.80

Options: P/C成交量 0.69 | OI比 0.57 | ATM IV 86.0% | Skew 0.8pp | Term 0.73 | ExpMove ±0.0%（近端） | Rank 92%
量化视角： IV 历史高位（Rank 92%，期权偏贵）｜期限结构倒挂（Term 0.73，近月 IV 高于远月）｜保护溢价薄（Skew 0.8pp）｜存量 Call 偏重（OI比 0.57）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.69×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.57×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-04（2D）±0.0% ｜ 12-07（5D）±6.5% ｜ 12-09（7D）±7.6% ｜ 12-11（9D）±0.0%
   ⇒ IV–VIX Spread: +67.0pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 112,846,865 | GEX Change vs 上次快照 -118,468,218 | Flip: Primary Flip: 145.48（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 97%（带内） ｜ IV 有效性: VALID 1183 / LOW 356 / INVALID 813
结构观察区: Primary Flip 145.48（全链重定价，覆盖 97%）
最近结构参考: Flip 145（现价高于该位 3.5%）
量化视角： 正 Gamma（1.13亿，无历史分位）｜正 Gamma 减弱（1.18亿）｜现价位于 Flip 上方 3.47%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 155（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 145（全链重定价，覆盖 97%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-02 212.5C — Vol 15,739 | 最新价 $0.01 | OI 47→15772 (ΔOI +15725张) | ΔOI/Volume 99.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增15725张（+33457.4% vs前日OI），连续性待观察（方向未知）
12-02 165.0C — Vol 85,835 | 最新价 $0.42 | OI 9300→23905 (ΔOI +14605张) | ΔOI/Volume 17.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增14605张（+157.0% vs前日OI），连续性待观察（方向未知）
12-02 167.5C — Vol 44,269 | 最新价 $0.26 | OI 20792→32636 (ΔOI +11844张) | ΔOI/Volume 26.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增11844张（+57.0% vs前日OI），连续性待观察（方向未知）
12-04 170.0C — Vol 59,355 | 最新价 $0.94 | OI 34894→45923 (ΔOI +11029张) | ΔOI/Volume 18.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增11029张（+31.6% vs前日OI），连续性待观察（方向未知）
12-02 150.0P — Vol 56,385 | 最新价 $0.54 | OI 6552→16680 (ΔOI +10128张) | ΔOI/Volume 18.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增10128张（+154.6% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 63,331 张（Put 10,128 / Call 53,203），跨 2 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 286.3k / P 162.1k，今日成交量: C 295.3k / P 204.8k，平值价格ATM: C $1.92 / P $0.99 ｜ ATM IV 86.0%，预期波动 ±1.9%，Max Pain 155
Top ΔOI: C 212 +15,725 ｜ C 165 +14,605 ｜ C 167 +11,844

📆 Forward Expiration Structure

12-04  C +37.0k / P +28.5k ｜ Activity HIGH ｜ 2D
12-07  C +13.6k / P +12.0k ｜ Activity HIGH ｜ 5D
12-09  C +16.0k / P +3.1k ｜ Activity HIGH ｜ 7D
12-11  C +15.1k / P +7.9k ｜ Activity HIGH ｜ 9D

📆 12-04 Forward Structure
存量OI: C 580.8k / P 395.5k，今日变化ΔOI: C +37.0k / P +28.5k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 98.1%，净 delta 敞口 -1.4M shares
Top ΔOI: C 170 +11,029 ｜ C 175 +5,581
仓位参考: Max Pain 150 ｜ Call Wall 160（+6.3%，弱）（OI 61.7k） ｜ Put Wall 150（-0.4%，弱）（OI 17.2k）
量化解读： 存量 Call 重｜ATM IV 98.1%｜历史 Rank 92%（近端代理）｜IV/RV 0.80×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 1,368,323 股

📆 12-07 Forward Structure
存量OI: C 61.2k / P 31.9k，今日变化ΔOI: C +13.6k / P +12.0k，平值价格ATM: C $5.35 / P $4.45 ｜ ATM IV 67.2%，净 delta 敞口 -159k shares
Top ΔOI: C 170 +2,303 ｜ P 141 +2,134 ｜ C 160 +1,937
仓位参考: Max Pain 150 ｜ Call Wall 160（+6.3%，弱）（OI 6.8k） ｜ Put Wall 141（-6.3%）（OI 3.9k）
量化解读： 存量 Call 重｜ATM IV 67.2%｜历史 Rank 92%（近端代理）｜IV/RV 0.55×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 159,100 股

📆 12-09 Forward Structure
存量OI: C 29.5k / P 11.0k，今日变化ΔOI: C +16.0k / P +3.1k，平值价格ATM: C $6.00 / P $5.45 ｜ ATM IV 67.4%，净 delta 敞口 198k shares
Top ΔOI: C 155 +3,927 ｜ C 182 +3,580 ｜ C 170 +2,278
仓位参考: Max Pain 152 ｜ Call Wall 155（+3.0%，弱）（OI 5.6k） ｜ Put Wall 142（-5.7%，弱）（OI 1.1k）
量化解读： 存量 Call 重｜ATM IV 67.4%｜历史 Rank 92%（近端代理）｜IV/RV 0.55×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 198,097 股

📆 12-11 Forward Structure
存量OI: C 188.0k / P 125.9k，今日变化ΔOI: C +15.1k / P +7.9k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 74.2%，净 delta 敞口 -108k shares
Top ΔOI: C 170 +2,880 ｜ C 180 +2,074
仓位参考: Max Pain 155 ｜ Call Wall 160（+6.3%，弱）（OI 10.0k） ｜ Put Wall 150（-0.4%，弱）（OI 6.3k）
量化解读： 存量 Call 重｜ATM IV 74.2%｜历史 Rank 92%（近端代理）｜IV/RV 0.61×（近似）｜净 delta 敞口 负 107,835 股

📅 事件差分（观察，非因果）: 12-04（2D）ATM IV 98.1% vs 12-07 67.2%（差 +30.9pp）——覆盖 ISM 非制造业 PMI、Non Farm Payrolls、失业率、密歇根消费者信心 Consumer Sentiment Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime DOWN | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 3 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-02/NVDA_morning.json