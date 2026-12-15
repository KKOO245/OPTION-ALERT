# 期权晨报 2026-12-15（快照 10:20 ET）

📊 市场环境

SPY $689.21 ｜ QQQ $626.53
VIX 24.63 ↑0.1%（5D +12.8%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 22.1（extreme fear）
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


## SPY---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SPY  昨收 697.43 → 今开 701.15（+0.5%） | 较昨收变动（含盘初走势） ｜ 今日高 701.88 ｜ 低 694.04

Options: P/C成交量 1.73 | OI比 0.76 | ATM IV 33.1% | Skew 6.5pp | Term 0.62 | ExpMove ±1.3%（近端） | Rank 96%
量化视角： IV 历史高位（Rank 96%，期权偏贵）｜期限结构倒挂（Term 0.62，近月 IV 高于远月）｜保护溢价显著（Skew 6.5pp，Put 明显贵于 Call）｜⚠️ 重点观察：存量 Call 重（OI比 0.76）+ 当日成交偏 Put（P/C量 1.73）——结构背离，买/卖方向不可观测——观察点，非方向信号
   ⇒ Put/Call Volume: 1.73×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 0.76×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量Call-dominant
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 29% ｜ P/C OI(近端) 0%
量化视角的组合解读： Gamma 处于历史中位（GEX 分位 29%）｜近端持仓极端 Call 重（P/C OI 分位 0%，历史极低区）——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-16（1D）±1.3% ｜ 12-17（2D）±1.7% ｜ 12-18（3D）±2.0% ｜ 12-21（6D）±2.3%
   ⇒ IV–VIX Spread: +8.5pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -1,204,957,665 | GEX Change vs 上次快照 183,132,364 | Flip: Primary Flip: 712.62（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 85%（带内） ｜ IV 有效性: VALID 3080 / LOW 636 / INVALID 2792
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 712.62（全链重定价，覆盖 85%）
Put Wall 700（弱结构｜现价低于该位 0.3%）
最近结构参考: Put Wall 700（现价低于该位 0.3%）
量化视角： 负 Gamma（12.05亿，历史分位 29%，中性区）｜负 Gamma 缓解（+1.83亿）｜现价位于 Flip 下方 2.08%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 700（Put Wall，弱结构） / 704（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 713（全链重定价，覆盖 85%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
🎯 今日到期（0DTE）
存量OI: C 245.5k / P 186.0k，今日成交量: C 536.4k / P 925.6k，平值价格ATM: C $2.09 / P $2.96 ｜ ATM IV 33.1%，预期波动 ±0.7%，Max Pain 704

📆 Forward Expiration Structure

12-16  C N/A / P N/A ｜ Activity N/A ｜ 1D
12-17  C N/A / P N/A ｜ Activity N/A ｜ 2D
12-18  C N/A / P N/A ｜ Activity N/A ｜ 3D
12-21  C N/A / P N/A ｜ Activity N/A ｜ 6D
※ ΔOI 口径：基准重建（中间有数据缺口，ΔOI 不计算） —— 上次可用快照为 2026-12-11，中间缺 1 个交易日；ΔOI 是 2 天累计值而非日环比，不出数

📆 12-16 Forward Structure
存量OI: C 166.4k / P 150.4k，今日变化ΔOI: 不计算（基准重建，见上方口径说明），平值价格ATM: C $4.15 / P $4.89 ｜ ATM IV 27.4%
仓位参考: Max Pain 707 ｜ Call Wall 715（+2.5%，弱）（OI 8.4k） ｜ Put Wall 680（-2.6%）（OI 19.7k）
量化解读： 存量两侧均衡｜ATM IV 27.4%｜历史 Rank 96%（近端代理）｜IV/RV 1.19×（近似）｜期限倒挂（近端 IV > 远月）

12-17（Activity LOW）仓位参考: Max Pain 709 ｜ Call Wall 710（+1.7%，弱）（OI 2.8k） ｜ Put Wall 678（-2.8%，弱）（OI 6.0k）

12-18（Activity LOW）仓位参考: Max Pain 726 ｜ Call Wall 710（+1.7%，弱）（OI 19.4k） ｜ Put Wall 700（+0.3%，弱）（OI 84.3k）

12-21（Activity LOW）仓位参考: Max Pain 695 ｜ Call Wall 700（+0.3%，弱）（OI 4.8k） ｜ Put Wall 695（-0.4%，弱）（OI 1.3k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location near_put_concentration | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 1（? put_buy_confirmation）
验证状态: N=124 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=124）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-15/SPY_morning.json