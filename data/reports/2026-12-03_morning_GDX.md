# 期权晨报 2026-12-03（快照 10:20 ET）

📊 市场环境

SPY $735.64 ｜ QQQ $669.56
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
🔴 **事件差分**: 12-04（1D）ATM IV 60.0% vs 12-07 41.4%（差 +18.5pp），覆盖 ISM 非制造业 PMI、Non Farm Payrolls、失业率、密歇根消费者信心 Consumer Sentiment Prel
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-04 78P ΔOI +2,001（距现价 -4.8%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-07 81C ΔOI +537 占该期限总 OI 10.9%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## GDX

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
GDX  昨收 79.58 → 今开 82.11（+3.2%） | 较昨收变动（含盘初走势） ｜ 今日高 82.92 ｜ 低 81.68

Options: P/C成交量 0.20 | OI比 0.45 | ATM IV 60.0% | Skew 11.4pp | Term 0.73 | ExpMove ±2.5%（近端） | Rank 94%
量化视角： IV 历史高位（Rank 94%，期权偏贵）｜期限结构倒挂（Term 0.73，近月 IV 高于远月）｜保护溢价显著（Skew 11.4pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.45）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.20×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.45×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-04（1D）±2.5% ｜ 12-07（4D）±5.8% ｜ 12-09（6D）±2.4% ｜ 12-11（8D）±5.9%
   ⇒ IV–VIX Spread: +40.4pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 29,985,840 | GEX Change vs 上次快照 -27,606,806 | Flip: Primary Flip: 78.06（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 91%（带内） ｜ IV 有效性: VALID 512 / LOW 193 / INVALID 527
结构观察区: Primary Flip 78.06（全链重定价，覆盖 91%）
最近结构参考: Flip 78（现价高于该位 5.6%）
量化视角： 正 Gamma（2999万，无历史分位）｜正 Gamma 减弱（2761万）｜现价位于 Flip 上方 5.62%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 76（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 78（全链重定价，覆盖 91%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 74.0P — Vol 5,831 | 最新价 $0.58 | OI 751→6413 (ΔOI +5662张) | ΔOI/Volume 97.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5662张（+753.9% vs前日OI），连续性待观察（方向未知）
12-11 77.0P — Vol 3,402 | 最新价 $1.34 | OI 521→3560 (ΔOI +3039张) | ΔOI/Volume 89.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3039张（+583.3% vs前日OI），连续性待观察（方向未知）
12-11 83.0C — Vol 2,940 | 最新价 $1.35 | OI 118→3053 (ΔOI +2935张) | ΔOI/Volume 99.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2935张（+2487.3% vs前日OI），连续性待观察（方向未知）
12-31 79.0P — Vol 2,524 | 最新价 $3.95 | OI 4→2524 (ΔOI +2520张) | ΔOI/Volume 99.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2520张（+63000.0% vs前日OI），连续性待观察（方向未知）
12-11 75.0P — Vol 2,967 | 最新价 $0.80 | OI 1492→3941 (ΔOI +2449张) | ΔOI/Volume 82.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2449张（+164.1% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 16,605 张（Put 13,670 / Call 2,935），跨 2 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $1M，买/卖方向不可观测）｜多期限 Put 集中加仓呈尾部对冲特征（买/卖方向不可观测）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-04  C -1.7k / P +4.0k ｜ Activity HIGH ｜ 1D
12-07  C +1.0k / P +0.3k ｜ Activity HIGH ｜ 4D
12-09  C +0.3k / P -6 ｜ Activity MEDIUM △ ｜ 6D
12-11  C +5.2k / P +12.2k ｜ Activity HIGH ｜ 8D

📆 12-04 Forward Structure
存量OI: C 78.3k / P 35.1k，今日变化ΔOI: C -1.7k / P +4.0k，平值价格ATM: C $0.97 / P $1.10 ｜ ATM IV 60.0%，净 delta 敞口 -319k shares
Top ΔOI: C 76 -3,407 ｜ P 78 +2,001 ｜ P 78 +1,418
仓位参考: Max Pain 76 ｜ Call Wall 79（-4.2%，弱）（OI 17.0k） ｜ Put Wall 78（-5.4%，弱）（OI 2.1k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 60.0%｜历史 Rank 94%（近端代理）｜IV/RV 1.06×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 318,555 股

📆 12-07 Forward Structure
存量OI: C 3.0k / P 1.9k，今日变化ΔOI: C +1.0k / P +0.3k，平值价格ATM: C $1.70 / P $3.05 ｜ ATM IV 41.4%，净 delta 敞口 54k shares
Top ΔOI: C 81 +537 ｜ P 78 +241 ｜ C 83 +218
仓位参考: Max Pain 77 ｜ Call Wall 81（-1.8%，弱）（OI 0.8k） ｜ Put Wall 78（-5.4%，弱）（OI 0.5k）
量化解读： 存量 Call 重｜ATM IV 41.4%｜历史 Rank 94%（近端代理）｜IV/RV 0.74×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 53,945 股

12-09（MEDIUM △）Top ΔOI: 79C +108 ｜ 82C +88
12-09（MEDIUM △）仓位参考: Max Pain 79 ｜ Call Wall 82（-0.5%，弱）（OI 0.2k） ｜ Put Wall 78（-5.4%）（OI 0.6k）

📆 12-11 Forward Structure
存量OI: C 18.8k / P 28.0k，今日变化ΔOI: C +5.2k / P +12.2k，平值价格ATM: C $2.23 / P $2.65 ｜ ATM IV 48.4%，净 delta 敞口 69k shares
Top ΔOI: P 74 +5,662 ｜ P 77 +3,039 ｜ C 83 +2,935
仓位参考: Max Pain 79 ｜ Call Wall 83（+0.7%，弱）（OI 3.1k）
量化解读： 存量 Put 重｜ATM IV 48.4%｜历史 Rank 94%（近端代理）｜IV/RV 0.86×（近似）｜净 delta 敞口 正 68,866 股

📅 事件差分（观察，非因果）: 12-04（1D）ATM IV 60.0% vs 12-07 41.4%（差 +18.5pp）——覆盖 ISM 非制造业 PMI、Non Farm Payrolls、失业率、密歇根消费者信心 Consumer Sentiment Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-03/GDX_morning.json