# 期权晨报 2026-12-17（快照 10:20 ET）

📊 市场环境

SPY $712.07 ｜ QQQ $658.59
VIX 21.35 ↓10.2%（5D -18.6%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 30.5（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-17 15:20） ｜ ΔOI 口径：基准重建（中间有数据缺口，ΔOI 不计算）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周四 12-17 08:30　【高】新屋开工　预测 1.254 ｜ 实际 1.191 ｜ 前值 1.282　✅ 今日已公布
- 周四 12-17 08:30　【高】建筑许可 Prel　预测 1.31 ｜ 实际 1.191 ｜ 前值 1.295　✅ 今日已公布

🔍 重点速览
🔴 **事件差分**: 12-18（1D）ATM IV 75.4% vs 12-24 56.2%（差 +19.2pp），覆盖 新屋开工、建筑许可 Prel
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🔴 **Gamma Regime 切换**: NEGATIVE → POSITIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）


## SOXX---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SOXX  昨收 128.40 → 今开 141.90（+10.5%） | 较昨收变动（含盘初走势） ｜ 今日高 145.52 ｜ 低 141.65
⚠️ 标的停更 1 个交易日：以下对比基于 2026-12-15 晚报，趋势与 OI 增仓指标需 1 个交易日数据恢复

Options: P/C成交量 2.30 | OI比 0.54 | ATM IV 75.4% | Skew 8.3pp | Term 0.72 | ExpMove ±3.6%（近端） | Rank 94%
量化视角： IV 历史高位（Rank 94%，期权偏贵）｜期限结构倒挂（Term 0.72，近月 IV 高于远月）｜保护溢价显著（Skew 8.3pp，Put 明显贵于 Call）｜⚠️ 重点观察：存量 Call 重（OI比 0.54）+ 当日成交偏 Put（P/C量 2.30）——结构背离，买/卖方向不可观测——观察点，非方向信号
   ⇒ Put/Call Volume: 2.30×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 0.54×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-18（1D）±3.6% ｜ 12-24（7D）±7.3% ｜ 12-31（14D）±11.5% ｜ 01-08（22D）±15.2%
   ⇒ IV–VIX Spread: +54.1pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 84,134,414 | GEX Change vs 上次快照 nan | Flip: Primary Flip: 135.45（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 95%（带内） ｜ IV 有效性: VALID 542 / LOW 317 / INVALID 467
结构观察区: Primary Flip 135.45（全链重定价，覆盖 95%）
最近结构参考: Flip 135（现价高于该位 6.7%）
量化视角： 正 Gamma（8413万，无历史分位）｜GEX 变化（nan万）｜现价位于 Flip 上方 6.74%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 142（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 135（全链重定价，覆盖 95%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- ⚠️ OI 增仓/异动基于 2026-12-15 快照对比（标的停更 1 个交易日），前几日数据可能失真，请谨慎解读
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-18  C N/A / P N/A ｜ Activity N/A ｜ 1D
12-24  C N/A / P N/A ｜ Activity N/A ｜ 7D
12-31  C N/A / P N/A ｜ Activity N/A ｜ 14D
01-08  C N/A / P N/A ｜ Activity N/A ｜ 22D
※ ΔOI 口径：基准重建（中间有数据缺口，ΔOI 不计算） —— 上次可用快照为 2026-12-15，中间缺 1 个交易日；ΔOI 是 2 天累计值而非日环比，不出数

📆 12-18 Forward Structure
存量OI: C 302.9k / P 163.9k，今日变化ΔOI: 不计算（基准重建，见上方口径说明），平值价格ATM: C $2.30 / P $2.85 ｜ ATM IV 75.4%
仓位参考: Max Pain 142 ｜ Call Wall 145（+0.3%，弱）（OI 55.0k） ｜ Put Wall 150（+3.7%，弱）（OI 12.1k）
量化解读： 存量 Call 重｜ATM IV 75.4%｜历史 Rank 94%（近端代理）｜IV/RV 1.08×（近似）｜期限倒挂（近端 IV > 远月）

12-24（Activity LOW）仓位参考: Max Pain 131 ｜ Call Wall 139（-3.9%）（OI 15.0k）

12-31（Activity LOW）仓位参考: Max Pain 139 ｜ Call Wall 140（-3.2%，弱）（OI 3.4k）

01-08（Activity LOW）仓位参考: Max Pain 136 ｜ Call Wall 145（+0.3%，弱）（OI 0.3k）

📅 事件差分（观察，非因果）: 12-18（1D）ATM IV 75.4% vs 12-24 56.2%（差 +19.2pp）——覆盖 新屋开工、建筑许可 Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-17/SOXX_morning.json