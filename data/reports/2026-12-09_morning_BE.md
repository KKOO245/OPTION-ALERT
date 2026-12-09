# 期权晨报 2026-12-09（快照 10:20 ET）

📊 市场环境

SPY $724.52 ｜ QQQ $653.69
VIX 20.83 ↓4.6%（5D +13.3%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 28.8（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-09 12:33） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-09 10:00　【高】成屋销售　预测 3.65 ｜ 实际 3.49 ｜ 前值 3.72　✅ 今日已公布
- 周三 12-09 14:00　【高】美联储利率决议　预测 4.25 ｜ 实际 4.25 ｜ 前值 4　✅ 今日已公布
- 周四 12-10 08:30　【高】Core Inflation Rate MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周四 12-10 08:30　【高】Core Inflation Rate YoY　预测 2.9 ｜ 实际 待公布 ｜ 前值 2.6
- 周四 12-10 08:30　【高】Inflation Rate MoM　预测 -0.1 ｜ 实际 待公布 ｜ 前值 0.4
- 周四 12-10 08:30　【高】Inflation Rate YoY　预测 3.7 ｜ 实际 待公布 ｜ 前值 3.7

🔍 重点速览
🔴 **事件差分**: 12-11（2D）ATM IV 123.9% vs 12-18 106.7%（差 +17.2pp），覆盖 成屋销售、美联储利率决议、Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-24 180P ΔOI +527（距现价 -3.7%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## BE---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
BE  昨收 188.74 → 今开 188.04（-0.4%） | 较昨收变动（含盘初走势） ｜ 今日高 197.26 ｜ 低 187.68

Options: P/C成交量 0.62 | OI比 0.80 | ATM IV 123.9% | Skew 10.4pp | Term 0.73 | ExpMove ±9.1%（近端） | Rank 79%
量化视角： IV 历史高位（Rank 79%，期权偏贵）｜期限结构倒挂（Term 0.73，近月 IV 高于远月）｜保护溢价显著（Skew 10.4pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.80）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.62×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.80×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-11（2D）±9.1% ｜ 12-18（9D）±14.3% ｜ 12-24（15D）±16.7% ｜ 12-31（22D）±18.8%
   ⇒ IV–VIX Spread: +103.0pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -4,069,344 | GEX Change vs 上次快照 566,819 | Flip: Primary Flip: 195.41（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 665 / LOW 146 / INVALID 167
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 195.41（全链重定价，覆盖 100%）
Call Wall 200（弱结构｜现价低于该位 6.5%）
最近结构参考: Flip 195（现价低于该位 4.3%）
量化视角： 负 Gamma（407万，无历史分位）｜负 Gamma 缓解（+57万）｜现价位于 Flip 下方 4.31%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 195（MaxPain，仅结算参考） / 200（Call Wall，弱结构）。
• Gamma 区域：切换参考 195（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 200.0C — Vol 3,049 | 最新价 $4.11 | OI 1002→1889 (ΔOI +887张) | ΔOI/Volume 29.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增887张（+88.5% vs前日OI），连续性待观察（方向未知）
12-11 220.0C — Vol 1,291 | 最新价 $0.76 | OI 743→1598 (ΔOI +855张) | ΔOI/Volume 66.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增855张（+115.1% vs前日OI），连续性待观察（方向未知）
12-18 200.0C — Vol 1,450 | 最新价 $8.55 | OI 5573→6307 (ΔOI +734张) | ΔOI/Volume 50.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增734张（+13.2% vs前日OI），连续性待观察（方向未知）
12-11 207.5C — Vol 744 | 最新价 $2.24 | OI 54→784 (ΔOI +730张) | ΔOI/Volume 98.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增730张（+1351.8% vs前日OI），连续性待观察（方向未知）
12-11 160.0P — Vol 716 | 最新价 $0.99 | OI 428→1092 (ΔOI +664张) | ΔOI/Volume 92.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增664张（+155.1% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 3,870 张（Put 664 / Call 3,206），跨 2 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-11  C +9.7k / P +7.3k ｜ Activity HIGH ｜ 2D
12-18  C +4.1k / P -3.9k ｜ Activity HIGH ｜ 9D
12-24  C +0.4k / P +0.3k ｜ Activity HIGH ｜ 15D
12-31  C +48 / P +1.5k ｜ Activity HIGH ｜ 22D

📆 12-11 Forward Structure
存量OI: C 35.4k / P 28.2k，今日变化ΔOI: C +9.7k / P +7.3k，平值价格ATM: C $9.30 / P $7.78 ｜ ATM IV 123.9%，净 delta 敞口 154k shares
Top ΔOI: C 200 +887 ｜ C 220 +855 ｜ C 207 +730
仓位参考: Max Pain 195 ｜ Call Wall 200（+7.0%，弱）（OI 1.9k） ｜ Put Wall 175（-6.4%）（OI 2.6k）
量化解读： 存量 Call 重｜ATM IV 123.9%｜历史 Rank 79%（近端代理）｜IV/RV 0.93×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 153,825 股

📆 12-18 Forward Structure
存量OI: C 80.9k / P 87.4k，今日变化ΔOI: C +4.1k / P -3.9k，平值价格ATM: C $15.35 / P $11.37 ｜ ATM IV 106.7%，净 delta 敞口 302k shares
Top ΔOI: P 175 -2,867 ｜ P 170 -873 ｜ C 200 +734
仓位参考: Max Pain 200 ｜ Call Wall 200（+7.0%，弱）（OI 6.3k） ｜ Put Wall 200（+7.0%，弱）（OI 6.7k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 106.7%｜历史 Rank 79%（近端代理）｜IV/RV 0.80×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 301,801 股

📆 12-24 Forward Structure
存量OI: C 7.6k / P 8.1k，今日变化ΔOI: C +0.4k / P +0.3k，平值价格ATM: C $17.60 / P $13.57 ｜ ATM IV 99.1%，净 delta 敞口 -14k shares
Top ΔOI: P 180 +527 ｜ P 160 -327 ｜ P 200 +148
仓位参考: Max Pain 185 ｜ Call Wall 200（+7.0%，弱）（OI 0.5k） ｜ Put Wall 180（-3.7%，弱）（OI 0.7k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 99.1%｜历史 Rank 79%（近端代理）｜IV/RV 0.74×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 13,940 股

📆 12-31 Forward Structure
存量OI: C 9.7k / P 6.3k，今日变化ΔOI: C +48 / P +1.5k，平值价格ATM: C $19.70 / P $15.42 ｜ ATM IV 93.8%，净 delta 敞口 -42k shares
Top ΔOI: P 175 +498 ｜ P 185 +310 ｜ P 180 +155
仓位参考: Max Pain 190 ｜ Call Wall 200（+7.0%，弱）（OI 0.5k） ｜ Put Wall 175（-6.4%，弱）（OI 0.7k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 93.8%｜历史 Rank 79%（近端代理）｜IV/RV 0.70×（近似）｜净 delta 敞口 负 42,260 股

📅 事件差分（观察，非因果）: 12-11（2D）ATM IV 123.9% vs 12-18 106.7%（差 +17.2pp）——覆盖 成屋销售、美联储利率决议、Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 1（? put_buy_confirmation）
验证状态: N=118 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=118）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-09/BE_morning.json