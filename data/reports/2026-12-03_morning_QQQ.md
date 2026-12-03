# 期权晨报 2026-12-03（快照 10:20 ET）

📊 市场环境

SPY $735.64 ｜ QQQ $669.24
VIX 19.52 ↑6.2%（5D -27.2%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 46.6（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据来源：全部更新自 2026-12-03

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周四 12-03 10:00　【高】ISM 非制造业 PMI　预测 54.5 ｜ 实际 55.8 ｜ 前值 54.5　✅ 今日已公布
- 周五 12-04 08:30　【高】Non Farm Payrolls　预测 90 ｜ 实际 待公布 ｜ 前值 165
- 周五 12-04 08:30　【高】失业率　预测 4.1 ｜ 实际 待公布 ｜ 前值 4.1
- 周五 12-04 10:00　【高】密歇根消费者信心 Consumer Sentiment Prel　预测 53 ｜ 实际 待公布 ｜ 前值 51

🔍 重点速览
🟡 **近现价集中开仓**: 12-04 640P ΔOI +2,026（距现价 -4.0%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-09 600P ΔOI +7,620 占该期限总 OI 12.7%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## QQQ

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
QQQ  昨收 666.26 → 今开 663.56（-0.4%） | 较昨收变动（含盘初走势） ｜ 今日高 669.70 ｜ 低 663.42

Options: P/C成交量 0.96 | OI比 2.07 | ATM IV 36.2% | Skew 5.7pp | Term 0.66 | ExpMove ±1.5%（近端） | Rank 92%
量化视角： IV 历史高位（Rank 92%，期权偏贵）｜期限结构倒挂（Term 0.66，近月 IV 高于远月）｜保护溢价中性（Skew 5.7pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.96×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 2.07×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Put-dominant
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 55% ｜ P/C OI(近端) 80%
量化视角的组合解读： Gamma 处于历史中位（GEX 分位 55%）｜近端持仓结构中性（P/C OI 分位 80%）——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-04（1D）±1.5% ｜ 12-07（4D）±1.9% ｜ 12-08（5D）±2.2% ｜ 12-09（6D）±2.6%
   ⇒ IV–VIX Spread: +16.7pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 29,213,035 | GEX Change vs 上次快照 -47,536,031 | Flip: Primary Flip: 665.89（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 98%（带内） ｜ IV 有效性: VALID 2986 / LOW 393 / INVALID 2981
结构观察区: Primary Flip 665.89（全链重定价，覆盖 98%）
最近结构参考: Flip 666（现价高于该位 0.1%）
量化视角： 正 Gamma（2921万，历史分位 55%，中性区）｜正 Gamma 减弱（4754万）｜现价位于 Flip 上方 0.10%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 665（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 666（全链重定价，覆盖 98%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 715.0C — Vol 90,560 | 最新价 $1.84 | OI 118643→152899 (ΔOI +34256张) | ΔOI/Volume 37.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增34256张（+28.9% vs前日OI），连续性待观察（方向未知）
12-18 620.0P — Vol 17,868 | 最新价 $2.72 | OI 61588→72639 (ΔOI +11051张) | ΔOI/Volume 61.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增11051张（+17.9% vs前日OI），连续性待观察（方向未知）
12-09 600.0P — Vol 8,073 | 最新价 $0.19 | OI 433→8053 (ΔOI +7620张) | ΔOI/Volume 94.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7620张（+1759.8% vs前日OI），连续性待观察（方向未知）
12-07 661.0P — Vol 8,016 | 最新价 $4.49 | OI 113→7642 (ΔOI +7529张) | ΔOI/Volume 93.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7529张（+6662.8% vs前日OI），连续性待观察（方向未知）
12-07 649.0P — Vol 7,698 | 最新价 $1.71 | OI 151→7625 (ΔOI +7474张) | ΔOI/Volume 97.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7474张（+4949.7% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 67,930 张（Put 33,674 / Call 34,256），跨 4 个期限｜近端保护（2 档，距现价 ≤5%，权利金合计约 $8M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 98.8k / P 204.7k，今日成交量: C 457.1k / P 438.4k，平值价格ATM: C $2.66 / P $2.57 ｜ ATM IV 36.2%，预期波动 ±0.8%，Max Pain 665
Top ΔOI: P 650 +6,267 ｜ C 670 +4,557 ｜ C 673 +3,652

