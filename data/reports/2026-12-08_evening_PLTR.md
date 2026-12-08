# 期权晚报 2026-12-08（快照 16:40 ET）

📊 市场环境

SPY $724.36 ｜ QQQ $649.73
VIX 21.83 ↓6.2%（5D +13.3%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 30.7（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-08 21:40） ｜ ΔOI 口径：基准重建（CBOE 恢复首日，ΔOI 不计算）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-09 10:00　【高】成屋销售　预测 3.65 ｜ 实际 待公布 ｜ 前值 3.75
- 周三 12-09 14:00　【高】美联储利率决议　预测 4.25 ｜ 实际 待公布
- 周四 12-10 08:30　【高】Core Inflation Rate MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周四 12-10 08:30　【高】Core Inflation Rate YoY　预测 2.9 ｜ 实际 待公布 ｜ 前值 2.6
- 周四 12-10 08:30　【高】Inflation Rate MoM　预测 -0.1 ｜ 实际 待公布 ｜ 前值 0.4
- 周四 12-10 08:30　【高】Inflation Rate YoY　预测 3.7 ｜ 实际 待公布 ｜ 前值 3.7

🔍 重点速览: 今日无重点项（机械检查 highlight_v1）


## PLTR

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
PLTR: 今开 179.57 → 收盘 184.42（+2.7%） ｜ 今日高 187.00 ｜ 低 178.80 ｜ 昨收 177.56 → 收盘 184.42（+3.9%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.48 | OI比 0.56 | ATM IV 64.2% | Skew 6.5pp | Term 0.79 | ExpMove ±4.7%（近端） | Rank 70%
量化视角： IV 中性（Rank 70%）｜期限结构倒挂（Term 0.79，近月 IV 高于远月）｜保护溢价显著（Skew 6.5pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.56）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.48×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.56×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-11（3D）±4.7% ｜ 12-18（10D）±7.5% ｜ 12-24（16D）±9.1% ｜ 12-31（23D）±10.3%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 72,643,771 | GEX Change vs 上次快照 3,584,708 | Flip: Primary Flip: 165.68（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 511 / LOW 154 / INVALID 193
结构观察区: Primary Flip 165.68（全链重定价，覆盖 100%）
Call Wall 200（弱结构｜现价低于该位 7.8%）
最近结构参考: Call Wall 200（现价低于该位 7.8%）
量化视角： 正 Gamma（7264万，无历史分位）｜正 Gamma 增强（+358万）｜现价位于 Flip 上方 11.31%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 172（MaxPain，仅结算参考）；上方 200（Call Wall，弱结构）。
• Gamma 区域：切换参考 166（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-11  C N/A / P N/A ｜ Activity N/A ｜ 3D
12-18  C N/A / P N/A ｜ Activity N/A ｜ 10D
12-24  C N/A / P N/A ｜ Activity N/A ｜ 16D
12-31  C N/A / P N/A ｜ Activity N/A ｜ 23D
※ ΔOI 口径：基准重建（CBOE 恢复首日，ΔOI 不计算） —— CBOE 冻结后恢复首日，基线重建中，ΔOI 不计算

📆 12-11 Forward Structure
存量OI: C 88.1k / P 49.5k，今日变化ΔOI: 不计算（基准重建，见上方口径说明），平值价格ATM: C $4.07 / P $4.60 ｜ ATM IV 64.2%
仓位参考: Max Pain 172 ｜ Call Wall 185（+0.3%，弱）（OI 15.2k） ｜ Put Wall 170（-7.8%，弱）（OI 5.8k）
量化解读： 存量 Call 重｜ATM IV 64.2%｜历史 Rank 70%（近端代理）｜IV/RV 1.06×（近似）｜期限倒挂（近端 IV > 远月）

12-18（Activity LOW）仓位参考: Max Pain 140 ｜ Call Wall 185（+0.3%，弱）（OI 16.7k） ｜ Put Wall 170（-7.8%，弱）（OI 6.3k）

12-24（Activity LOW）仓位参考: Max Pain 165 ｜ Call Wall 200（+8.4%）（OI 2.3k） ｜ Put Wall 170（-7.8%，弱）（OI 0.4k）

12-31（Activity LOW）仓位参考: Max Pain 170 ｜ Call Wall 200（+8.4%，弱）（OI 1.8k） ｜ Put Wall 170（-7.8%，弱）（OI 1.3k）

📅 事件差分（观察，非因果）: 12-11（3D）ATM IV 64.2% vs 12-18 57.2%（差 +7.0pp）——覆盖 成屋销售、美联储利率决议、Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-08/PLTR_evening.json