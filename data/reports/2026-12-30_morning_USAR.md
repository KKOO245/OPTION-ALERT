# 期权晨报 2026-12-30（快照 10:20 ET）

📊 市场环境

SPY $736.03 ｜ QQQ $672.91
VIX 15.56 ↑0.1%（5D -10.3%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 50.9（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-30 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-31 7P ΔOI +4,059（距现价 +4.2%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## USAR---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
USAR  昨收 7.24 → 今开 7.17（-1.0%） | 较昨收变动（含盘初走势） ｜ 今日高 7.23 ｜ 低 6.51

Options: P/C成交量 0.29 | OI比 0.36 | ATM IV 155.4% | Skew -11.9pp | Term 0.76 | ExpMove ±7.4%（近端） | Rank 87%
量化视角： IV 历史高位（Rank 87%，期权偏贵）｜期限结构倒挂（Term 0.76，近月 IV 高于远月）｜Put 保护异常便宜（Skew -11.9pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.36）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.29×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.36×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-31（1D）±7.4% ｜ 01-08（9D）±14.7% ｜ 01-15（16D）±18.4% ｜ 01-22（23D）±23.8%
   ⇒ IV–VIX Spread: +139.9pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 22,795,495 | GEX Change vs 上次快照 -239,383 | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 192 / LOW 66 / INVALID 92
结构观察区: NO_CROSS
量化视角： 正 Gamma（2280万，无历史分位）｜正 Gamma 减弱（24万）｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 6（MaxPain，仅结算参考）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 8.0C — Vol 27,160 | 最新价 $0.13 | OI 5453→10436 (ΔOI +4983张) | ΔOI/Volume 18.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4983张（+91.4% vs前日OI），连续性待观察（方向未知）
12-31 7.0P — Vol 9,445 | 最新价 $0.26 | OI 1680→5739 (ΔOI +4059张) | ΔOI/Volume 43.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4059张（+241.6% vs前日OI），连续性待观察（方向未知）
12-31 7.5C — Vol 26,927 | 最新价 $0.26 | OI 7984→10632 (ΔOI +2648张) | ΔOI/Volume 9.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2648张（+33.2% vs前日OI），连续性待观察（方向未知）
01-29 7.0C — Vol 3,487 | 最新价 $1.11 | OI 672→3036 (ΔOI +2364张) | ΔOI/Volume 67.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2364张（+351.8% vs前日OI），连续性待观察（方向未知）
01-08 7.5C — Vol 5,501 | 最新价 $0.53 | OI 1279→3496 (ΔOI +2217张) | ΔOI/Volume 40.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2217张（+173.3% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 16,271 张（Put 4,059 / Call 12,212），跨 3 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-31  C +8.5k / P +5.4k ｜ Activity HIGH ｜ 1D
01-08  C +6.3k / P +1.6k ｜ Activity HIGH ｜ 9D
01-15  C +4.1k / P +2.0k ｜ Activity MEDIUM △ ｜ 16D
01-22  C +0.2k / P +0.6k ｜ Activity HIGH ｜ 23D

📆 12-31 Forward Structure
存量OI: C 62.9k / P 22.7k，今日变化ΔOI: C +8.5k / P +5.4k，平值价格ATM: C $0.34 / P $0.16 ｜ ATM IV 155.4%，净 delta 敞口 -445k shares
Top ΔOI: P 7 +4,059
仓位参考: Max Pain 6 ｜ Call Wall 7（+4.2%）（OI 16.7k） ｜ Put Wall 7（+4.2%，弱）（OI 5.7k）
量化解读： 存量 Call 重｜ATM IV 155.4%｜历史 Rank 87%（近端代理）｜IV/RV 1.37×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 445,234 股

📆 01-08 Forward Structure
存量OI: C 37.4k / P 7.4k，今日变化ΔOI: C +6.3k / P +1.6k，平值价格ATM: C $0.61 / P $0.38 ｜ ATM IV 118.0%，净 delta 敞口 77k shares
Top ΔOI: C 7 +2,217
仓位参考: Max Pain 6 ｜ Call Wall 7（+4.2%，弱）（OI 4.8k） ｜ Put Wall 6.5（-3.3%，弱）（OI 0.9k）
量化解读： 存量 Call 重｜ATM IV 118.0%｜历史 Rank 87%（近端代理）｜IV/RV 1.04×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 77,174 股

01-15（MEDIUM △）Top ΔOI: 6P +1,035
01-15（MEDIUM △）仓位参考: Max Pain 8

📆 01-22 Forward Structure
存量OI: C 10.2k / P 2.8k，今日变化ΔOI: C +0.2k / P +0.6k，平值价格ATM: C $1.00 / P $0.60 ｜ ATM IV 110.0%，净 delta 敞口 -31k shares
仓位参考: Max Pain 6 ｜ Call Wall 7（+4.2%，弱）（OI 1.4k） ｜ Put Wall 6.5（-3.3%，弱）（OI 0.3k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 110.0%｜历史 Rank 87%（近端代理）｜IV/RV 0.97×（近似）｜净 delta 敞口 负 31,498 股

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

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-30/USAR_morning.json