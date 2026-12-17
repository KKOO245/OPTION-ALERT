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
🟡 **近现价集中开仓**: 12-18 270P ΔOI -40,727（距现价 +1.9%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## IWM---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
IWM: 今开 260.53 → 收盘 264.92（+1.7%） ｜ 今日高 264.93 ｜ 低 260.26 ｜ 昨收 258.54 → 收盘 264.92（+2.5%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.62 | OI比 0.86 | ATM IV 23.5% | Skew 5.9pp | Term 0.80 | ExpMove ±0.0%（近端） | Rank 35%
量化视角： IV 中性（Rank 35%）｜期限结构倒挂（Term 0.80，近月 IV 高于远月）｜保护溢价中性（Skew 5.9pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.62×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.86×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-18（1D）±0.0% ｜ 12-21（4D）±1.3% ｜ 12-22（5D）±1.7% ｜ 12-23（6D）±1.9%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -1,089,206,883 | GEX Change vs 上次快照 277,451,257 | Flip: Primary Flip: 270.20（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 93%（带内） ｜ IV 有效性: VALID 1217 / LOW 242 / INVALID 2193
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 270.20（全链重定价，覆盖 93%）
Put Wall 250（弱结构｜现价高于该位 6.0%）
最近结构参考: Flip 270（现价低于该位 2.0%）
量化视角： 负 Gamma（10.89亿，无历史分位）｜负 Gamma 缓解（+2.77亿）｜现价位于 Flip 下方 1.95%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 250（Put Wall，弱结构） / 259（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 270（全链重定价，覆盖 93%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 247.0P — Vol 56 | 最新价 $1.37 | OI 4632→39024 (ΔOI +34392张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增34392张（+742.5% vs前日OI），连续性待观察（方向未知）
01-15 246.0P — Vol 36,492 | 最新价 $1.29 | OI 16981→40885 (ΔOI +23904张) | ΔOI/Volume 65.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增23904张（+140.8% vs前日OI），连续性待观察（方向未知）
12-18 265.0C — Vol 41,179 | 最新价 $1.31 | OI 30367→45292 (ΔOI +14925张) | ΔOI/Volume 36.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增14925张（+49.1% vs前日OI），连续性待观察（方向未知）
12-18 251.0P — Vol 16,197 | 最新价 $0.04 | OI 23489→34028 (ΔOI +10539张) | ΔOI/Volume 65.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增10539张（+44.9% vs前日OI），连续性待观察（方向未知）
01-15 245.0P — Vol 2,878 | 最新价 $1.08 | OI 42761→52208 (ΔOI +9447张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9447张（+22.1% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 93,207 张（Put 78,282 / Call 14,925），跨 2 个期限｜有实质成本保护 3 档（权利金 >$1，买/卖方向不可观测）｜彩票/名义 1 档（价 ≤$0.05）｜多期限 Put 集中加仓呈尾部对冲特征（买/卖方向不可观测）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-18  C +45.9k / P -87.0k ｜ Activity HIGH ｜ 1D
12-21  C +1.6k / P +1.8k ｜ Activity HIGH ｜ 4D
12-22  C +0.7k / P +0.2k ｜ Activity HIGH ｜ 5D
12-23  C +1.6k / P +2.4k ｜ Activity HIGH ｜ 6D

📆 12-18 Forward Structure
存量OI: C 1060.6k / P 2215.6k，今日变化ΔOI: C +45.9k / P -87.0k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 24.9%，净 delta 敞口 10.0M shares
Top ΔOI: P 270 -40,727 ｜ C 265 +14,925 ｜ P 251 +10,539
仓位参考: Max Pain 267 ｜ Call Wall 290（+9.5%，弱）（OI 59.2k） ｜ Put Wall 260（-1.9%，弱）（OI 106.5k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 24.9%｜历史 Rank 35%（近端代理）｜IV/RV 1.37×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 9,994,573 股

📆 12-21 Forward Structure
存量OI: C 11.0k / P 22.3k，今日变化ΔOI: C +1.6k / P +1.8k，平值价格ATM: C $1.76 / P $1.77 ｜ ATM IV 16.5%，净 delta 敞口 77k shares
Top ΔOI: P 251 +963 ｜ C 265 +363 ｜ P 255 +291
仓位参考: Max Pain 260 ｜ Call Wall 265（+0.0%，弱）（OI 1.0k） ｜ Put Wall 250（-5.6%）（OI 8.7k）
量化解读： 存量 Put 重｜ATM IV 16.5%｜历史 Rank 35%（近端代理）｜IV/RV 0.91×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 77,374 股

📆 12-22 Forward Structure
存量OI: C 7.0k / P 11.5k，今日变化ΔOI: C +0.7k / P +0.2k，平值价格ATM: C $2.27 / P $2.23 ｜ ATM IV 17.4%，净 delta 敞口 57k shares
Top ΔOI: P 272 -201 ｜ C 265 +178 ｜ P 258 +156
仓位参考: Max Pain 261 ｜ Call Wall 274（+3.4%，弱）（OI 0.6k） ｜ Put Wall 250（-5.6%，弱）（OI 2.4k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 17.4%｜历史 Rank 35%（近端代理）｜IV/RV 0.96×（近似）｜净 delta 敞口 正 56,936 股

📆 12-23 Forward Structure
存量OI: C 6.5k / P 7.6k，今日变化ΔOI: C +1.6k / P +2.4k，平值价格ATM: C $2.58 / P $2.56 ｜ ATM IV 18.1%，净 delta 敞口 66k shares
Top ΔOI: C 270 +487 ｜ P 251 +261
仓位参考: Max Pain 259 ｜ Call Wall 266（+0.4%，弱）（OI 0.7k） ｜ Put Wall 247.5（-6.6%，弱）（OI 0.5k）
量化解读： 存量两侧均衡｜ATM IV 18.1%｜历史 Rank 35%（近端代理）｜IV/RV 1.00×（近似）｜净 delta 敞口 正 66,268 股

📅 事件差分（观察，非因果）: 12-18（1D）ATM IV 24.9% vs 12-21 16.5%（差 +8.4pp）——覆盖 新屋开工、建筑许可 Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-17/IWM_evening.json