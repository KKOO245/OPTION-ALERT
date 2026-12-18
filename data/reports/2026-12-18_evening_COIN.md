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
🔴 **Gamma Regime 切换**: NEGATIVE → POSITIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）
🟡 **近现价集中开仓**: 12-24 95C ΔOI +5,401（距现价 +1.4%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **Flip 状态**: CONDITIONAL（Candidates: 86.5）｜ Primary: N/A
   ⇒ Top-3 近似 + 有效覆盖待盘点，Gamma 层不作方向/强度解读

📌 周末待办：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull
• 数据归档：明天（周六）10:30 自动运行，请保持电脑开机；若未自动运行，手动执行：D:\git\python\python.exe C:\Users\Kody\Documents\Codex\2026-08-17\xian\work\OPTION-ALERT\scripts\archive_eod.py


## COIN---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
COIN: 今开 89.86 → 收盘 93.67（+4.2%） ｜ 今日高 93.79 ｜ 低 89.82 ｜ 昨收 92.87 → 收盘 93.67（+0.9%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-25，窗口结束前不做对错判定）

Options: P/C成交量 1.33 | OI比 0.34 | ATM IV 99.3% | Skew -17.1pp | Term 0.75 | ExpMove ±6.8%（近端） | Rank 86%
量化视角： IV 历史高位（Rank 86%，期权偏贵）｜期限结构倒挂（Term 0.75，近月 IV 高于远月）｜Put 保护异常便宜（Skew -17.1pp，Put IV < Call IV）｜⚠️ 重点观察：存量 Call 重（OI比 0.34）+ 当日成交偏 Put（P/C量 1.33）——结构背离，买/卖方向不可观测——观察点，非方向信号
   ⇒ Put/Call Volume: 1.33×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 0.34×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-24（6D）±6.8% ｜ 12-31（13D）±11.0% ｜ 01-08（21D）±14.0% ｜ 01-15（28D）±16.9%
   ⇒ IV–VIX Spread: +81.9pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 11,164,826 | GEX Change vs 上次快照 2,564,308 | Flip: Candidates 86.51 ｜ Primary: N/A（CONDITIONAL）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 78%（带内） ｜ IV 有效性: VALID 324 / LOW 217 / INVALID 519
结构观察区: ≈87（全链重定价，覆盖 78%，CONDITIONAL）
最近结构参考: Flip 87（现价高于该位 8.3%）
量化视角： 正 Gamma（1116万，无历史分位）｜正 Gamma 增强（+256万）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 99（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 87（全链重定价，覆盖 78%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-24 88.0C — Vol 102 | 最新价 $6.45 | OI 7→4156 (ΔOI +4149张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4149张（+59271.4% vs前日OI），连续性待观察（方向未知）
12-24 92.0C — Vol 359 | 最新价 $4.43 | OI 29→4100 (ΔOI +4071张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4071张（+14037.9% vs前日OI），连续性待观察（方向未知）
01-22 70.0P — Vol 27 | 最新价 $1.65 | OI 379→2228 (ΔOI +1849张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1849张（+487.9% vs前日OI），连续性待观察（方向未知）
12-24 80.0P — Vol 654 | 最新价 $0.50 | OI 977→2681 (ΔOI +1704张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1704张（+174.4% vs前日OI），连续性待观察（方向未知）
01-15 135.0C — Vol 1,142 | 最新价 $0.52 | OI 3020→4489 (ΔOI +1469张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1469张（+48.6% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 13,242 张（Put 3,553 / Call 9,689），跨 3 个期限｜有实质成本保护 1 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +21.0k / P +4.7k ｜ Activity HIGH ｜ 6D
12-31  C +3.6k / P +0.2k ｜ Activity HIGH ｜ 13D
01-08  C +0.3k / P +0.5k ｜ Activity MEDIUM △ ｜ 21D
01-15  C +2.0k / P -0.5k ｜ Activity HIGH ｜ 28D

📆 12-24 Forward Structure
存量OI: C 44.9k / P 22.8k，今日变化ΔOI: C +21.0k / P +4.7k，平值价格ATM: C $3.35 / P $3.03 ｜ ATM IV 65.4%，净 delta 敞口 670k shares
Top ΔOI: C 95 +5,401 ｜ C 99 +5,095 ｜ C 93 +2,109
仓位参考: Max Pain 90 ｜ Call Wall 95（+1.4%，弱）（OI 6.1k） ｜ Put Wall 90（-3.9%，弱）（OI 2.2k）
量化解读： 存量 Call 重｜ATM IV 65.4%｜历史 Rank 86%（近端代理）｜IV/RV 0.87×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 670,036 股

📆 12-31 Forward Structure
存量OI: C 14.6k / P 9.9k，今日变化ΔOI: C +3.6k / P +0.2k，平值价格ATM: C $5.30 / P $5.00 ｜ ATM IV 68.9%，净 delta 敞口 143k shares
Top ΔOI: C 92 +2,198
仓位参考: Max Pain 93 ｜ Call Wall 92（-1.8%，弱）（OI 2.3k） ｜ Put Wall 100（+6.8%，弱）（OI 1.1k）
量化解读： 存量 Call 重｜ATM IV 68.9%｜历史 Rank 86%（近端代理）｜IV/RV 0.92×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 143,412 股

01-08（MEDIUM △）Top ΔOI: 95C +101
01-08（MEDIUM △）仓位参考: Max Pain 95 ｜ Call Wall 95（+1.4%）（OI 1.4k） ｜ Put Wall 90（-3.9%，弱）（OI 0.5k）

📆 01-15 Forward Structure
存量OI: C 179.5k / P 77.6k，今日变化ΔOI: C +2.0k / P -0.5k，平值价格ATM: C $7.20 / P $8.58 ｜ ATM IV 74.8%，净 delta 敞口 78k shares
仓位参考: Max Pain 120 ｜ Call Wall 100（+6.8%，弱）（OI 3.3k） ｜ Put Wall 85（-9.3%，弱）（OI 4.7k）
量化解读： 存量 Call 重｜ATM IV 74.8%｜历史 Rank 86%（近端代理）｜IV/RV 0.99×（近似）｜净 delta 敞口 正 78,357 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-18/COIN_evening.json