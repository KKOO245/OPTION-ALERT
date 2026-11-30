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
🔴 **事件差分**: 12-02（2D）ATM IV 62.7% vs 12-04 0.0%（差 +62.7pp），覆盖 ISM 制造业 PMI、职位空缺(JOLTS) Job Openings
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-02 38C ΔOI -503（距现价 -2.1%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-07 42C ΔOI +1,027 占该期限总 OI 12.1%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## SLV

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SLV  昨收 39.40 → 今开 38.60（-2.0%） | 较昨收变动（含盘初走势） ｜ 今日高 39.03 ｜ 低 38.58

Options: P/C成交量 0.65 | OI比 0.53 | ATM IV 62.7% | Skew 0.1pp | Term 0.82 | ExpMove ±3.9%（近端） | Rank 91%
量化视角： IV 历史高位（Rank 91%，期权偏贵）｜期限结构倒挂（Term 0.82，近月 IV 高于远月）｜保护溢价薄（Skew 0.1pp）｜存量 Call 偏重（OI比 0.53）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.65×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.53×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-02（2D）±3.9% ｜ 12-04（4D）±0.0% ｜ 12-07（7D）±6.3% ｜ 12-09（9D）±7.2%
   ⇒ IV–VIX Spread: +39.5pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 25,334,475 | GEX Change vs 上次快照 -2,926,703 | Flip: Primary Flip: 37.37（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 97%（带内） ｜ IV 有效性: VALID 834 / LOW 218 / INVALID 710
结构观察区: Primary Flip 37.37（全链重定价，覆盖 97%）
Put Wall 40（弱结构｜现价低于该位 2.9%）
最近结构参考: Put Wall 40（现价低于该位 2.9%）
量化视角： 正 Gamma（2533万，无历史分位）｜正 Gamma 减弱（293万）｜现价位于 Flip 上方 3.90%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 40（Put Wall，弱结构） / 39（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 37（全链重定价，覆盖 97%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 30.0P — Vol 12,841 | 最新价 $0.15 | OI 14098→23983 (ΔOI +9885张) | ΔOI/Volume 77.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9885张（+70.1% vs前日OI），连续性待观察（方向未知）
12-31 40.0C — Vol 4,562 | 最新价 $2.30 | OI 2925→5281 (ΔOI +2356张) | ΔOI/Volume 51.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2356张（+80.5% vs前日OI），连续性待观察（方向未知）
11-30 36.5P — Vol 2,255 | 最新价 $0.03 | OI 1827→3765 (ΔOI +1938张) | ΔOI/Volume 85.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1938张（+106.1% vs前日OI），连续性待观察（方向未知）
12-31 34.0P — Vol 1,706 | 最新价 $0.73 | OI 736→2360 (ΔOI +1624张) | ΔOI/Volume 95.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1624张（+220.7% vs前日OI），连续性待观察（方向未知）
12-18 32.0P — Vol 2,887 | 最新价 $0.28 | OI 1893→3493 (ΔOI +1600张) | ΔOI/Volume 55.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1600张（+84.5% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 17,403 张（Put 15,047 / Call 2,356），跨 3 个期限｜远端彩票/名义（3 档，距现价 >10%，价 ≤$0.05）｜多期限 Put 集中加仓呈尾部对冲特征（买/卖方向不可观测）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 43.1k / P 23.0k，今日成交量: C 10.4k / P 6.8k，平值价格ATM: C $0.19 / P $0.35 ｜ ATM IV 62.7%，预期波动 ±1.4%，Max Pain 39
Top ΔOI: P 36 +1,938 ｜ C 40 +1,350 ｜ P 39 +1,136

📆 Forward Expiration Structure

12-02  C +0.7k / P +2.5k ｜ Activity HIGH ｜ 2D
12-04  C +5.1k / P +2.4k ｜ Activity HIGH ｜ 4D
12-07  C +1.6k / P +0.8k ｜ Activity HIGH ｜ 7D
12-09  C +0.6k / P +0.4k ｜ Activity HIGH ｜ 9D

📆 12-02 Forward Structure
存量OI: C 19.0k / P 8.6k，今日变化ΔOI: C +0.7k / P +2.5k，平值价格ATM: C $0.71 / P $0.81 ｜ ATM IV 62.7%，净 delta 敞口 -64k shares
Top ΔOI: C 38 -503
仓位参考: Max Pain 38 ｜ Call Wall 42（+8.2%）（OI 5.1k） ｜ Put Wall 39（+0.4%，弱）（OI 0.8k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 62.7%｜历史 Rank 91%（近端代理）｜IV/RV 1.20×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 63,857 股

📆 12-04 Forward Structure
存量OI: C 126.6k / P 24.8k，今日变化ΔOI: C +5.1k / P +2.4k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 0.0%，净 delta 敞口 12k shares
Top ΔOI: C 40 +922 ｜ C 42 +802 ｜ C 41 +705
仓位参考: Max Pain 40 ｜ Put Wall 40（+3.0%）（OI 4.4k）
量化解读： 存量 Call 重｜净 delta 敞口 正 12,131 股

📆 12-07 Forward Structure
存量OI: C 6.0k / P 2.5k，今日变化ΔOI: C +1.6k / P +0.8k，平值价格ATM: C $1.15 / P $1.31 ｜ ATM IV 54.7%，净 delta 敞口 13k shares
Top ΔOI: C 42 +1,027 ｜ P 39 +210
仓位参考: Max Pain 34 ｜ Call Wall 42（+8.2%，弱）（OI 1.2k） ｜ Put Wall 39（+0.4%，弱）（OI 0.2k）
量化解读： 存量 Call 重｜ATM IV 54.7%｜历史 Rank 91%（近端代理）｜IV/RV 1.05×（近似）｜净 delta 敞口 正 13,198 股

📆 12-09 Forward Structure
存量OI: C 2.8k / P 1.3k，今日变化ΔOI: C +0.6k / P +0.4k，平值价格ATM: C $1.32 / P $1.46 ｜ ATM IV 57.4%，净 delta 敞口 -5k shares
Top ΔOI: P 39 +81 ｜ P 36 +68
仓位参考: Max Pain 36 ｜ Call Wall 42（+8.2%，弱）（OI 0.4k） ｜ Put Wall 35（-9.9%）（OI 0.3k）
量化解读： 存量 Call 重｜ATM IV 57.4%｜历史 Rank 91%（近端代理）｜IV/RV 1.10×（近似）｜净 delta 敞口 负 5,220 股

📅 事件差分（观察，非因果）: 12-02（2D）ATM IV 62.7% vs 12-04 0.0%（差 +62.7pp）——覆盖 ISM 制造业 PMI、职位空缺(JOLTS) Job Openings
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime DOWN | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-11-30/SLV_morning.json