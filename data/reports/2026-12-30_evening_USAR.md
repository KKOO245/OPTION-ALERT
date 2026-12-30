# 期权晚报 2026-12-30（快照 18:03 ET）

📊 市场环境

SPY $729.61 ｜ QQQ $669.63
VIX 16.82 ↑8.2%（5D -3.0%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 44.4（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-30 23:03） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 01-15 6P ΔOI +1,035（距现价 -2.0%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## USAR---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
USAR: 今开 7.17 → 收盘 6.63（-7.5%） ｜ 今日高 7.23 ｜ 低 6.51 ｜ 昨收 7.24 → 收盘 6.63（-8.4%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2027-01-06，窗口结束前不做对错判定）

Options: P/C成交量 0.33 | OI比 0.36 | ATM IV 141.4% | Skew -12.8pp | Term 0.74 | ExpMove ±6.3%（近端） | Rank 78%
量化视角： IV 历史高位（Rank 78%，期权偏贵）｜期限结构倒挂（Term 0.74，近月 IV 高于远月）｜Put 保护异常便宜（Skew -12.8pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.36）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.33×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.36×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-31（1D）±6.3% ｜ 01-08（9D）±14.6% ｜ 01-15（16D）±19.2% ｜ 01-22（23D）±21.4%
   ⇒ IV–VIX Spread: +124.6pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 20,506,763 | GEX Change vs 上次快照 -2,288,732 | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 191 / LOW 79 / INVALID 80
结构观察区: NO_CROSS
量化视角： 正 Gamma（2051万，无历史分位）｜正 Gamma 减弱（229万）｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 6（MaxPain，仅结算参考）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 10.0C — Vol 13,233 | 最新价 $0.18 | OI 22973→32475 (ΔOI +9502张) | ΔOI/Volume 71.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9502张（+41.4% vs前日OI），连续性待观察（方向未知）
12-31 7.5C — Vol 26,927 | 最新价 $0.26 | OI 2741→7984 (ΔOI +5243张) | ΔOI/Volume 19.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5243张（+191.3% vs前日OI），连续性待观察（方向未知）
01-15 8.0C — Vol 7,154 | 最新价 $0.51 | OI 48671→51410 (ΔOI +2739张) | ΔOI/Volume 38.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2739张（+5.6% vs前日OI），连续性待观察（方向未知）
12-31 6.0P — Vol 3,287 | 最新价 $0.02 | OI 2452→4843 (ΔOI +2391张) | ΔOI/Volume 72.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2391张（+97.5% vs前日OI），连续性待观察（方向未知）
12-31 8.5C — Vol 3,586 | 最新价 $0.08 | OI 694→3006 (ΔOI +2312张) | ΔOI/Volume 64.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2312张（+333.1% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 22,187 张（Put 2,391 / Call 19,796），跨 2 个期限｜彩票/名义 1 档（价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-31  C +8.5k / P +5.4k ｜ Activity HIGH ｜ 1D
01-08  C +6.3k / P +1.6k ｜ Activity HIGH ｜ 9D
01-15  C +4.1k / P +2.0k ｜ Activity HIGH ｜ 16D
01-22  C +0.2k / P +0.6k ｜ Activity HIGH ｜ 23D

📆 12-31 Forward Structure
存量OI: C 62.9k / P 22.7k，今日变化ΔOI: C +8.5k / P +5.4k，平值价格ATM: C $0.26 / P $0.16 ｜ ATM IV 141.4%，净 delta 敞口 -518k shares
Top ΔOI: P 7 +4,059
仓位参考: Max Pain 6 ｜ Call Wall 7（+5.6%）（OI 16.7k） ｜ Put Wall 7（+5.6%，弱）（OI 5.7k）
量化解读： 存量 Call 重｜ATM IV 141.4%｜历史 Rank 78%（近端代理）｜IV/RV 1.25×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 517,629 股

📆 01-08 Forward Structure
存量OI: C 37.4k / P 7.4k，今日变化ΔOI: C +6.3k / P +1.6k，平值价格ATM: C $0.53 / P $0.44 ｜ ATM IV 116.3%，净 delta 敞口 64k shares
仓位参考: Max Pain 6 ｜ Call Wall 7（+5.6%，弱）（OI 4.8k） ｜ Put Wall 6（-9.5%，弱）（OI 1.5k）
量化解读： 存量 Call 重｜ATM IV 116.3%｜历史 Rank 78%（近端代理）｜IV/RV 1.02×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 63,544 股

📆 01-15 Forward Structure
存量OI: C 270.6k / P 122.4k，今日变化ΔOI: C +4.1k / P +2.0k，平值价格ATM: C $0.69 / P $0.58 ｜ ATM IV 112.3%，净 delta 敞口 -54k shares
Top ΔOI: P 6 +1,035
仓位参考: Max Pain 8
量化解读： 存量 Call 重｜ATM IV 112.3%｜历史 Rank 78%（近端代理）｜IV/RV 0.99×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 53,611 股

📆 01-22 Forward Structure
存量OI: C 10.2k / P 2.8k，今日变化ΔOI: C +0.2k / P +0.6k，平值价格ATM: C $0.82 / P $0.60 ｜ ATM IV 105.7%，净 delta 敞口 -33k shares
仓位参考: Max Pain 6 ｜ Call Wall 7（+5.6%，弱）（OI 1.4k） ｜ Put Wall 6.5（-2.0%，弱）（OI 0.3k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 105.7%｜历史 Rank 78%（近端代理）｜IV/RV 0.93×（近似）｜净 delta 敞口 负 33,001 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime DOWN | Location ? | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=135 ｜ OOS Lift N/A ｜ CI 下界 N/A
历史验证卡（独立Episode）: 命中率 31.1%（95% CI 22.1%-40.1%） ｜ 同标的×月基率 23.4% ｜ 超额 +7.7pp
证据等级: 观察级：与基率不可区分（不可作为信号）
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，未达验证资格（N=135）：regimes=0 < 2；OOS Lift N/A < +5pp；95% CI 下界 N/A 未 > 0；OOS 不可计算（规则冻结后数据不足）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-30/USAR_evening.json