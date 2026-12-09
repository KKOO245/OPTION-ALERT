# 期权晨报 2026-12-09（快照 10:20 ET）

📊 市场环境

SPY $724.52 ｜ QQQ $653.69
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
🟡 **近现价集中开仓**: 12-11 185C ΔOI +5,248（距现价 +0.6%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **Flip 状态**: CONDITIONAL（Candidates: 168.0）｜ Primary: N/A
   ⇒ Top-3 近似 + 有效覆盖待盘点，Gamma 层不作方向/强度解读


## PLTR---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
PLTR  昨收 184.42 → 今开 182.93（-0.8%） | 较昨收变动（含盘初走势） ｜ 今日高 188.80 ｜ 低 181.74

Options: P/C成交量 0.48 | OI比 0.58 | ATM IV 64.2% | Skew 6.5pp | Term 0.79 | ExpMove ±4.7%（近端） | Rank 70%
量化视角： IV 中性（Rank 70%）｜期限结构倒挂（Term 0.79，近月 IV 高于远月）｜保护溢价显著（Skew 6.5pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.58）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.48×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.58×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-11（2D）±4.7% ｜ 12-18（9D）±7.5% ｜ 12-24（15D）±9.1% ｜ 12-31（22D）±10.3%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 73,084,023 | GEX Change vs 上次快照 -4,986,873 | Flip: Candidates 167.97 ｜ Primary: N/A（CONDITIONAL）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 50%（带内） ｜ IV 有效性: VALID 0 / LOW 681 / INVALID 177
结构观察区: ≈168（全链重定价，覆盖 50%，CONDITIONAL）
Call Wall 200（弱结构｜现价低于该位 8.1%）
最近结构参考: Call Wall 200（现价低于该位 8.1%）
量化视角： 正 Gamma（7308万，无历史分位）｜正 Gamma 减弱（499万）｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 175（MaxPain，仅结算参考）；上方 200（Call Wall，弱结构）。
• Gamma 区域：切换参考 168（全链重定价，覆盖 50%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 197.5C — Vol 2,255 | 最新价 $0.54 | OI 282→8080 (ΔOI +7798张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7798张（+2765.2% vs前日OI），连续性待观察（方向未知）
12-11 185.0C — Vol 10,432 | 最新价 $4.07 | OI 9728→14976 (ΔOI +5248张) | ΔOI/Volume 50.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5248张（+54.0% vs前日OI），连续性待观察（方向未知）
12-11 195.0C — Vol 5,543 | 最新价 $0.83 | OI 9568→13992 (ΔOI +4424张) | ΔOI/Volume 79.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4424张（+46.2% vs前日OI），连续性待观察（方向未知）
12-11 190.0C — Vol 10,587 | 最新价 $2.02 | OI 9519→11380 (ΔOI +1861张) | ΔOI/Volume 17.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1861张（+19.6% vs前日OI），连续性待观察（方向未知）
12-18 105.0P — Vol 801 | 最新价 $0.04 | OI 11011→12397 (ΔOI +1386张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增1386张（+12.6% vs前日OI），值得跟踪（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 20,717 张（Put 1,386 / Call 19,331），跨 2 个期限｜远端彩票/名义（1 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-11  C +25.4k / P +10.4k ｜ Activity HIGH ｜ 2D
12-18  C -7.2k / P +3.6k ｜ Activity HIGH ｜ 9D
12-24  C +1.3k / P +1.3k ｜ Activity HIGH ｜ 15D
12-31  C +1.5k / P +0.5k ｜ Activity HIGH ｜ 22D

📆 12-11 Forward Structure
存量OI: C 91.5k / P 53.4k，今日变化ΔOI: C +25.4k / P +10.4k，平值价格ATM: C $4.07 / P $4.60 ｜ ATM IV 64.2%，净 delta 敞口 404k shares
Top ΔOI: C 197 +7,798 ｜ C 185 +5,248 ｜ C 195 +4,424
仓位参考: Max Pain 175 ｜ Call Wall 185（+0.6%，弱）（OI 15.0k） ｜ Put Wall 170（-7.6%，弱）（OI 5.9k）
量化解读： 存量 Call 重｜ATM IV 64.2%｜历史 Rank 70%（近端代理）｜IV/RV 1.09×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 403,929 股

📆 12-18 Forward Structure
存量OI: C 266.5k / P 280.7k，今日变化ΔOI: C -7.2k / P +3.6k，平值价格ATM: C $6.85 / P $7.00 ｜ ATM IV 57.2%，净 delta 敞口 -753k shares
Top ΔOI: C 165 -5,650 ｜ C 185 -4,720
仓位参考: Max Pain 140 ｜ Call Wall 200（+8.8%，弱）（OI 13.8k） ｜ Put Wall 170（-7.6%，弱）（OI 6.3k）
量化解读： 存量两侧均衡｜ATM IV 57.2%｜历史 Rank 70%（近端代理）｜IV/RV 0.97×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 753,447 股

📆 12-24 Forward Structure
存量OI: C 12.7k / P 7.8k，今日变化ΔOI: C +1.3k / P +1.3k，平值价格ATM: C $8.56 / P $8.20 ｜ ATM IV 54.3%，净 delta 敞口 11k shares
Top ΔOI: C 187 +203
仓位参考: Max Pain 165 ｜ Call Wall 200（+8.8%）（OI 2.3k） ｜ Put Wall 170（-7.6%，弱）（OI 0.4k）
量化解读： 存量 Call 重｜ATM IV 54.3%｜历史 Rank 70%（近端代理）｜IV/RV 0.92×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 10,554 股

📆 12-31 Forward Structure
存量OI: C 15.1k / P 9.7k，今日变化ΔOI: C +1.5k / P +0.5k，平值价格ATM: C $9.56 / P $9.42 ｜ ATM IV 51.9%，净 delta 敞口 27k shares
Top ΔOI: C 190 +263 ｜ C 200 +247
仓位参考: Max Pain 170 ｜ Call Wall 200（+8.8%，弱）（OI 2.0k） ｜ Put Wall 170（-7.6%，弱）（OI 1.4k）
量化解读： 存量 Call 重｜ATM IV 51.9%｜历史 Rank 70%（近端代理）｜IV/RV 0.88×（近似）｜净 delta 敞口 正 27,142 股

📅 事件差分（观察，非因果）: 12-11（2D）ATM IV 64.2% vs 12-18 57.2%（差 +7.0pp）——覆盖 成屋销售、美联储利率决议、Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-09/PLTR_morning.json