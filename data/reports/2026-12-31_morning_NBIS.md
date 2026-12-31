# 期权晨报 2026-12-31（快照 10:20 ET）

📊 市场环境

SPY $725.20 ｜ QQQ $661.51
VIX 17.55 ↑4.3%（5D +11.9%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 41.7（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-31 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 01-08 90C ΔOI +585（距现价 +3.3%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## NBIS---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
NBIS  昨收 88.20 → 今开 87.93（-0.3%） | 较昨收变动（含盘初走势） ｜ 今日高 89.27 ｜ 低 86.13

Options: P/C成交量 0.44 | OI比 0.55 | ATM IV 100.0% | Skew 0.3pp | Term 0.91 | ExpMove ±9.9%（近端） | Rank 41%
量化视角： IV 中性（Rank 41%）｜期限结构正常（Term 0.91）｜保护溢价薄（Skew 0.3pp）｜存量 Call 偏重（OI比 0.55）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.44×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.55×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 01-08（8D）±9.9% ｜ 01-15（15D）±14.7% ｜ 01-22（22D）±17.6% ｜ 01-29（29D）±22.1%
   ⇒ IV–VIX Spread: +82.4pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -3,856,178 | GEX Change vs 上次快照 2,200,788 | Flip: Primary Flip: 88.61（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 96%（带内） ｜ IV 有效性: VALID 365 / LOW 132 / INVALID 205
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 88.61（全链重定价，覆盖 96%）
最近结构参考: Flip 89（现价低于该位 1.7%）
量化视角： 负 Gamma（386万，无历史分位）｜负 Gamma 缓解（+220万）｜现价位于 Flip 下方 1.68%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 92（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 89（全链重定价，覆盖 96%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 90.0C — Vol 2,005 | 最新价 $0.95 | OI 535→1557 (ΔOI +1022张) | ΔOI/Volume 51.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1022张（+191.0% vs前日OI），连续性待观察（方向未知）
01-08 75.0P — Vol 1,826 | 最新价 $0.77 | OI 917→1716 (ΔOI +799张) | ΔOI/Volume 43.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增799张（+87.1% vs前日OI），连续性待观察（方向未知）
01-15 90.0P — Vol 1,209 | 最新价 $7.22 | OI 3409→4142 (ΔOI +733张) | ΔOI/Volume 60.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增733张（+21.5% vs前日OI），连续性待观察（方向未知）
12-31 86.0P — Vol 1,093 | 最新价 $0.75 | OI 662→1356 (ΔOI +694张) | ΔOI/Volume 63.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增694张（+104.8% vs前日OI），连续性待观察（方向未知）
01-15 100.0C — Vol 1,356 | 最新价 $2.78 | OI 10997→11634 (ΔOI +637张) | ΔOI/Volume 47.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增637张（+5.8% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 3,885 张（Put 2,226 / Call 1,659），跨 3 个期限｜近端保护（2 档，距现价 ≤5%，权利金合计约 $1M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 57.9k / P 31.7k，今日成交量: C 5.6k / P 2.5k，平值价格ATM: C $1.20 / P $0.72 ｜ ATM IV 100.0%，预期波动 ±2.2%，Max Pain 92
Top ΔOI: P 95 -5,212 ｜ C 90 +1,022 ｜ P 86 +694

📆 Forward Expiration Structure

01-08  C +2.6k / P +2.2k ｜ Activity HIGH ｜ 8D
01-15  C +1.4k / P -8.1k ｜ Activity HIGH ｜ 15D
01-22  C +0.7k / P +49 ｜ Activity MEDIUM △ ｜ 22D
01-29  C +0.5k / P +0.3k ｜ Activity HIGH ｜ 29D

📆 01-08 Forward Structure
存量OI: C 24.9k / P 11.9k，今日变化ΔOI: C +2.6k / P +2.2k，平值价格ATM: C $4.45 / P $4.22 ｜ ATM IV 84.5%，净 delta 敞口 10k shares
Top ΔOI: P 75 +799 ｜ C 90 +585 ｜ P 85 +549
仓位参考: Max Pain 92 ｜ Put Wall 80（-8.2%，弱）（OI 2.0k）
量化解读： 存量 Call 重｜ATM IV 84.5%｜历史 Rank 41%（近端代理）｜IV/RV 0.88×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 10,349 股

📆 01-15 Forward Structure
存量OI: C 284.2k / P 223.5k，今日变化ΔOI: C +1.4k / P -8.1k，平值价格ATM: C $6.40 / P $6.39 ｜ ATM IV 89.1%，净 delta 敞口 924k shares
Top ΔOI: P 140 -3,404 ｜ P 150 -2,909 ｜ P 145 -1,941
仓位参考: Max Pain 95 ｜ Call Wall 80（-8.2%，弱）（OI 6.1k） ｜ Put Wall 80（-8.2%，弱）（OI 11.9k）
量化解读： 存量 Call 重｜ATM IV 89.1%｜历史 Rank 41%（近端代理）｜IV/RV 0.93×（近似）｜净 delta 敞口 正 924,344 股

01-22（MEDIUM △）Top ΔOI: 105C +261
01-22（MEDIUM △）仓位参考: Max Pain 95 ｜ Call Wall 90（+3.3%，弱）（OI 0.3k） ｜ Put Wall 80（-8.2%，弱）（OI 0.8k）

📆 01-29 Forward Structure
存量OI: C 6.3k / P 6.0k，今日变化ΔOI: C +0.5k / P +0.3k，平值价格ATM: C $11.50 / P $7.75 ｜ ATM IV 90.8%，净 delta 敞口 4k shares
Top ΔOI: P 80 +91 ｜ C 90 +80
仓位参考: Max Pain 100 ｜ Call Wall 95（+9.0%，弱）（OI 0.3k） ｜ Put Wall 80（-8.2%，弱）（OI 0.9k）
量化解读： 存量两侧均衡｜ATM IV 90.8%｜历史 Rank 41%（近端代理）｜IV/RV 0.94×（近似）｜净 delta 敞口 正 4,162 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 3 ｜ ? 1（? put_buy_confirmation）
验证状态: N=141 ｜ OOS Lift N/A ｜ CI 下界 N/A
历史验证卡（独立Episode）: 命中率 41.1%（95% CI 27.2%-55.0%） ｜ 同标的×月基率 39.3% ｜ 超额 +1.9pp
证据等级: 观察级：与基率不可区分（不可作为信号）
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，未达验证资格（N=141）：regimes=0 < 2；OOS Lift N/A < +5pp；95% CI 下界 N/A 未 > 0；OOS 不可计算（规则冻结后数据不足）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-31/NBIS_morning.json