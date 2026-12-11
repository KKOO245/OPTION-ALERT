# 期权晚报 2026-12-11（快照 16:40 ET）

📊 市场环境

SPY $705.29 ｜ QQQ $640.57
VIX 23.25 ↓11.4%（5D +7.3%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 24.5（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-11 21:40） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-31 100P ΔOI -961（距现价 +2.5%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-31 75P ΔOI -8,961 占该期限总 OI 54.0%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）
🔵 **Flip 状态**: CONDITIONAL（Candidates: 91.5）｜ Primary: N/A
   ⇒ Top-3 近似 + 有效覆盖待盘点，Gamma 层不作方向/强度解读

📌 周末待办：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull


## COIN---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
COIN: 今开 99.55 → 收盘 97.53（-2.0%） ｜ 今日高 100.42 ｜ 低 97.05 ｜ 昨收 100.59 → 收盘 97.53（-3.0%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-18，窗口结束前不做对错判定）

Options: P/C成交量 0.46 | OI比 0.81 | ATM IV 107.2% | Skew -16.6pp | Term 0.72 | ExpMove ±9.2%（近端） | Rank 90%
量化视角： IV 历史高位（Rank 90%，期权偏贵）｜期限结构倒挂（Term 0.72，近月 IV 高于远月）｜Put 保护异常便宜（Skew -16.6pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.81）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.46×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.81×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-18（7D）±9.2% ｜ 12-24（13D）±12.4% ｜ 12-31（20D）±14.0% ｜ 01-08（28D）±17.2%
   ⇒ IV–VIX Spread: +83.9pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 10,399,205 | GEX Change vs 上次快照 -821,487 | Flip: Candidates 91.52 ｜ Primary: N/A（CONDITIONAL）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 77%（带内） ｜ IV 有效性: VALID 331 / LOW 251 / INVALID 504
结构观察区: ≈92（全链重定价，覆盖 77%，CONDITIONAL）
最近结构参考: Flip 92（现价高于该位 6.6%）
量化视角： 正 Gamma（1040万，无历史分位）｜正 Gamma 减弱（82万）｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 97（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 92（全链重定价，覆盖 77%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-24 55.0P — Vol 561 | 最新价 $0.14 | OI 701→1774 (ΔOI +1073张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1073张（+153.1% vs前日OI），连续性待观察（方向未知）
01-08 55.0P — Vol 651 | 最新价 $0.26 | OI 448→1504 (ΔOI +1056张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1056张（+235.7% vs前日OI），连续性待观察（方向未知）
量化视角： 2 个事件合计 ΔOI ≈ 2,129 张（Put 2,129 / Call 0），跨 2 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-18  C +7.7k / P +1.2k ｜ Activity HIGH ｜ 7D
12-24  C +0.3k / P +0.3k ｜ Activity MEDIUM △ ｜ 13D
12-31  C +0.3k / P -9.0k ｜ Activity HIGH ｜ 20D
01-08  C +0.1k / P +0.2k ｜ Activity MEDIUM △ ｜ 28D

📆 12-18 Forward Structure
存量OI: C 153.5k / P 68.1k，今日变化ΔOI: C +7.7k / P +1.2k，平值价格ATM: C $4.35 / P $4.62 ｜ ATM IV 82.4%，净 delta 敞口 500k shares
Top ΔOI: C 107 +3,716 ｜ C 103 +3,322 ｜ P 140 -2,792
仓位参考: Max Pain 110 ｜ Call Wall 107（+9.7%，弱）（OI 4.6k） ｜ Put Wall 90（-7.7%，弱）（OI 3.4k）
量化解读： 存量 Call 重｜ATM IV 82.4%｜历史 Rank 90%（近端代理）｜IV/RV 1.01×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 500,125 股

12-24（MEDIUM △）仓位参考: Max Pain 104 ｜ Call Wall 105（+7.7%，弱）（OI 0.7k） ｜ Put Wall 90（-7.7%，弱）（OI 1.1k）

📆 12-31 Forward Structure
存量OI: C 7.6k / P 9.0k，今日变化ΔOI: C +0.3k / P -9.0k，平值价格ATM: C $6.10 / P $7.53 ｜ ATM IV 77.9%，净 delta 敞口 120k shares
Top ΔOI: P 75 -8,961 ｜ P 100 -961
仓位参考: Max Pain 105 ｜ Call Wall 95（-2.6%，弱）（OI 0.5k） ｜ Put Wall 100（+2.5%，弱）（OI 1.0k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 77.9%｜历史 Rank 90%（近端代理）｜IV/RV 0.95×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 120,482 股

01-08（MEDIUM △）Top ΔOI: 90P +54
01-08（MEDIUM △）仓位参考: Max Pain 95 ｜ Call Wall 95（-2.6%）（OI 1.2k） ｜ Put Wall 90（-7.7%，弱）（OI 0.4k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime DOWN | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-11/COIN_evening.json