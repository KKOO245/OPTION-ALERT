# 期权晨报 2026-12-15（快照 10:20 ET）

📊 市场环境

SPY $696.47 ｜ QQQ $631.68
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

🔍 重点速览
🟡 **事件差分**: 12-16 ATM IV 71.9% vs 12-18 57.0%（差 +14.9pp）
   ⇒ 覆盖事件的期限隐含波动相对相邻期限偏高（观察，非因果）


## NVDA---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
NVDA  昨收 123.62 → 今开 123.15（-0.4%） | 较昨收变动（含盘初走势） ｜ 今日高 123.57 ｜ 低 119.77

Options: P/C成交量 0.80 | OI比 0.61 | ATM IV 71.8% | Skew 4.7pp | Term 0.82 | ExpMove ±3.4%（近端） | Rank 87%
量化视角： IV 历史高位（Rank 87%，期权偏贵）｜期限结构倒挂（Term 0.82，近月 IV 高于远月）｜保护溢价中性（Skew 4.7pp）｜存量 Call 偏重（OI比 0.61）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.80×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.61×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-16（1D）±3.4% ｜ 12-18（3D）±0.0% ｜ 12-21（6D）±6.5% ｜ 12-23（8D）±7.7%
   ⇒ IV–VIX Spread: +47.2pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -88,756,842 | GEX Change vs 上次快照 -4,456,809 | Flip: Primary Flip: 125.53（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 1083 / LOW 281 / INVALID 1610
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 125.53（全链重定价，覆盖 100%）
最近结构参考: Flip 126（现价低于该位 2.4%）
量化视角： 负 Gamma（8876万，无历史分位）｜负 Gamma 加深（446万）｜现价位于 Flip 下方 2.39%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 128（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 126（全链重定价，覆盖 100%）。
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
存量OI: C 147.0k / P 90.2k，今日变化ΔOI: 不计算（基准重建，见上方口径说明），平值价格ATM: C $1.80 / P $2.37 ｜ ATM IV 71.9%
仓位参考: Max Pain 128 ｜ Call Wall 130（+6.1%，弱）（OI 14.6k） ｜ Put Wall 125（+2.0%，弱）（OI 9.1k）
量化解读： 存量 Call 重｜ATM IV 71.9%｜历史 Rank 87%（近端代理）｜IV/RV 0.63×（近似）｜期限倒挂（近端 IV > 远月）

12-18（Activity LOW）仓位参考: Max Pain 139 ｜ Call Wall 130（+6.1%，弱）（OI 62.7k） ｜ Put Wall 120（-2.1%）（OI 83.8k）

12-21（Activity LOW）仓位参考: Max Pain 127 ｜ Call Wall 130（+6.1%，弱）（OI 2.5k） ｜ Put Wall 120（-2.1%）（OI 3.0k）

12-23（Activity LOW）仓位参考: Max Pain 128 ｜ Call Wall 128（+4.5%，弱）（OI 3.6k） ｜ Put Wall 125（+2.0%，弱）（OI 0.5k）

📅 事件差分（观察，非因果）: 12-16（1D）ATM IV 71.9% vs 12-18 57.0%（差 +14.9pp）——覆盖 PPI 生产者物价 MoM、零售销售 MoM
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 1（? put_buy_confirmation）
验证状态: N=124 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=124）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-15/NVDA_morning.json