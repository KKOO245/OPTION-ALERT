# 期权晨报 2026-12-15（快照 10:20 ET）

📊 市场环境

SPY $696.47 ｜ QQQ $631.98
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


## TSLA---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
TSLA  昨收 362.57 → 今开 375.72（+3.6%） | 较昨收变动（含盘初走势） ｜ 今日高 379.02 ｜ 低 369.60

Options: P/C成交量 0.39 | OI比 0.77 | ATM IV 63.8% | Skew 3.6pp | Term 0.76 | ExpMove ±3.0%（近端） | Rank 75%
量化视角： IV 中性（Rank 75%）｜期限结构倒挂（Term 0.76，近月 IV 高于远月）｜保护溢价中性（Skew 3.6pp）｜存量 Call 偏重（OI比 0.77）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.39×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.77×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-16（1D）±3.0% ｜ 12-18（3D）±0.0% ｜ 12-21（6D）±5.3% ｜ 12-23（8D）±6.3%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 77,712,616 | GEX Change vs 上次快照 44,072,979 | Flip: Primary Flip: 356.70（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 1199 / LOW 358 / INVALID 1427
结构观察区: Primary Flip 356.70（全链重定价，覆盖 100%）
最近结构参考: Flip 357（现价高于该位 5.1%）
量化视角： 正 Gamma（7771万，无历史分位）｜正 Gamma 增强（+4407万）｜现价位于 Flip 上方 5.06%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 362（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 357（全链重定价，覆盖 100%）。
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
存量OI: C 41.6k / P 32.1k，今日变化ΔOI: 不计算（基准重建，见上方口径说明），平值价格ATM: C $6.01 / P $5.30 ｜ ATM IV 63.8%
仓位参考: Max Pain 362 ｜ Call Wall 380（+1.4%）（OI 5.8k） ｜ Put Wall 337.5（-9.9%，弱）（OI 2.8k）
量化解读： 存量 Call 重｜ATM IV 63.8%｜历史 Rank 75%（近端代理）｜IV/RV 0.98×（近似）｜期限倒挂（近端 IV > 远月）

12-18（Activity LOW）仓位参考: Max Pain 350 ｜ Call Wall 400（+6.7%，弱）（OI 22.4k） ｜ Put Wall 350（-6.6%，弱）（OI 16.0k）

12-21（Activity LOW）仓位参考: Max Pain 360 ｜ Call Wall 400（+6.7%，弱）（OI 1.0k） ｜ Put Wall 360（-3.9%，弱）（OI 0.7k）

12-23（Activity LOW）仓位参考: Max Pain 362 ｜ Call Wall 400（+6.7%）（OI 1.3k） ｜ Put Wall 365（-2.6%，弱）（OI 0.5k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-15/TSLA_morning.json