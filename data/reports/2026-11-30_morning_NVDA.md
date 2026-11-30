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
🟡 **近现价集中开仓**: 12-07 145P ΔOI +1,182（距现价 -2.5%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## NVDA

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
NVDA  昨收 150.49 → 今开 147.34（-2.1%） | 较昨收变动（含盘初走势） ｜ 今日高 150.34 ｜ 低 146.88

Options: P/C成交量 0.57 | OI比 0.53 | ATM IV 90.5% | Skew -1.2pp | Term 0.72 | ExpMove ±6.0%（近端） | Rank 94%
量化视角： IV 历史高位（Rank 94%，期权偏贵）｜期限结构倒挂（Term 0.72，近月 IV 高于远月）｜Put 保护异常便宜（Skew -1.2pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.53）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.57×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.53×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-02（2D）±6.0% ｜ 12-04（4D）±8.4% ｜ 12-07（7D）±9.0% ｜ 12-09（9D）±10.4%
   ⇒ IV–VIX Spread: +67.3pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 93,983,604 | GEX Change vs 上次快照 22,763,512 | Flip: Primary Flip: 142.12（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 98%（带内） ｜ IV 有效性: VALID 1395 / LOW 272 / INVALID 809
结构观察区: Primary Flip 142.12（全链重定价，覆盖 98%）
最近结构参考: Flip 142（现价高于该位 4.6%）
量化视角： 正 Gamma（9398万，无历史分位）｜正 Gamma 增强（+2276万）｜现价位于 Flip 上方 4.60%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 150（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 142（全链重定价，覆盖 98%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
11-30 215.0C — Vol 24,567 | 最新价 $0.01 | OI 808→24390 (ΔOI +23582张) | ΔOI/Volume 96.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增23582张（+2918.6% vs前日OI），连续性待观察（方向未知）
11-30 210.0C — Vol 22,711 | 最新价 $0.01 | OI 1423→24036 (ΔOI +22613张) | ΔOI/Volume 99.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增22613张（+1589.1% vs前日OI），连续性待观察（方向未知）
12-04 45.0P — Vol 17,246 | 最新价 $0.01 | OI 71→17310 (ΔOI +17239张) | ΔOI/Volume 100.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增17239张（+24280.3% vs前日OI），连续性待观察（方向未知）
11-30 220.0C — Vol 16,348 | 最新价 $0.01 | OI 1221→17538 (ΔOI +16317张) | ΔOI/Volume 99.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增16317张（+1336.4% vs前日OI），连续性待观察（方向未知）
12-04 160.0C — Vol 30,296 | 最新价 $3.25 | OI 39283→53743 (ΔOI +14460张) | ΔOI/Volume 47.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增14460张（+36.8% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 94,211 张（Put 17,239 / Call 76,972），跨 2 个期限｜远端彩票/名义（1 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 275.7k / P 145.5k，今日成交量: C 251.4k / P 134.6k，平值价格ATM: C $1.25 / P $1.69 ｜ ATM IV 90.5%，预期波动 ±2.0%，Max Pain 150
Top ΔOI: C 215 +23,582 ｜ C 210 +22,613 ｜ C 220 +16,317

📆 Forward Expiration Structure

12-02  C +18.0k / P +16.1k ｜ Activity HIGH ｜ 2D
12-04  C +76.8k / P +76.5k ｜ Activity HIGH ｜ 4D
12-07  C +4.3k / P +4.0k ｜ Activity HIGH ｜ 7D
12-09  C +1.6k / P +1.2k ｜ Activity HIGH ｜ 9D

📆 12-02 Forward Structure
存量OI: C 98.6k / P 49.5k，今日变化ΔOI: C +18.0k / P +16.1k，平值价格ATM: C $4.15 / P $4.82 ｜ ATM IV 95.1%，净 delta 敞口 77k shares
Top ΔOI: C 165 +2,561 ｜ C 167 +2,499
仓位参考: Max Pain 150 ｜ Call Wall 155（+4.3%，弱）（OI 11.1k） ｜ Put Wall 135（-9.2%，弱）（OI 3.6k）
量化解读： 存量 Call 重｜ATM IV 95.1%｜历史 Rank 94%（近端代理）｜IV/RV 0.77×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 76,926 股

📆 12-04 Forward Structure
存量OI: C 461.7k / P 327.2k，今日变化ΔOI: C +76.8k / P +76.5k，平值价格ATM: C $6.10 / P $6.45 ｜ ATM IV 97.0%，净 delta 敞口 1.4M shares
Top ΔOI: C 160 +14,460
仓位参考: Max Pain 150 ｜ Call Wall 160（+7.6%，弱）（OI 53.7k） ｜ Put Wall 160（+7.6%，弱）（OI 10.6k）
量化解读： 存量 Call 重｜ATM IV 97.0%｜历史 Rank 94%（近端代理）｜IV/RV 0.79×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 1,361,389 股

📆 12-07 Forward Structure
存量OI: C 26.6k / P 12.7k，今日变化ΔOI: C +4.3k / P +4.0k，平值价格ATM: C $6.50 / P $6.89 ｜ ATM IV 81.4%，净 delta 敞口 -28k shares
Top ΔOI: P 145 +1,182 ｜ C 165 +463
仓位参考: Max Pain 150 ｜ Call Wall 160（+7.6%，弱）（OI 2.6k） ｜ Put Wall 145（-2.5%，弱）（OI 1.4k）
量化解读： 存量 Call 重｜ATM IV 81.4%｜历史 Rank 94%（近端代理）｜IV/RV 0.66×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 27,818 股

📆 12-09 Forward Structure
存量OI: C 7.5k / P 5.7k，今日变化ΔOI: C +1.6k / P +1.2k，平值价格ATM: C $7.49 / P $8.00 ｜ ATM IV 79.1%，净 delta 敞口 665 shares
仓位参考: Max Pain 152 ｜ Call Wall 155（+4.3%）（OI 1.6k） ｜ Put Wall 142（-4.5%，弱）（OI 1.1k）
量化解读： 存量 Call 重｜ATM IV 79.1%｜历史 Rank 94%（近端代理）｜IV/RV 0.64×（近似）｜净 delta 敞口 正 665 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime DOWN | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-11-30/NVDA_morning.json