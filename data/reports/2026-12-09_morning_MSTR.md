# 期权晨报 2026-12-09（快照 10:20 ET）

📊 市场环境

SPY $724.34 ｜ QQQ $653.69
VIX 20.83 ↓4.6%（5D +13.3%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 28.8（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-09 12:34） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-09 10:00　【高】成屋销售　预测 3.65 ｜ 实际 3.49 ｜ 前值 3.72　✅ 今日已公布
- 周三 12-09 14:00　【高】美联储利率决议　预测 4.25 ｜ 实际 4.25 ｜ 前值 4　✅ 今日已公布
- 周四 12-10 08:30　【高】Core Inflation Rate MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周四 12-10 08:30　【高】Core Inflation Rate YoY　预测 2.9 ｜ 实际 待公布 ｜ 前值 2.6
- 周四 12-10 08:30　【高】Inflation Rate MoM　预测 -0.1 ｜ 实际 待公布 ｜ 前值 0.4
- 周四 12-10 08:30　【高】Inflation Rate YoY　预测 3.7 ｜ 实际 待公布 ｜ 前值 3.7

🔍 重点速览
🔴 **事件差分**: 12-11（2D）ATM IV 135.5% vs 12-18 119.1%（差 +16.4pp），覆盖 成屋销售、美联储利率决议、Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-11 65C ΔOI +5,122（距现价 +1.3%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## MSTR---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
MSTR  昨收 64.40 → 今开 67.62（+5.0%） | 较昨收变动（含盘初走势） ｜ 今日高 71.10 ｜ 低 67.62

Options: P/C成交量 0.79 | OI比 0.79 | ATM IV 135.5% | Skew 10.9pp | Term 0.77 | ExpMove ±9.8%（近端） | Rank 94%
量化视角： IV 历史高位（Rank 94%，期权偏贵）｜期限结构倒挂（Term 0.77，近月 IV 高于远月）｜保护溢价显著（Skew 10.9pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.79）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.79×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.79×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-11（2D）±9.8% ｜ 12-18（9D）±16.3% ｜ 12-24（15D）±19.0% ｜ 12-31（22D）±20.9%
   ⇒ IV–VIX Spread: +114.7pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -13,153,276 | GEX Change vs 上次快照 1,144,898 | Flip: Primary Flip: 65.94（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 538 / LOW 249 / INVALID 333
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 65.94（全链重定价，覆盖 100%）
最近结构参考: Flip 66（现价低于该位 2.7%）
量化视角： 负 Gamma（1315万，无历史分位）｜负 Gamma 缓解（+114万）｜现价位于 Flip 下方 2.65%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 69（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 66（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 65.0C — Vol 8,645 | 最新价 $2.87 | OI 1887→7009 (ΔOI +5122张) | ΔOI/Volume 59.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5122张（+271.4% vs前日OI），连续性待观察（方向未知）
12-18 15.0P — Vol 160 | 最新价 $0.03 | OI 10399→14174 (ΔOI +3775张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3775张（+36.3% vs前日OI），连续性待观察（方向未知）
12-11 30.0P — Vol 2,033 | 最新价 $0.02 | OI 9975→13396 (ΔOI +3421张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3421张（+34.3% vs前日OI），连续性待观察（方向未知）
12-11 55.0P — Vol 7,307 | 最新价 $0.55 | OI 8821→11714 (ΔOI +2893张) | ΔOI/Volume 39.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2893张（+32.8% vs前日OI），连续性待观察（方向未知）
12-24 66.0C — Vol 170 | 最新价 $5.35 | OI 0→2520 (ΔOI +2520张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增2520张（前日OI缺失），值得跟踪（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 17,731 张（Put 10,089 / Call 7,642），跨 3 个期限｜远端彩票/名义（3 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-11  C +25.0k / P +14.8k ｜ Activity HIGH ｜ 2D
12-18  C +8.3k / P +5.9k ｜ Activity HIGH ｜ 9D
12-24  C +7.6k / P +8.0k ｜ Activity HIGH ｜ 15D
12-31  C +2.0k / P +3.5k ｜ Activity HIGH ｜ 22D

📆 12-11 Forward Structure
存量OI: C 261.5k / P 205.9k，今日变化ΔOI: C +25.0k / P +14.8k，平值价格ATM: C $3.36 / P $2.96 ｜ ATM IV 135.5%，净 delta 敞口 1.1M shares
Top ΔOI: C 65 +5,122 ｜ P 55 +2,893
仓位参考: Max Pain 69 ｜ Call Wall 69（+7.5%，弱）（OI 24.4k） ｜ Put Wall 60（-6.5%，弱）（OI 17.0k）
量化解读： 存量 Call 重｜ATM IV 135.5%｜历史 Rank 94%（近端代理）｜IV/RV 1.41×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 1,066,612 股

📆 12-18 Forward Structure
存量OI: C 302.9k / P 251.6k，今日变化ΔOI: C +8.3k / P +5.9k，平值价格ATM: C $5.65 / P $4.81 ｜ ATM IV 119.1%，净 delta 敞口 995k shares
Top ΔOI: P 120 -2,333
仓位参考: Max Pain 85 ｜ Put Wall 70（+9.0%，弱）（OI 17.2k）
量化解读： 存量 Call 重｜ATM IV 119.1%｜历史 Rank 94%（近端代理）｜IV/RV 1.24×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 995,152 股

📆 12-24 Forward Structure
存量OI: C 22.8k / P 41.3k，今日变化ΔOI: C +7.6k / P +8.0k，平值价格ATM: C $6.33 / P $5.85 ｜ ATM IV 111.9%，净 delta 敞口 213k shares
Top ΔOI: C 66 +2,520 ｜ P 65 +2,268 ｜ C 65 +2,206
仓位参考: Max Pain 75 ｜ Call Wall 66（+2.8%，弱）（OI 2.5k） ｜ Put Wall 65（+1.3%，弱）（OI 4.1k）
量化解读： 存量 Put 重｜ATM IV 111.9%｜历史 Rank 94%（近端代理）｜IV/RV 1.17×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 213,175 股

📆 12-31 Forward Structure
存量OI: C 19.6k / P 41.9k，今日变化ΔOI: C +2.0k / P +3.5k，平值价格ATM: C $6.65 / P $6.80 ｜ ATM IV 104.2%，净 delta 敞口 36k shares
Top ΔOI: P 45 +1,889 ｜ P 40 +1,880 ｜ C 80 +788
仓位参考: Max Pain 85 ｜ Call Wall 70（+9.0%，弱）（OI 0.7k）
量化解读： 存量 Put 重｜ATM IV 104.2%｜历史 Rank 94%（近端代理）｜IV/RV 1.09×（近似）｜净 delta 敞口 正 35,990 股

📅 事件差分（观察，非因果）: 12-11（2D）ATM IV 135.5% vs 12-18 119.1%（差 +16.4pp）——覆盖 成屋销售、美联储利率决议、Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 1（? put_buy_confirmation）
验证状态: N=118 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=118）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-09/MSTR_morning.json