📆 Forward Expiration Structure

12-04  C +14.6k / P +19.5k ｜ Activity HIGH ｜ 1D
12-07  C +7.3k / P +38.4k ｜ Activity HIGH ｜ 4D
12-08  C +4.8k / P +13.9k ｜ Activity HIGH ｜ 5D
12-09  C +4.2k / P +18.0k ｜ Activity HIGH ｜ 6D

📆 12-04 Forward Structure
存量OI: C 231.2k / P 495.2k，今日变化ΔOI: C +14.6k / P +19.5k，平值价格ATM: C $5.09 / P $4.70 ｜ ATM IV 31.1%，净 delta 敞口 -3k shares
Top ΔOI: P 630 -3,318 ｜ P 640 +2,026 ｜ P 635 -2,009
仓位参考: Max Pain 657 ｜ Call Wall 670（+0.5%，弱）（OI 15.8k） ｜ Put Wall 650（-2.5%，弱）（OI 15.7k）
量化解读： 存量 Put 重｜ATM IV 31.1%｜历史 Rank 92%（近端代理）｜IV/RV 0.79×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 3,368 股

📆 12-07 Forward Structure
存量OI: C 34.5k / P 88.8k，今日变化ΔOI: C +7.3k / P +38.4k，平值价格ATM: C $6.70 / P $6.06 ｜ ATM IV 22.2%，净 delta 敞口 -398k shares
Top ΔOI: P 661 +7,529 ｜ P 649 +7,474
仓位参考: Max Pain 661 ｜ Call Wall 670（+0.5%，弱）（OI 2.3k） ｜ Put Wall 661（-0.8%，弱）（OI 7.6k）
量化解读： 存量 Put 重｜ATM IV 22.2%｜历史 Rank 92%（近端代理）｜IV/RV 0.57×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 398,325 股

📆 12-08 Forward Structure
存量OI: C 19.7k / P 48.7k，今日变化ΔOI: C +4.8k / P +13.9k，平值价格ATM: C $7.43 / P $7.12 ｜ ATM IV 23.1%，净 delta 敞口 13k shares
Top ΔOI: P 630 +1,438
仓位参考: Max Pain 658 ｜ Call Wall 670（+0.5%，弱）（OI 1.2k）
量化解读： 存量 Put 重｜ATM IV 23.1%｜历史 Rank 92%（近端代理）｜IV/RV 0.59×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 12,678 股

📆 12-09 Forward Structure
存量OI: C 23.6k / P 36.4k，今日变化ΔOI: C +4.2k / P +18.0k，平值价格ATM: C $8.69 / P $8.46 ｜ ATM IV 24.9%，净 delta 敞口 -187k shares
Top ΔOI: P 600 +7,620 ｜ P 650 +1,259
仓位参考: Max Pain 664 ｜ Call Wall 665（-0.2%）（OI 4.4k） ｜ Put Wall 650（-2.5%，弱）（OI 2.7k）
量化解读： 存量 Put 重｜ATM IV 24.9%｜历史 Rank 92%（近端代理）｜IV/RV 0.63×（近似）｜净 delta 敞口 负 187,032 股

📅 事件差分（观察，非因果）: 12-04（1D）ATM IV 31.1% vs 12-07 22.2%（差 +8.9pp）——覆盖 ISM 非制造业 PMI、Non Farm Payrolls、失业率、密歇根消费者信心 Consumer Sentiment Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime DOWN | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-03/QQQ_morning.json