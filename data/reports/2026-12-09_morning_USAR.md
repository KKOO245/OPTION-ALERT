# 期权晨报 2026-12-09（快照 10:20 ET）

📊 市场环境

SPY $724.34 ｜ QQQ $653.69
VIX 20.83 ↓4.6%（5D +13.3%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 28.8（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-09 14:39） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-09 10:00　【高】成屋销售　预测 3.65 ｜ 实际 3.49 ｜ 前值 3.72　✅ 今日已公布
- 周三 12-09 14:00　【高】美联储利率决议　预测 4.25 ｜ 实际 4.25 ｜ 前值 4　✅ 今日已公布
- 周四 12-10 08:30　【高】Core Inflation Rate MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周四 12-10 08:30　【高】Core Inflation Rate YoY　预测 2.9 ｜ 实际 待公布 ｜ 前值 2.6
- 周四 12-10 08:30　【高】Inflation Rate MoM　预测 -0.1 ｜ 实际 待公布 ｜ 前值 0.4
- 周四 12-10 08:30　【高】Inflation Rate YoY　预测 3.7 ｜ 实际 待公布 ｜ 前值 3.7

🔍 重点速览
🟡 **近现价集中开仓**: 12-24 6C ΔOI +342（距现价 +2.0%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## USAR---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
USAR  昨收 6.38 → 今开 6.45（+1.2%） | 较昨收变动（含盘初走势） ｜ 今日高 7.27 ｜ 低 6.42

Options: P/C成交量 0.47 | OI比 0.35 | ATM IV 116.9% | Skew -4.8pp | Term 0.88 | ExpMove ±9.6%（近端） | Rank 52%
量化视角： IV 中性（Rank 52%）｜期限结构倒挂（Term 0.88，近月 IV 高于远月）｜Put 保护异常便宜（Skew -4.8pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.35）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.47×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.35×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-11（2D）±9.6% ｜ 12-18（9D）±16.2% ｜ 12-24（15D）±19.3% ｜ 12-31（22D）±21.2%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 710,779 | GEX Change vs 上次快照 -4,460,865 | Flip: Primary Flip: 6.12（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 188 / LOW 108 / INVALID 112
结构观察区: Primary Flip 6.12（全链重定价，覆盖 100%）
最近结构参考: Flip 6（现价高于该位 4.0%）
量化视角： 正 Gamma（71万，无历史分位）｜正 Gamma 减弱（446万）｜现价位于 Flip 上方 4.03%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 7（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 6（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-11  C +6.0k / P +4.6k ｜ Activity HIGH ｜ 2D
12-18  C -14.4k / P -14.7k ｜ Activity HIGH ｜ 9D
12-24  C +0.6k / P +0.1k ｜ Activity HIGH ｜ 15D
12-31  C +0.8k / P +0.6k ｜ Activity HIGH ｜ 22D

📆 12-11 Forward Structure
存量OI: C 20.0k / P 7.0k，今日变化ΔOI: C +6.0k / P +4.6k，平值价格ATM: C $0.25 / P $0.36 ｜ ATM IV 116.9%，净 delta 敞口 -142k shares
Top ΔOI: C 7 +1,753 ｜ P 6 +1,511 ｜ P 7 +1,479
仓位参考: Max Pain 7 ｜ Call Wall 7（+9.9%，弱）（OI 3.0k） ｜ Put Wall 6（-5.8%，弱）（OI 2.0k）
量化解读： 存量 Call 重｜ATM IV 116.9%｜历史 Rank 52%（近端代理）｜IV/RV 1.22×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 142,486 股

📆 12-18 Forward Structure
存量OI: C 98.7k / P 60.2k，今日变化ΔOI: C -14.4k / P -14.7k，平值价格ATM: C $0.41 / P $0.62 ｜ ATM IV 112.9%，净 delta 敞口 1.4M shares
Top ΔOI: P 10 -10,520 ｜ P 9 -6,280
仓位参考: Max Pain 10 ｜ Call Wall 7（+9.9%，弱）（OI 2.4k） ｜ Put Wall 7（+9.9%，弱）（OI 4.4k）
量化解读： 存量 Call 重｜ATM IV 112.9%｜历史 Rank 52%（近端代理）｜IV/RV 1.18×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 1,438,984 股

📆 12-24 Forward Structure
存量OI: C 4.8k / P 1.1k，今日变化ΔOI: C +0.6k / P +0.1k，平值价格ATM: C $0.52 / P $0.71 ｜ ATM IV 112.3%，净 delta 敞口 22k shares
Top ΔOI: C 6 +342
仓位参考: Max Pain 7 ｜ Call Wall 6.5（+2.0%，弱）（OI 0.4k） ｜ Put Wall 7（+9.9%，弱）（OI 0.2k）
量化解读： 存量 Call 重｜ATM IV 112.3%｜历史 Rank 52%（近端代理）｜IV/RV 1.18×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 21,566 股

📆 12-31 Forward Structure
存量OI: C 5.8k / P 1.6k，今日变化ΔOI: C +0.8k / P +0.6k，平值价格ATM: C $0.60 / P $0.75 ｜ ATM IV 98.2%，净 delta 敞口 -6k shares
Top ΔOI: P 6 +140
仓位参考: Max Pain 8 ｜ Put Wall 6.5（+2.0%，弱）（OI 0.2k）
量化解读： 存量 Call 重｜ATM IV 98.2%｜历史 Rank 52%（近端代理）｜IV/RV 1.03×（近似）｜净 delta 敞口 负 6,499 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-09/USAR_morning.json