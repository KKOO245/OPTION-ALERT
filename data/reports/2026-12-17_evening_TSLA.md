# 期权晚报 2026-12-17（快照 16:40 ET）

📊 市场环境

SPY $719.14 ｜ QQQ $667.39
VIX 20.38 ↓14.3%（5D -22.3%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 32.0（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-17 21:40） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周四 12-17 08:30　【高】新屋开工　预测 1.254 ｜ 实际 1.191 ｜ 前值 1.282　✅ 今日已公布
- 周四 12-17 08:30　【高】建筑许可 Prel　预测 1.31 ｜ 实际 1.191 ｜ 前值 1.295　✅ 今日已公布

🔍 重点速览
🔴 **事件差分**: 12-18（1D）ATM IV 69.4% vs 12-21 39.7%（差 +29.7pp），覆盖 新屋开工、建筑许可 Prel
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-18 380C ΔOI +3,185（距现价 +1.1%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## TSLA---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
TSLA: 今开 373.07 → 收盘 376.03（+0.8%） ｜ 今日高 381.11 ｜ 低 371.08 ｜ 昨收 363.56 → 收盘 376.03（+3.4%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.79 | OI比 0.92 | ATM IV 62.8% | Skew 2.2pp | Term 0.70 | ExpMove ±0.0%（近端） | Rank 73%
量化视角： IV 中性（Rank 73%）｜期限结构倒挂（Term 0.70，近月 IV 高于远月）｜保护溢价中性（Skew 2.2pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.79×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.92×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-18（1D）±0.0% ｜ 12-21（4D）±3.3% ｜ 12-23（6D）±4.5% ｜ 12-24（7D）±0.0%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 87,594,092 | GEX Change vs 上次快照 -18,630,234 | Flip: Primary Flip: 359.39（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 98%（带内） ｜ IV 有效性: VALID 1124 / LOW 374 / INVALID 1490
结构观察区: Primary Flip 359.39（全链重定价，覆盖 98%）
最近结构参考: Flip 359（现价高于该位 4.6%）
量化视角： 正 Gamma（8759万，无历史分位）｜正 Gamma 减弱（1863万）｜现价位于 Flip 上方 4.63%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 350（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 359（全链重定价，覆盖 98%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 380.0C — Vol 60,021 | 最新价 $2.76 | OI 12733→15918 (ΔOI +3185张) | ΔOI/Volume 5.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3185张（+25.0% vs前日OI），连续性待观察（方向未知）
12-18 330.0P — Vol 1,330 | 最新价 $0.03 | OI 10367→13515 (ΔOI +3148张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3148张（+30.4% vs前日OI），连续性待观察（方向未知）
12-18 325.0P — Vol 1,793 | 最新价 $0.02 | OI 5437→8038 (ΔOI +2601张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2601张（+47.8% vs前日OI），连续性待观察（方向未知）
12-21 380.0C — Vol 2,990 | 最新价 $4.40 | OI 438→2219 (ΔOI +1781张) | ΔOI/Volume 59.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1781张（+406.6% vs前日OI），连续性待观察（方向未知）
12-21 400.0C — Vol 3,891 | 最新价 $0.48 | OI 2069→3801 (ΔOI +1732张) | ΔOI/Volume 44.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1732张（+83.7% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 12,447 张（Put 5,749 / Call 6,698），跨 2 个期限｜远端彩票/名义（2 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-18  C +9.9k / P +10.3k ｜ Activity MEDIUM △ ｜ 1D
12-21  C +5.7k / P +4.3k ｜ Activity HIGH ｜ 4D
12-23  C +1.4k / P +1.0k ｜ Activity HIGH ｜ 6D
12-24  C +5.3k / P +6.0k ｜ Activity HIGH ｜ 7D

📆 12-18 Forward Structure
存量OI: C 599.7k / P 552.6k，今日变化ΔOI: C +9.9k / P +10.3k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 69.4%，净 delta 敞口 952k shares
Top ΔOI: P 410 -3,890 ｜ C 380 +3,185
仓位参考: Max Pain 350 ｜ Call Wall 400（+6.4%，弱）（OI 23.1k） ｜ Put Wall 350（-6.9%，弱）（OI 16.8k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 69.4%｜历史 Rank 73%（近端代理）｜IV/RV 1.33×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 951,542 股

📆 12-21 Forward Structure
存量OI: C 17.3k / P 12.1k，今日变化ΔOI: C +5.7k / P +4.3k，平值价格ATM: C $6.85 / P $5.71 ｜ ATM IV 39.7%，净 delta 敞口 130k shares
Top ΔOI: C 380 +1,781 ｜ C 400 +1,732
仓位参考: Max Pain 365 ｜ Call Wall 400（+6.4%）（OI 3.8k） ｜ Put Wall 350（-6.9%，弱）（OI 0.8k）
量化解读： 存量 Call 重｜ATM IV 39.7%｜历史 Rank 73%（近端代理）｜IV/RV 0.76×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 129,822 股

📆 12-23 Forward Structure
存量OI: C 7.2k / P 6.7k，今日变化ΔOI: C +1.4k / P +1.0k，平值价格ATM: C $9.20 / P $7.90 ｜ ATM IV 43.8%，净 delta 敞口 54k shares
Top ΔOI: C 370 +180 ｜ P 360 +147
仓位参考: Max Pain 365 ｜ Call Wall 400（+6.4%）（OI 1.6k） ｜ Put Wall 365（-2.9%，弱）（OI 0.6k）
量化解读： 存量两侧均衡｜ATM IV 43.8%｜历史 Rank 73%（近端代理）｜IV/RV 0.84×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 54,447 股

📆 12-24 Forward Structure
存量OI: C 74.5k / P 72.6k，今日变化ΔOI: C +5.3k / P +6.0k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 52.0%，净 delta 敞口 137k shares
Top ΔOI: C 380 +941
仓位参考: Max Pain 370 ｜ Call Wall 380（+1.1%）（OI 12.7k） ｜ Put Wall 370（-1.6%，弱）（OI 3.3k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 52.0%｜历史 Rank 73%（近端代理）｜IV/RV 0.99×（近似）｜净 delta 敞口 正 137,100 股

📅 事件差分（观察，非因果）: 12-18（1D）ATM IV 69.4% vs 12-21 39.7%（差 +29.7pp）——覆盖 新屋开工、建筑许可 Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-17/TSLA_evening.json