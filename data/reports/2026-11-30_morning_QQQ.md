# 期权晨报 2026-11-30（快照 10:20 ET）

📊 市场环境

SPY $733.02 ｜ QQQ $658.15
VIX 23.20 ↓2.6%（5D -12.8%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 29.1（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据来源：全部更新自 2026-11-30

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周二 12-01 10:00　【高】ISM 制造业 PMI　预测 55 ｜ 实际 待公布 ｜ 前值 55.5
- 周二 12-01 10:00　【高】职位空缺(JOLTS) Job Openings　预测 7.45 ｜ 实际 待公布 ｜ 前值 7.523
- 周四 12-03 10:00　【高】ISM 非制造业 PMI　预测 54.5 ｜ 实际 待公布 ｜ 前值 54.5
- 周五 12-04 08:30　【高】Non Farm Payrolls　预测 90 ｜ 实际 待公布 ｜ 前值 165
- 周五 12-04 08:30　【高】失业率　预测 4.1 ｜ 实际 待公布 ｜ 前值 4.1
- 周五 12-04 10:00　【高】密歇根消费者信心 Consumer Sentiment Prel　预测 53 ｜ 实际 待公布 ｜ 前值 51

🔍 重点速览
🔴 **Gamma Regime 切换**: NEGATIVE → POSITIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）
🟡 **近现价集中开仓**: 12-01 650P ΔOI +3,415（距现价 -1.0%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-02 640P ΔOI +15,019 占该期限总 OI 13.7%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## QQQ

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
QQQ  昨收 650.99 → 今开 655.78（+0.7%） | 较昨收变动（含盘初走势） ｜ 今日高 658.30 ｜ 低 653.63

Options: P/C成交量 0.89 | OI比 1.02 | ATM IV 39.0% | Skew 6.5pp | Term 0.71 | ExpMove ±1.6%（近端） | Rank 94%
量化视角： IV 历史高位（Rank 94%，期权偏贵）｜期限结构倒挂（Term 0.71，近月 IV 高于远月）｜保护溢价显著（Skew 6.5pp，Put 明显贵于 Call）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.89×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 1.02×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量接近均衡
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 58% ｜ P/C OI(近端) 6%
量化视角的组合解读： Gamma 处于历史中位（GEX 分位 58%）｜近端持仓极端 Call 重（P/C OI 分位 6%，历史极低区）——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-01（1D）±1.6% ｜ 12-02（2D）±2.2% ｜ 12-03（3D）±2.5% ｜ 12-04（4D）±2.9%
   ⇒ IV–VIX Spread: +15.8pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 60,572,536 | GEX Change vs 上次快照 141,038,704 | Flip: Primary Flip: 654.49（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 96%（带内） ｜ IV 有效性: VALID 3608 / LOW 430 / INVALID 2094
结构观察区: Primary Flip 654.49（全链重定价，覆盖 96%）
最近结构参考: Flip 654（现价高于该位 0.3%）
量化视角： 正 Gamma（6057万，历史分位 58%，中性区）｜由负转正（+1.41亿）｜现价位于 Flip 上方 0.28%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 652（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 654（全链重定价，覆盖 96%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
11-30 647.0P — Vol 31,095 | 最新价 $4.78 | OI 193→24900 (ΔOI +24707张) | ΔOI/Volume 79.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增24707张（+12801.5% vs前日OI），连续性待观察（方向未知）
11-30 450.0P — Vol 19,284 | 最新价 $0.01 | OI 296→19458 (ΔOI +19162张) | ΔOI/Volume 99.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增19162张（+6473.6% vs前日OI），连续性待观察（方向未知）
12-02 640.0P — Vol 17,144 | 最新价 $5.89 | OI 358→15377 (ΔOI +15019张) | ΔOI/Volume 87.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增15019张（+4195.2% vs前日OI），连续性待观察（方向未知）
12-04 605.0P — Vol 19,837 | 最新价 $1.90 | OI 4081→17663 (ΔOI +13582张) | ΔOI/Volume 68.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增13582张（+332.8% vs前日OI），连续性待观察（方向未知）
12-03 620.0P — Vol 10,255 | 最新价 $2.70 | OI 590→10591 (ΔOI +10001张) | ΔOI/Volume 97.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增10001张（+1695.1% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 82,471 张（Put 82,471 / Call 0），跨 4 个期限｜近端保护（2 档，距现价 ≤5%，权利金合计约 $26M，买/卖方向不可观测）｜远端彩票/名义（1 档，距现价 >10%，价 ≤$0.05）｜多期限 Put 集中加仓呈尾部对冲特征（买/卖方向不可观测）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 470.5k / P 479.6k，今日成交量: C 409.1k / P 384.7k，平值价格ATM: C $2.38 / P $3.15 ｜ ATM IV 39.0%，预期波动 ±0.8%，Max Pain 652
Top ΔOI: P 647 +24,707 ｜ P 580 -24,140 ｜ P 450 +19,162

