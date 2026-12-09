# 期权晚报 2026-12-09（快照 16:40 ET）

📊 市场环境

SPY $724.75 ｜ QQQ $653.69
VIX 20.73 ↓5.0%（5D +12.8%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 28.8（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-09 21:40） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-09 10:00　【高】成屋销售　预测 3.65 ｜ 实际 3.49 ｜ 前值 3.72　✅ 今日已公布
- 周三 12-09 14:00　【高】美联储利率决议　预测 4.25 ｜ 实际 4.25 ｜ 前值 4　✅ 今日已公布
- 周四 12-10 08:30　【高】Core Inflation Rate MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周四 12-10 08:30　【高】Core Inflation Rate YoY　预测 2.9 ｜ 实际 待公布 ｜ 前值 2.6
- 周四 12-10 08:30　【高】Inflation Rate MoM　预测 -0.1 ｜ 实际 待公布 ｜ 前值 0.4
- 周四 12-10 08:30　【高】Inflation Rate YoY　预测 3.7 ｜ 实际 待公布 ｜ 前值 3.7

🔍 重点速览
🔴 **事件差分**: 12-11（2D）ATM IV 138.9% vs 12-14 90.6%（差 +48.2pp），覆盖 成屋销售、美联储利率决议、Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🔴 **Gamma Regime 切换**: NEGATIVE → POSITIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）
🟡 **近现价集中开仓**: 12-14 130C ΔOI +3,297（距现价 -2.1%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## NVDA---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
NVDA: 今开 129.97 → 收盘 132.82（+2.2%） ｜ 今日高 134.39 ｜ 低 128.76 ｜ 昨收 129.86 → 收盘 132.82（+2.3%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.62 | OI比 0.69 | ATM IV N/A | Skew 7.6pp | Term N/A | ExpMove ±0.0%（近端） | Rank — (历史不足)
量化视角： 保护溢价显著（Skew 7.6pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.69）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.62×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.69×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-11（2D）±0.0% ｜ 12-14（5D）±8.6% ｜ 12-16（7D）±10.3% ｜ 12-18（9D）±0.0%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 3,962,951 | GEX Change vs 上次快照 47,540,396 | Flip: Primary Flip: 132.59（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 1177 / LOW 247 / INVALID 1590
结构观察区: Primary Flip 132.59（全链重定价，覆盖 100%）
最近结构参考: Flip 133（现价高于该位 0.2%）
量化视角： 正 Gamma（396万，无历史分位）｜由负转正（+4754万）｜现价位于 Flip 上方 0.17%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 131（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 133（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 140.0C — Vol 36,741 | 最新价 $1.56 | OI 20124→31679 (ΔOI +11555张) | ΔOI/Volume 31.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增11555张（+57.4% vs前日OI），连续性待观察（方向未知）
12-18 150.0C — Vol 15,287 | 最新价 $1.42 | OI 33234→42424 (ΔOI +9190张) | ΔOI/Volume 60.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9190张（+27.6% vs前日OI），连续性待观察（方向未知）
量化视角： 2 个事件合计 ΔOI ≈ 20,745 张（Put 0 / Call 20,745），跨 2 个期限——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-11  C +168.8k / P +89.9k ｜ Activity HIGH ｜ 2D
12-14  C +25.5k / P +18.5k ｜ Activity HIGH ｜ 5D
12-16  C +13.2k / P +16.0k ｜ Activity HIGH ｜ 7D
12-18  C +31.9k / P -34.1k ｜ Activity MEDIUM △ ｜ 9D

📆 12-11 Forward Structure
存量OI: C 604.3k / P 364.5k，今日变化ΔOI: C +168.8k / P +89.9k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 138.9%，净 delta 敞口 3.3M shares
Top ΔOI: C 150 +25,564 ｜ C 140 +20,931 ｜ C 145 +17,036
仓位参考: Max Pain 138 ｜ Call Wall 140（+5.4%，弱）（OI 41.1k） ｜ Put Wall 125（-5.9%，弱）（OI 21.3k）
量化解读： 存量 Call 重｜ATM IV 138.9%｜IV/RV 1.12×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 3,301,676 股

📆 12-14 Forward Structure
存量OI: C 56.8k / P 32.3k，今日变化ΔOI: C +25.5k / P +18.5k，平值价格ATM: C $5.65 / P $5.75 ｜ ATM IV 90.6%，净 delta 敞口 431k shares
Top ΔOI: C 140 +4,284 ｜ C 130 +3,297 ｜ P 125 +2,925
仓位参考: Max Pain 135 ｜ Call Wall 140（+5.4%，弱）（OI 4.9k） ｜ Put Wall 130（-2.1%，弱）（OI 4.2k）
量化解读： 存量 Call 重｜ATM IV 90.6%｜IV/RV 0.73×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 431,411 股

📆 12-16 Forward Structure
存量OI: C 29.1k / P 21.0k，今日变化ΔOI: C +13.2k / P +16.0k，平值价格ATM: C $6.45 / P $7.30 ｜ ATM IV 86.5%，净 delta 敞口 36k shares
Top ΔOI: P 125 +5,395 ｜ C 150 +4,812 ｜ P 100 +2,797
仓位参考: Max Pain 133 ｜ Put Wall 125（-5.9%）（OI 5.6k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 86.5%｜IV/RV 0.70×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 36,263 股

12-18（MEDIUM △）Top ΔOI: 170C -30,269 ｜ 200P -19,078
12-18（MEDIUM △）仓位参考: Max Pain 160 ｜ Call Wall 130（-2.1%，弱）（OI 30.9k） ｜ Put Wall 120（-9.7%，弱）（OI 68.3k）

📅 事件差分（观察，非因果）: 12-11（2D）ATM IV 138.9% vs 12-14 90.6%（差 +48.2pp）——覆盖 成屋销售、美联储利率决议、Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-09/NVDA_evening.json