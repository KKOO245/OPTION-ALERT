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
🔴 **事件差分**: 12-18（1D）ATM IV 65.4% vs 12-21 46.6%（差 +18.8pp），覆盖 新屋开工、建筑许可 Prel
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-18 145P ΔOI +20,467（距现价 -4.9%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SPCX---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SPCX: 今开 148.55 → 收盘 152.41（+2.6%） ｜ 今日高 152.71 ｜ 低 145.71 ｜ 昨收 147.21 → 收盘 152.41（+3.5%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.78 | OI比 0.95 | ATM IV 65.4% | Skew 3.7pp | Term 0.92 | ExpMove ±2.8%（近端） | Rank 59%
量化视角： IV 中性（Rank 59%）｜期限结构正常（Term 0.92）｜保护溢价中性（Skew 3.7pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.78×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.95×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-18（1D）±2.8% ｜ 12-21（4D）±3.9% ｜ 12-23（6D）±5.1% ｜ 12-24（7D）±5.4%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 214,840,633 | GEX Change vs 上次快照 29,962,277 | Flip: Primary Flip: 142.01（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 97%（带内） ｜ IV 有效性: VALID 690 / LOW 214 / INVALID 1494
结构观察区: Primary Flip 142.01（全链重定价，覆盖 97%）
Call Wall 155（弱结构｜现价低于该位 1.7%）
最近结构参考: Call Wall 155（现价低于该位 1.7%）
量化视角： 正 Gamma（2.15亿，无历史分位）｜正 Gamma 增强（+2996万）｜现价位于 Flip 上方 7.33%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 145（MaxPain，仅结算参考）；上方 155（Call Wall，弱结构）。
• Gamma 区域：切换参考 142（全链重定价，覆盖 97%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 145.0P — Vol 9,751 | 最新价 $0.28 | OI 17106→37573 (ΔOI +20467张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增20467张（+119.7% vs前日OI），连续性待观察（方向未知）
01-15 135.0P — Vol 3,019 | 最新价 $2.16 | OI 14344→24332 (ΔOI +9988张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9988张（+69.6% vs前日OI），连续性待观察（方向未知）
12-18 157.5C — Vol 15,219 | 最新价 $0.48 | OI 14693→23408 (ΔOI +8715张) | ΔOI/Volume 57.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8715张（+59.3% vs前日OI），连续性待观察（方向未知）
12-18 90.0P — Vol 2 | 最新价 $0.01 | OI 11059→17629 (ΔOI +6570张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6570张（+59.4% vs前日OI），连续性待观察（方向未知）
01-15 130.0P — Vol 5,835 | 最新价 $1.42 | OI 25917→32281 (ΔOI +6364张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6364张（+24.6% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 52,104 张（Put 43,389 / Call 8,715），跨 2 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $3M，买/卖方向不可观测）｜远端彩票/名义（3 档，距现价 >10%，价 ≤$0.05）｜多期限 Put 集中加仓呈尾部对冲特征（买/卖方向不可观测）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-18  C +26.4k / P +30.5k ｜ Activity MEDIUM △ ｜ 1D
12-21  C +5.2k / P +3.1k ｜ Activity HIGH ｜ 4D
12-23  C +1.9k / P +2.7k ｜ Activity HIGH ｜ 6D
12-24  C +2.6k / P +5.7k ｜ Activity HIGH ｜ 7D

📆 12-18 Forward Structure
存量OI: C 722.4k / P 682.9k，今日变化ΔOI: C +26.4k / P +30.5k，平值价格ATM: C $2.05 / P $2.15 ｜ ATM IV 65.4%，净 delta 敞口 1.1M shares
Top ΔOI: P 145 +20,467 ｜ C 157 +8,715
仓位参考: Max Pain 145 ｜ Call Wall 160（+5.0%，弱）（OI 58.3k） ｜ Put Wall 145（-4.9%，弱）（OI 37.6k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 65.4%｜历史 Rank 59%（近端代理）｜IV/RV 1.73×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 1,050,961 股

📆 12-21 Forward Structure
存量OI: C 44.8k / P 11.1k，今日变化ΔOI: C +5.2k / P +3.1k，平值价格ATM: C $2.91 / P $3.05 ｜ ATM IV 46.6%，净 delta 敞口 196k shares
Top ΔOI: C 152 +1,469 ｜ C 160 +1,074 ｜ C 150 +502
仓位参考: Max Pain 139 ｜ Call Wall 155（+1.7%）（OI 20.8k） ｜ Put Wall 144（-5.5%，弱）（OI 0.9k）
量化解读： 存量 Call 重｜ATM IV 46.6%｜历史 Rank 59%（近端代理）｜IV/RV 1.23×（近似）｜净 delta 敞口 正 196,163 股

📆 12-23 Forward Structure
存量OI: C 6.6k / P 12.7k，今日变化ΔOI: C +1.9k / P +2.7k，平值价格ATM: C $3.65 / P $4.17 ｜ ATM IV 48.2%，净 delta 敞口 59k shares
Top ΔOI: C 155 +432 ｜ P 140 +234
仓位参考: Max Pain 148 ｜ Call Wall 155（+1.7%，弱）（OI 1.0k） ｜ Put Wall 145（-4.9%）（OI 4.8k）
量化解读： 存量 Put 重｜ATM IV 48.2%｜历史 Rank 59%（近端代理）｜IV/RV 1.27×（近似）｜净 delta 敞口 正 59,261 股

📆 12-24 Forward Structure
存量OI: C 80.3k / P 45.7k，今日变化ΔOI: C +2.6k / P +5.7k，平值价格ATM: C $4.05 / P $4.15 ｜ ATM IV 48.6%，净 delta 敞口 55k shares
Top ΔOI: P 137 +1,077 ｜ P 142 +554
仓位参考: Max Pain 140 ｜ Call Wall 160（+5.0%，弱）（OI 11.9k） ｜ Put Wall 140（-8.1%）（OI 8.5k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 48.6%｜历史 Rank 59%（近端代理）｜IV/RV 1.28×（近似）｜净 delta 敞口 正 55,084 股

📅 事件差分（观察，非因果）: 12-18（1D）ATM IV 65.4% vs 12-21 46.6%（差 +18.8pp）——覆盖 新屋开工、建筑许可 Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-17/SPCX_evening.json