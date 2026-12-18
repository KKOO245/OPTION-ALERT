# 期权晚报 2026-12-18（快照 16:41 ET）

📊 市场环境

SPY $727.39 ｜ QQQ $677.90
VIX 17.39 ↓14.7%（5D -25.2%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 40.4（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-18 21:40） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-21 40C ΔOI +2,152（距现价 +3.9%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）

📌 周末待办：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull
• 数据归档：明天（周六）10:30 自动运行，请保持电脑开机；若未自动运行，手动执行：D:\git\python\python.exe C:\Users\Kody\Documents\Codex\2026-08-17\xian\work\OPTION-ALERT\scripts\archive_eod.py


## SLV---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SLV: 今开 38.11 → 收盘 38.51（+1.0%） ｜ 今日高 38.87 ｜ 低 38.05 ｜ 昨收 39.29 → 收盘 38.51（-2.0%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-25，窗口结束前不做对错判定）

Options: P/C成交量 0.46 | OI比 0.34 | ATM IV 66.8% | Skew -68.5pp | Term 0.67 | ExpMove ±2.2%（近端） | Rank 93%
量化视角： IV 历史高位（Rank 93%，期权偏贵）｜期限结构倒挂（Term 0.67，近月 IV 高于远月）｜Put 保护异常便宜（Skew -68.5pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.34）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.46×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.34×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-21（3D）±2.2% ｜ 12-23（5D）±3.7% ｜ 12-24（6D）±4.2% ｜ 12-28（10D）±4.8%
   ⇒ IV–VIX Spread: +49.4pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 39,101,906 | GEX Change vs 上次快照 -20,136,385 | Flip: Primary Flip: 36.50（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 85%（带内） ｜ IV 有效性: VALID 806 / LOW 255 / INVALID 793
结构观察区: Primary Flip 36.50（全链重定价，覆盖 85%）
Put Wall 35（弱结构｜现价高于该位 10.0%）
最近结构参考: Flip 37（现价高于该位 5.5%）
量化视角： 正 Gamma（3910万，无历史分位）｜正 Gamma 减弱（2014万）｜现价位于 Flip 上方 5.50%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 35（Put Wall，弱结构）；上方 40（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 37（全链重定价，覆盖 85%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 43.0C — Vol 18,272 | 最新价 $0.83 | OI 21764→26357 (ΔOI +4593张) | ΔOI/Volume 25.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4593张（+21.1% vs前日OI），连续性待观察（方向未知）
12-31 44.5C — Vol 24 | 最新价 $0.18 | OI 5879→8240 (ΔOI +2361张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2361张（+40.2% vs前日OI），连续性待观察（方向未知）
01-22 35.0P — Vol 289 | 最新价 $0.72 | OI 180→2314 (ΔOI +2134张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2134张（+1185.6% vs前日OI），连续性待观察（方向未知）
12-21 40.0C — Vol 3,500 | 最新价 $0.40 | OI 1211→2714 (ΔOI +1503张) | ΔOI/Volume 42.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1503张（+124.1% vs前日OI），连续性待观察（方向未知）
12-24 44.0C — Vol 69 | 最新价 $0.07 | OI 6333→7821 (ΔOI +1488张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1488张（+23.5% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 12,079 张（Put 2,134 / Call 9,945），跨 5 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-21  C +3.6k / P +1.0k ｜ Activity HIGH ｜ 3D
12-23  C +1.0k / P +2.4k ｜ Activity HIGH ｜ 5D
12-24  C +3.2k / P +1.8k ｜ Activity HIGH ｜ 6D
12-28  C +0.6k / P +0.3k ｜ Activity HIGH ｜ 10D

📆 12-21 Forward Structure
存量OI: C 16.4k / P 7.9k，今日变化ΔOI: C +3.6k / P +1.0k，平值价格ATM: C $0.44 / P $0.42 ｜ ATM IV 31.6%，净 delta 敞口 8k shares
Top ΔOI: C 40 +2,152 ｜ C 41 +433 ｜ P 35 +389
仓位参考: Max Pain 40 ｜ Call Wall 40（+3.9%）（OI 4.9k） ｜ Put Wall 35.5（-7.8%，弱）（OI 1.6k）
量化解读： 存量 Call 重｜ATM IV 31.6%｜历史 Rank 93%（近端代理）｜IV/RV 0.68×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 7,834 股

📆 12-23 Forward Structure
存量OI: C 5.9k / P 4.9k，今日变化ΔOI: C +1.0k / P +2.4k，平值价格ATM: C $0.73 / P $0.71 ｜ ATM IV 42.5%，净 delta 敞口 -27k shares
Top ΔOI: P 36 +734 ｜ P 39 +382
仓位参考: Max Pain 39 ｜ Call Wall 40（+3.9%）（OI 2.5k） ｜ Put Wall 36.5（-5.2%，弱）（OI 1.0k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 42.5%｜历史 Rank 93%（近端代理）｜IV/RV 0.92×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 27,222 股

📆 12-24 Forward Structure
存量OI: C 46.6k / P 23.3k，今日变化ΔOI: C +3.2k / P +1.8k，平值价格ATM: C $0.82 / P $0.79 ｜ ATM IV 41.9%，净 delta 敞口 -30k shares
Top ΔOI: C 40 +1,021 ｜ P 39 +713
仓位参考: Max Pain 40 ｜ Call Wall 42（+9.1%，弱）（OI 3.9k） ｜ Put Wall 35（-9.1%）（OI 7.9k）
量化解读： 存量 Call 重｜ATM IV 41.9%｜历史 Rank 93%（近端代理）｜IV/RV 0.91×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 30,239 股

📆 12-28 Forward Structure
存量OI: C 2.0k / P 1.3k，今日变化ΔOI: C +0.6k / P +0.3k，平值价格ATM: C $0.95 / P $0.90 ｜ ATM IV 37.3%，净 delta 敞口 10k shares
Top ΔOI: C 41 +287 ｜ P 37 +65
仓位参考: Max Pain 38 ｜ Call Wall 41（+6.5%）（OI 0.5k） ｜ Put Wall 38（-1.3%）（OI 0.3k）
量化解读： 存量 Call 重｜ATM IV 37.3%｜历史 Rank 93%（近端代理）｜IV/RV 0.80×（近似）｜净 delta 敞口 正 9,910 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-18/SLV_evening.json