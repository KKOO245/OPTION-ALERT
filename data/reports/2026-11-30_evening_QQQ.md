# 期权晚报 2026-11-30（快照 16:40 ET）

📊 市场环境

SPY $732.92 ｜ QQQ $658.15
VIX 21.96 ↓7.8%（5D -17.5%） ｜ Vol Regime: ELEVATED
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
🟡 **近现价集中开仓**: 12-01 650P ΔOI +3,415（距现价 -1.2%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-02 640P ΔOI +15,019 占该期限总 OI 13.7%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## QQQ

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
QQQ: 今开 655.78 → 收盘 658.15（+0.4%） ｜ 今日高 661.76 ｜ 低 653.39 ｜ 昨收 650.99 → 收盘 658.15（+1.1%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-07，窗口结束前不做对错判定）

Options: P/C成交量 0.94 | OI比 1.02 | ATM IV 43.8% | Skew -12.2pp | Term 0.60 | ExpMove ±1.2%（近端） | Rank 96%
量化视角： IV 历史高位（Rank 96%，期权偏贵）｜期限结构倒挂（Term 0.60，近月 IV 高于远月）｜Put 保护异常便宜（Skew -12.2pp，Put IV < Call IV）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.94×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 1.02×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量接近均衡
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 62% ｜ P/C OI(近端) 6%
量化视角的组合解读： Gamma 处于历史中位（GEX 分位 62%）｜近端持仓极端 Call 重（P/C OI 分位 6%，历史极低区）——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-01（1D）±1.2% ｜ 12-02（2D）±1.8% ｜ 12-03（3D）±2.2% ｜ 12-04（4D）±2.6%
   ⇒ IV–VIX Spread: +21.9pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 103,283,960 | GEX Change vs 上次快照 42,711,423 | Flip: Primary Flip: 653.78（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 91%（带内） ｜ IV 有效性: VALID 3311 / LOW 542 / INVALID 2279
结构观察区: Primary Flip 653.78（全链重定价，覆盖 91%）
最近结构参考: Flip 654（现价高于该位 0.7%）
量化视角： 正 Gamma（1.03亿，历史分位 62%，中性区）｜正 Gamma 增强（+4271万）｜现价位于 Flip 上方 0.67%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 652（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 654（全链重定价，覆盖 91%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-02 640.0P — Vol 18,766 | 最新价 $1.41 | OI 358→15377 (ΔOI +15019张) | ΔOI/Volume 80.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增15019张（+4195.2% vs前日OI），连续性待观察（方向未知）
12-04 605.0P — Vol 3,423 | 最新价 $0.44 | OI 4081→17663 (ΔOI +13582张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增13582张（+332.8% vs前日OI），连续性待观察（方向未知）
12-03 620.0P — Vol 22,745 | 最新价 $0.62 | OI 590→10591 (ΔOI +10001张) | ΔOI/Volume 44.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增10001张（+1695.1% vs前日OI），连续性待观察（方向未知）
量化视角： 3 个事件合计 ΔOI ≈ 38,602 张（Put 38,602 / Call 0），跨 3 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $2M，买/卖方向不可观测）｜多期限 Put 集中加仓呈尾部对冲特征（买/卖方向不可观测）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-01  C +10.5k / P +27.1k ｜ Activity HIGH ｜ 1D
12-02  C +6.4k / P +15.1k ｜ Activity HIGH ｜ 2D
12-03  C +2.4k / P +26.5k ｜ Activity HIGH ｜ 3D
12-04  C +16.0k / P +69.4k ｜ Activity HIGH ｜ 4D

📆 12-01 Forward Structure
存量OI: C 50.7k / P 80.8k，今日变化ΔOI: C +10.5k / P +27.1k，平值价格ATM: C $3.80 / P $4.23 ｜ ATM IV 29.5%，净 delta 敞口 195k shares
Top ΔOI: P 650 +3,415 ｜ P 617 +3,127 ｜ P 622 +3,097
仓位参考: Max Pain 641 ｜ Call Wall 660（+0.3%，弱）（OI 2.3k） ｜ Put Wall 650（-1.2%，弱）（OI 4.0k）
量化解读： 存量 Put 重｜ATM IV 29.5%｜历史 Rank 96%（近端代理）｜IV/RV 0.72×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 195,111 股

📆 12-02 Forward Structure
存量OI: C 35.4k / P 74.0k，今日变化ΔOI: C +6.4k / P +15.1k，平值价格ATM: C $5.95 / P $6.13 ｜ ATM IV 30.5%，净 delta 敞口 -15k shares
Top ΔOI: P 640 +15,019 ｜ P 630 -12,115 ｜ P 601 +2,864
仓位参考: Max Pain 640 ｜ Call Wall 650（-1.2%）（OI 4.4k） ｜ Put Wall 640（-2.8%）（OI 15.4k）
量化解读： 存量 Put 重｜ATM IV 30.5%｜历史 Rank 96%（近端代理）｜IV/RV 0.75×（近似）｜净 delta 敞口 负 14,893 股

📆 12-03 Forward Structure
存量OI: C 27.5k / P 71.8k，今日变化ΔOI: C +2.4k / P +26.5k，平值价格ATM: C $7.37 / P $7.34 ｜ ATM IV 31.0%，净 delta 敞口 -199k shares
Top ΔOI: P 620 +10,001 ｜ P 610 +6,835 ｜ P 636 +3,934
仓位参考: Max Pain 642 ｜ Call Wall 665（+1.0%，弱）（OI 4.5k）
量化解读： 存量 Put 重｜ATM IV 31.0%｜历史 Rank 96%（近端代理）｜IV/RV 0.76×（近似）｜净 delta 敞口 负 199,283 股

📆 12-04 Forward Structure
存量OI: C 187.7k / P 358.4k，今日变化ΔOI: C +16.0k / P +69.4k，平值价格ATM: C $8.80 / P $8.66 ｜ ATM IV 31.6%，净 delta 敞口 -17k shares
Top ΔOI: P 605 +13,582 ｜ P 600 +8,840 ｜ P 595 +8,713
仓位参考: Max Pain 645 ｜ Call Wall 665（+1.0%，弱）（OI 12.3k） ｜ Put Wall 640（-2.8%，弱）（OI 8.8k）
量化解读： 存量 Put 重｜ATM IV 31.6%｜历史 Rank 96%（近端代理）｜IV/RV 0.77×（近似）｜净 delta 敞口 负 16,914 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-11-30/QQQ_evening.json