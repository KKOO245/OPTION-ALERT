# 期权晨报 2026-12-15（快照 10:20 ET）

📊 市场环境

SPY $696.15 ｜ QQQ $631.78
VIX 24.63 ↑0.1%（5D +12.8%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 22.8（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-15 15:19） ｜ ΔOI 口径：基准重建（中间有数据缺口，ΔOI 不计算）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周二 12-15 08:30　【高】PPI 生产者物价 MoM　预测 -0.2 ｜ 实际 -0.1 ｜ 前值 0.1　✅ 今日已公布
- 周三 12-16 08:30　【高】零售销售 MoM　预测 0 ｜ 实际 待公布 ｜ 前值 0.2
- 周四 12-17 08:30　【高】新屋开工　预测 1.253 ｜ 实际 待公布 ｜ 前值 1.309
- 周四 12-17 08:30　【高】建筑许可 Prel　预测 1.315 ｜ 实际 待公布 ｜ 前值 1.295

🔍 重点速览: 今日无重点项（机械检查 highlight_v1）


## QQQ---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
QQQ  昨收 631.80 → 今开 637.43（+0.9%） | 较昨收变动（含盘初走势） ｜ 今日高 639.23 ｜ 低 630.63

Options: P/C成交量 1.30 | OI比 1.38 | ATM IV 42.6% | Skew 8.5pp | Term 0.65 | ExpMove ±1.8%（近端） | Rank 95%
量化视角： IV 历史高位（Rank 95%，期权偏贵）｜期限结构倒挂（Term 0.65，近月 IV 高于远月）｜保护溢价显著（Skew 8.5pp，Put 明显贵于 Call）｜当日成交偏 Put（P/C量 1.30）——观察点，非方向信号
   ⇒ Put/Call Volume: 1.30×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 1.38×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量Put-dominant
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 12% ｜ P/C OI(近端) 27%
量化视角的组合解读： Gamma 异常偏负（GEX 分位 12%）｜近端持仓结构中性（P/C OI 分位 27%）——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-16（1D）±1.8% ｜ 12-17（2D）±2.3% ｜ 12-18（3D）±2.8% ｜ 12-21（6D）±3.2%
   ⇒ IV–VIX Spread: +18.0pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -743,740,351 | GEX Change vs 上次快照 135,774,288 | Flip: Primary Flip: 651.76（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 96%（带内） ｜ IV 有效性: VALID 3006 / LOW 624 / INVALID 2780
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 651.76（全链重定价，覆盖 96%）
最近结构参考: Flip 652（现价低于该位 2.7%）
量化视角： 负 Gamma（7.44亿，历史分位偏负区，比 88% 的交易日更负）｜负 Gamma 缓解（+1.36亿）｜现价位于 Flip 下方 2.69%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 639（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 652（全链重定价，覆盖 96%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
🎯 今日到期（0DTE）
存量OI: C 127.0k / P 174.8k，今日成交量: C 390.7k / P 507.1k，平值价格ATM: C $2.96 / P $2.90 ｜ ATM IV 42.6%，预期波动 ±0.9%，Max Pain 639

📆 Forward Expiration Structure

12-16  C N/A / P N/A ｜ Activity N/A ｜ 1D
12-17  C N/A / P N/A ｜ Activity N/A ｜ 2D
12-18  C N/A / P N/A ｜ Activity N/A ｜ 3D
12-21  C N/A / P N/A ｜ Activity N/A ｜ 6D
※ ΔOI 口径：基准重建（中间有数据缺口，ΔOI 不计算） —— 上次可用快照为 2026-12-11，中间缺 1 个交易日；ΔOI 是 2 天累计值而非日环比，不出数

📆 12-16 Forward Structure
存量OI: C 54.1k / P 86.3k，今日变化ΔOI: 不计算（基准重建，见上方口径说明），平值价格ATM: C $5.78 / P $5.49 ｜ ATM IV 37.3%
仓位参考: Max Pain 643 ｜ Call Wall 650（+2.5%）（OI 5.1k） ｜ Put Wall 616（-2.9%，弱）（OI 3.4k）
量化解读： 存量 Put 重｜ATM IV 37.3%｜历史 Rank 95%（近端代理）｜IV/RV 1.09×（近似）｜期限倒挂（近端 IV > 远月）

12-17（Activity LOW）仓位参考: Max Pain 643 ｜ Call Wall 642（+1.2%，弱）（OI 2.1k）

12-18（Activity LOW）仓位参考: Max Pain 650 ｜ Call Wall 650（+2.5%，弱）（OI 42.9k） ｜ Put Wall 620（-2.2%，弱）（OI 59.6k）

12-21（Activity LOW）仓位参考: Max Pain 653 ｜ Call Wall 630（-0.7%，弱）（OI 1.1k） ｜ Put Wall 630（-0.7%，弱）（OI 1.7k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 1（? put_buy_confirmation）
验证状态: N=124 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=124）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-15/QQQ_morning.json