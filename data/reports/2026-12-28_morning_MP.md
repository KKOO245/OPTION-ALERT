# 期权晨报 2026-12-28（快照 10:21 ET）

📊 市场环境

SPY $737.38 ｜ QQQ $675.97
VIX 16.63 ↑12.2%（5D -4.4%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 51.8（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-28 15:20） ｜ ΔOI 口径：基准重建（中间有数据缺口，ΔOI 不计算）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🔴 **Vol Regime 升档**: LOW → NORMAL（vol_regime_v1）
   ⇒ 波动环境升档仅作环境标签，不判方向、不参与 Gate


## MP---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
MP  昨收 41.56 → 今开 43.00（+3.5%） | 较昨收变动（含盘初走势） ｜ 今日高 43.73 ｜ 低 40.59

Options: P/C成交量 0.37 | OI比 0.39 | ATM IV 113.1% | Skew -5.5pp | Term 0.67 | ExpMove ±8.8%（近端） | Rank 96%
量化视角： IV 历史高位（Rank 96%，期权偏贵）｜期限结构倒挂（Term 0.67，近月 IV 高于远月）｜Put 保护异常便宜（Skew -5.5pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.39）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.37×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.39×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-31（3D）±8.8% ｜ 01-08（11D）±11.9% ｜ 01-15（18D）±14.7% ｜ 01-22（25D）±21.0%
   ⇒ IV–VIX Spread: +96.5pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 9,439,332 | GEX Change vs 上次快照 235,837 | Flip: Primary Flip: 36.21（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 98%（带内） ｜ IV 有效性: VALID 244 / LOW 85 / INVALID 225
结构观察区: Primary Flip 36.21（全链重定价，覆盖 98%）
Put Wall 40（弱结构｜现价高于该位 4.4%） | Call Wall 45（弱结构｜现价低于该位 7.2%）
最近结构参考: Put Wall 40（现价高于该位 4.4%）
量化视角： 正 Gamma（944万，无历史分位）｜正 Gamma 增强（+24万）｜现价位于 Flip 上方 15.26%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 40（Put Wall，弱结构） / 39（MaxPain，仅结算参考）；上方 45（Call Wall，弱结构）。
• Gamma 区域：切换参考 36（全链重定价，覆盖 98%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-31  C N/A / P N/A ｜ Activity N/A ｜ 3D
01-08  C N/A / P N/A ｜ Activity N/A ｜ 11D
01-15  C N/A / P N/A ｜ Activity N/A ｜ 18D
01-22  C N/A / P N/A ｜ Activity N/A ｜ 25D
※ ΔOI 口径：基准重建（中间有数据缺口，ΔOI 不计算） —— 上次可用快照为 2026-12-24，中间缺 1 个交易日；ΔOI 是 2 天累计值而非日环比，不出数

📆 12-31 Forward Structure
存量OI: C 24.2k / P 9.3k，今日变化ΔOI: 不计算（基准重建，见上方口径说明），平值价格ATM: C $1.90 / P $1.77 ｜ ATM IV 113.1%
仓位参考: Max Pain 39 ｜ Call Wall 45（+7.8%，弱）（OI 2.6k） ｜ Put Wall 40（-4.2%，弱）（OI 0.9k）
量化解读： 存量 Call 重｜ATM IV 113.1%｜历史 Rank 96%（近端代理）｜IV/RV 1.52×（近似）｜期限倒挂（近端 IV > 远月）

01-08（Activity LOW）仓位参考: Max Pain 38 ｜ Call Wall 45（+7.8%，弱）（OI 5.3k） ｜ Put Wall 42（+0.6%，弱）（OI 0.3k）

01-15（Activity LOW）仓位参考: Max Pain 40 ｜ Call Wall 40（-4.2%，弱）（OI 10.0k） ｜ Put Wall 40（-4.2%，弱）（OI 9.8k）

01-22（Activity LOW）仓位参考: Max Pain 38 ｜ Call Wall 39（-6.6%，弱）（OI 0.5k） ｜ Put Wall 39（-6.6%）（OI 0.1k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime RANGE | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-28/MP_morning.json