📆 Forward Expiration Structure

12-01  C +10.5k / P +27.1k ｜ Activity HIGH ｜ 1D
12-02  C +6.4k / P +15.1k ｜ Activity HIGH ｜ 2D
12-03  C +2.4k / P +26.5k ｜ Activity HIGH ｜ 3D
12-04  C +16.0k / P +69.4k ｜ Activity HIGH ｜ 4D

📆 12-01 Forward Structure
存量OI: C 50.7k / P 80.8k，今日变化ΔOI: C +10.5k / P +27.1k，平值价格ATM: C $4.85 / P $5.66 ｜ ATM IV 34.4%，净 delta 敞口 65k shares
Top ΔOI: P 650 +3,415 ｜ P 617 +3,127 ｜ P 622 +3,097
仓位参考: Max Pain 641 ｜ Call Wall 660（+0.6%，弱）（OI 2.3k） ｜ Put Wall 650（-1.0%，弱）（OI 4.0k）
量化解读： 存量 Put 重｜ATM IV 34.4%｜历史 Rank 94%（近端代理）｜IV/RV 0.84×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 64,628 股

📆 12-02 Forward Structure
存量OI: C 35.4k / P 74.0k，今日变化ΔOI: C +6.4k / P +15.1k，平值价格ATM: C $6.82 / P $7.34 ｜ ATM IV 33.9%，净 delta 敞口 -105k shares
Top ΔOI: P 640 +15,019 ｜ P 630 -12,115 ｜ P 601 +2,864
仓位参考: Max Pain 640 ｜ Call Wall 650（-1.0%）（OI 4.4k） ｜ Put Wall 640（-2.5%）（OI 15.4k）
量化解读： 存量 Put 重｜ATM IV 33.9%｜历史 Rank 94%（近端代理）｜IV/RV 0.83×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 104,906 股

📆 12-03 Forward Structure
存量OI: C 27.5k / P 71.8k，今日变化ΔOI: C +2.4k / P +26.5k，平值价格ATM: C $8.20 / P $7.90 ｜ ATM IV 33.5%，净 delta 敞口 -288k shares
Top ΔOI: P 620 +10,001 ｜ P 610 +6,835 ｜ P 636 +3,934
仓位参考: Max Pain 642 ｜ Call Wall 665（+1.3%，弱）（OI 4.5k）
量化解读： 存量 Put 重｜ATM IV 33.5%｜历史 Rank 94%（近端代理）｜IV/RV 0.82×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 287,871 股

📆 12-04 Forward Structure
存量OI: C 187.7k / P 358.4k，今日变化ΔOI: C +16.0k / P +69.4k，平值价格ATM: C $9.93 / P $9.11 ｜ ATM IV 33.5%，净 delta 敞口 -218k shares
Top ΔOI: P 605 +13,582 ｜ P 600 +8,840 ｜ P 595 +8,713
仓位参考: Max Pain 645 ｜ Call Wall 665（+1.3%，弱）（OI 12.3k） ｜ Put Wall 640（-2.5%，弱）（OI 8.8k）
量化解读： 存量 Put 重｜ATM IV 33.5%｜历史 Rank 94%（近端代理）｜IV/RV 0.82×（近似）｜净 delta 敞口 负 218,409 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 3 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-11-30/QQQ_morning.json