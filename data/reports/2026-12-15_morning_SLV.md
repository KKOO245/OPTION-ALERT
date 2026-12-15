# 期权晨报 2026-12-15（快照 10:20 ET）

📊 市场环境

SPY $696.47 ｜ QQQ $631.96
VIX 24.63 ↑0.1%（5D +12.8%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 22.8（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-15 15:20） ｜ ΔOI 口径：基准重建（中间有数据缺口，ΔOI 不计算）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周二 12-15 08:30　【高】PPI 生产者物价 MoM　预测 -0.2 ｜ 实际 -0.1 ｜ 前值 0.1　✅ 今日已公布
- 周三 12-16 08:30　【高】零售销售 MoM　预测 0 ｜ 实际 待公布 ｜ 前值 0.2
- 周四 12-17 08:30　【高】新屋开工　预测 1.253 ｜ 实际 待公布 ｜ 前值 1.309
- 周四 12-17 08:30　【高】建筑许可 Prel　预测 1.315 ｜ 实际 待公布 ｜ 前值 1.295

🔍 重点速览: 今日无重点项（机械检查 highlight_v1）


## SLV---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SLV  昨收 37.75 → 今开 38.36（+1.6%） | 较昨收变动（含盘初走势） ｜ 今日高 39.08 ｜ 低 38.30

Options: P/C成交量 0.90 | OI比 0.65 | ATM IV 57.0% | Skew 1.9pp | Term 0.87 | ExpMove ±2.7%（近端） | Rank 87%
量化视角： IV 历史高位（Rank 87%，期权偏贵）｜期限结构倒挂（Term 0.87，近月 IV 高于远月）｜保护溢价薄（Skew 1.9pp）｜存量 Call 偏重（OI比 0.65）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.90×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.65×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-16（1D）±2.7% ｜ 12-18（3D）±4.5% ｜ 12-21（6D）±5.5% ｜ 12-23（8D）±6.1%
   ⇒ IV–VIX Spread: +32.4pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 41,968,051 | GEX Change vs 上次快照 41,297,556 | Flip: Primary Flip: 37.50（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 795 / LOW 314 / INVALID 781
结构观察区: Primary Flip 37.50（全链重定价，覆盖 99%）
Put Wall 35（弱结构｜现价高于该位 10.6%）
最近结构参考: Flip 38（现价高于该位 3.3%）
量化视角： 正 Gamma（4197万，无历史分位）｜正 Gamma 增强（+4130万）｜现价位于 Flip 上方 3.26%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 35（Put Wall，弱结构）；上方 39（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 38（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-16  C N/A / P N/A ｜ Activity N/A ｜ 1D
12-18  C N/A / P N/A ｜ Activity N/A ｜ 3D
12-21  C N/A / P N/A ｜ Activity N/A ｜ 6D
12-23  C N/A / P N/A ｜ Activity N/A ｜ 8D
※ ΔOI 口径：基准重建（中间有数据缺口，ΔOI 不计算） —— 上次可用快照为 2026-12-11，中间缺 1 个交易日；ΔOI 是 2 天累计值而非日环比，不出数

📆 12-16 Forward Structure
存量OI: C 21.4k / P 13.9k，今日变化ΔOI: 不计算（基准重建，见上方口径说明），平值价格ATM: C $0.60 / P $0.44 ｜ ATM IV 57.0%
仓位参考: Max Pain 39 ｜ Call Wall 41（+5.9%，弱）（OI 4.5k） ｜ Put Wall 37（-4.5%）（OI 2.5k）
量化解读： 存量 Call 重｜ATM IV 57.0%｜历史 Rank 87%（近端代理）｜IV/RV 1.08×（近似）｜期限倒挂（近端 IV > 远月）

12-18（Activity LOW）仓位参考: Max Pain 42 ｜ Call Wall 40（+3.3%，弱）（OI 13.0k） ｜ Put Wall 35（-9.6%，弱）（OI 21.1k）

12-21（Activity LOW）仓位参考: Max Pain 40 ｜ Call Wall 42（+8.5%，弱）（OI 1.9k） ｜ Put Wall 35.5（-8.3%，弱）（OI 1.5k）

12-23（Activity LOW）仓位参考: Max Pain 39 ｜ Call Wall 40（+3.3%）（OI 2.1k） ｜ Put Wall 38.5（-0.6%）（OI 0.5k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime DOWN | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-15/SLV_morning.json