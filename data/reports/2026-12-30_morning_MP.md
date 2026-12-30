# 期权晨报 2026-12-30（快照 10:20 ET）

📊 市场环境

SPY $736.03 ｜ QQQ $673.00
VIX 15.56 ↑0.1%（5D -10.3%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 50.9（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-30 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览: 今日无重点项（机械检查 highlight_v1）


## MP---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
MP  昨收 42.77 → 今开 42.40（-0.9%） | 较昨收变动（含盘初走势） ｜ 今日高 42.79 ｜ 低 41.44

Options: P/C成交量 0.73 | OI比 0.47 | ATM IV 89.0% | Skew 1.6pp | Term 0.84 | ExpMove ±4.0%（近端） | Rank 84%
量化视角： IV 历史高位（Rank 84%，期权偏贵）｜期限结构倒挂（Term 0.84，近月 IV 高于远月）｜保护溢价薄（Skew 1.6pp）｜存量 Call 偏重（OI比 0.47）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.73×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.47×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-31（1D）±4.0% ｜ 01-08（9D）±10.3% ｜ 01-15（16D）±13.6% ｜ 01-22（23D）±14.2%
   ⇒ IV–VIX Spread: +73.4pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 11,698,641 | GEX Change vs 上次快照 -1,753,902 | Flip: Primary Flip: 37.89（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 98%（带内） ｜ IV 有效性: VALID 310 / LOW 104 / INVALID 140
结构观察区: Primary Flip 37.89（全链重定价，覆盖 98%）
Put Wall 40（弱结构｜现价高于该位 5.3%） | Call Wall 45（弱结构｜现价低于该位 6.4%）
最近结构参考: Put Wall 40（现价高于该位 5.3%）
量化视角： 正 Gamma（1170万，无历史分位）｜正 Gamma 减弱（175万）｜现价位于 Flip 上方 11.13%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 40（Put Wall，弱结构） / 40（MaxPain，仅结算参考）；上方 45（Call Wall，弱结构）。
• Gamma 区域：切换参考 38（全链重定价，覆盖 98%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 45.0C — Vol 3,143 | 最新价 $2.09 | OI 10316→11280 (ΔOI +964张) | ΔOI/Volume 30.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增964张（+9.3% vs前日OI），连续性待观察（方向未知）
01-15 47.0C — Vol 1,429 | 最新价 $1.41 | OI 2485→3269 (ΔOI +784张) | ΔOI/Volume 54.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增784张（+31.6% vs前日OI），连续性待观察（方向未知）
01-22 50.0C — Vol 606 | 最新价 $1.18 | OI 364→802 (ΔOI +438张) | ΔOI/Volume 72.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增438张（+120.3% vs前日OI），连续性待观察（方向未知）
12-31 42.0P — Vol 754 | 最新价 $0.87 | OI 535→966 (ΔOI +431张) | ΔOI/Volume 57.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增431张（+80.6% vs前日OI），连续性待观察（方向未知）
01-15 50.0C — Vol 1,843 | 最新价 $0.83 | OI 10762→11181 (ΔOI +419张) | ΔOI/Volume 22.7% | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增419张（+3.9% vs前日OI），值得跟踪（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 3,036 张（Put 431 / Call 2,605），跨 3 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-31  C +1.1k / P +1.0k ｜ Activity HIGH ｜ 1D
01-08  C +1.3k / P +0.9k ｜ Activity HIGH ｜ 9D
01-15  C +2.3k / P +1.0k ｜ Activity MEDIUM △ ｜ 16D
01-22  C +0.5k / P +59 ｜ Activity MEDIUM △ ｜ 23D

📆 12-31 Forward Structure
存量OI: C 28.3k / P 13.2k，今日变化ΔOI: C +1.1k / P +1.0k，平值价格ATM: C $0.94 / P $0.76 ｜ ATM IV 89.0%，净 delta 敞口 -48k shares
Top ΔOI: P 42 +431 ｜ C 39 -419 ｜ C 40 +417
仓位参考: Max Pain 40 ｜ Call Wall 45（+6.9%，弱）（OI 3.3k） ｜ Put Wall 40（-5.0%，弱）（OI 1.7k）
量化解读： 存量 Call 重｜ATM IV 89.0%｜历史 Rank 84%（近端代理）｜IV/RV 1.27×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 47,664 股

📆 01-08 Forward Structure
存量OI: C 18.1k / P 4.5k，今日变化ΔOI: C +1.3k / P +0.9k，平值价格ATM: C $2.20 / P $2.14 ｜ ATM IV 76.4%，净 delta 敞口 21k shares
Top ΔOI: P 38 +291 ｜ C 43 +286 ｜ P 41 +262
仓位参考: Max Pain 39 ｜ Call Wall 45（+6.9%，弱）（OI 5.5k） ｜ Put Wall 38.5（-8.6%，弱）（OI 0.4k）
量化解读： 存量 Call 重｜ATM IV 76.4%｜历史 Rank 84%（近端代理）｜IV/RV 1.09×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 20,859 股

01-15（MEDIUM △）Top ΔOI: 45C +964 ｜ 47C +784
01-15（MEDIUM △）仓位参考: Max Pain 40 ｜ Call Wall 45（+6.9%，弱）（OI 11.3k） ｜ Put Wall 40（-5.0%，弱）（OI 9.8k）

01-22（MEDIUM △）Top ΔOI: 38P +43
01-22（MEDIUM △）仓位参考: Max Pain 39 ｜ Call Wall 39（-7.4%，弱）（OI 0.5k） ｜ Put Wall 39（-7.4%）（OI 0.1k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime RANGE | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=135 ｜ OOS Lift N/A ｜ CI 下界 N/A
历史验证卡（独立Episode）: 命中率 31.1%（95% CI 22.1%-40.1%） ｜ 同标的×月基率 23.4% ｜ 超额 +7.7pp
证据等级: 观察级：与基率不可区分（不可作为信号）
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，未达验证资格（N=135）：regimes=0 < 2；OOS Lift N/A < +5pp；95% CI 下界 N/A 未 > 0；OOS 不可计算（规则冻结后数据不足）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-30/MP_morning.json