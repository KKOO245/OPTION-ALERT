# 期权晨报 2026-12-09（快照 10:20 ET）

📊 市场环境

SPY $724.52 ｜ QQQ $653.69
VIX 20.83 ↓4.6%（5D +13.3%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 28.8（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-09 15:16） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-09 10:00　【高】成屋销售　预测 3.65 ｜ 实际 3.49 ｜ 前值 3.72　✅ 今日已公布
- 周三 12-09 14:00　【高】美联储利率决议　预测 4.25 ｜ 实际 4.25 ｜ 前值 4　✅ 今日已公布
- 周四 12-10 08:30　【高】Core Inflation Rate MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周四 12-10 08:30　【高】Core Inflation Rate YoY　预测 2.9 ｜ 实际 待公布 ｜ 前值 2.6
- 周四 12-10 08:30　【高】Inflation Rate MoM　预测 -0.1 ｜ 实际 待公布 ｜ 前值 0.4
- 周四 12-10 08:30　【高】Inflation Rate YoY　预测 3.7 ｜ 实际 待公布 ｜ 前值 3.7

🔍 重点速览
🔴 **事件差分**: 12-11（2D）ATM IV 160.0% vs 12-18 134.0%（差 +26.0pp），覆盖 成屋销售、美联储利率决议、Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-11 96C ΔOI +3,083（距现价 +4.2%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## NBIS---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
NBIS  昨收 92.54 → 今开 92.42（-0.1%） | 较昨收变动（含盘初走势） ｜ 今日高 97.50 ｜ 低 92.34

Options: P/C成交量 0.40 | OI比 0.73 | ATM IV 160.0% | Skew 11.5pp | Term 0.71 | ExpMove ±11.1%（近端） | Rank 94%
量化视角： IV 历史高位（Rank 94%，期权偏贵）｜期限结构倒挂（Term 0.71，近月 IV 高于远月）｜保护溢价显著（Skew 11.5pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.73）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.40×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.73×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-11（2D）±11.1% ｜ 12-18（9D）±17.5% ｜ 12-24（15D）±22.0% ｜ 12-31（22D）±23.8%
   ⇒ IV–VIX Spread: +139.2pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -4,867,710 | GEX Change vs 上次快照 -893,428 | Flip: Primary Flip: 97.17（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 555 / LOW 113 / INVALID 166
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 97.17（全链重定价，覆盖 100%）
最近结构参考: Flip 97（现价低于该位 5.2%）
量化视角： 负 Gamma（487万，无历史分位）｜负 Gamma 加深（89万）｜现价位于 Flip 下方 5.21%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 96（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 97（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 88.0P — Vol 5,343 | 最新价 $5.80 | OI 581→5335 (ΔOI +4754张) | ΔOI/Volume 89.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4754张（+818.2% vs前日OI），连续性待观察（方向未知）
12-11 96.0C — Vol 5,146 | 最新价 $3.80 | OI 38→3121 (ΔOI +3083张) | ΔOI/Volume 59.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3083张（+8113.2% vs前日OI），连续性待观察（方向未知）
12-11 115.0C — Vol 1,799 | 最新价 $0.37 | OI 2537→3945 (ΔOI +1408张) | ΔOI/Volume 78.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1408张（+55.5% vs前日OI），连续性待观察（方向未知）
12-11 100.0C — Vol 2,762 | 最新价 $2.45 | OI 1368→2476 (ΔOI +1108张) | ΔOI/Volume 40.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1108张（+81.0% vs前日OI），连续性待观察（方向未知）
12-11 69.0P — Vol 1,429 | 最新价 $0.19 | OI 60→1102 (ΔOI +1042张) | ΔOI/Volume 72.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1042张（+1736.7% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 11,395 张（Put 5,796 / Call 5,599），跨 2 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $3M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-11  C +15.3k / P +6.1k ｜ Activity HIGH ｜ 2D
12-18  C +4.4k / P +1.1k ｜ Activity HIGH ｜ 9D
12-24  C +0.5k / P +0.3k ｜ Activity MEDIUM △ ｜ 15D
12-31  C +0.5k / P +0.6k ｜ Activity MEDIUM △ ｜ 22D

📆 12-11 Forward Structure
存量OI: C 49.7k / P 36.4k，今日变化ΔOI: C +15.3k / P +6.1k，平值价格ATM: C $7.00 / P $3.20 ｜ ATM IV 160.0%，净 delta 敞口 596k shares
Top ΔOI: C 96 +3,083 ｜ C 115 +1,408 ｜ C 100 +1,108
仓位参考: Max Pain 96 ｜ Call Wall 96（+4.2%，弱）（OI 3.1k） ｜ Put Wall 100（+8.6%，弱）（OI 1.8k）
量化解读： 存量 Call 重｜ATM IV 160.0%｜历史 Rank 94%（近端代理）｜IV/RV 1.19×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 596,475 股

📆 12-18 Forward Structure
存量OI: C 172.3k / P 122.1k，今日变化ΔOI: C +4.4k / P +1.1k，平值价格ATM: C $10.00 / P $6.09 ｜ ATM IV 134.0%，净 delta 敞口 613k shares
Top ΔOI: P 88 +4,754 ｜ P 175 -2,834 ｜ P 170 -1,644
仓位参考: Max Pain 120 ｜ Call Wall 100（+8.6%，弱）（OI 5.4k） ｜ Put Wall 88（-4.5%，弱）（OI 5.3k）
量化解读： 存量 Call 重｜ATM IV 134.0%｜历史 Rank 94%（近端代理）｜IV/RV 1.00×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 612,819 股

12-24（MEDIUM △）Top ΔOI: 87P +70
12-24（MEDIUM △）仓位参考: Max Pain 110 ｜ Call Wall 100（+8.6%，弱）（OI 0.3k） ｜ Put Wall 100（+8.6%，弱）（OI 0.5k）

12-31（MEDIUM △）Top ΔOI: 110C +155
12-31（MEDIUM △）仓位参考: Max Pain 105 ｜ Call Wall 100（+8.6%，弱）（OI 0.4k） ｜ Put Wall 90（-2.3%，弱）（OI 0.4k）

📅 事件差分（观察，非因果）: 12-11（2D）ATM IV 160.0% vs 12-18 134.0%（差 +26.0pp）——覆盖 成屋销售、美联储利率决议、Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 1（? put_buy_confirmation）
验证状态: N=118 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=118）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-09/NBIS_morning.json