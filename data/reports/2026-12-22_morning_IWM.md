# 期权晨报 2026-12-22（快照 10:20 ET）

📊 市场环境

SPY $728.38 ｜ QQQ $667.60
VIX 17.99 ↑5.8%（5D -29.2%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 44.1（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-22 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-23 08:30　【高】Personal Spending MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】PCE 物价 Price Index MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】Personal Income MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.7
- 周三 12-23 08:30　【高】GDP 增速 Rate QoQ Final　预测 4.3 ｜ 实际 待公布 ｜ 前值 2.2
- 周三 12-23 08:30　【高】耐用品订单 Orders MoM　预测 -0.6 ｜ 实际 待公布 ｜ 前值 0.2

🔍 重点速览
🟡 **近现价集中开仓**: 12-23 265C ΔOI +2,517（距现价 -0.2%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## IWM---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
IWM  昨收 267.59 → 今开 266.96（-0.2%） | 较昨收变动（含盘初走势） ｜ 今日高 267.21 ｜ 低 265.41

Options: P/C成交量 2.37 | OI比 0.98 | ATM IV 22.3% | Skew 2.3pp | Term 0.73 | ExpMove ±0.8%（近端） | Rank 34%
量化视角： IV 中性（Rank 34%）｜期限结构倒挂（Term 0.73，近月 IV 高于远月）｜保护溢价中性（Skew 2.3pp）｜当日成交偏 Put（P/C量 2.37）——观察点，非方向信号
   ⇒ Put/Call Volume: 2.37×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 0.98×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-23（1D）±0.8% ｜ 12-24（2D）±1.0% ｜ 12-28（6D）±1.3% ｜ 12-29（7D）±1.4%
   ⇒ IV–VIX Spread: +4.3pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -403,934,499 | GEX Change vs 上次快照 -173,139,819 | Flip: Primary Flip: 270.74（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 97%（带内） ｜ IV 有效性: VALID 1210 / LOW 232 / INVALID 2270
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 270.74（全链重定价，覆盖 97%）
Put Wall 250（弱结构｜现价高于该位 6.2%） | Call Wall 280（弱结构｜现价低于该位 5.1%）
最近结构参考: Flip 271（现价低于该位 1.9%）
量化视角： 负 Gamma（4.04亿，无历史分位）｜负 Gamma 加深（1.73亿）｜现价位于 Flip 下方 1.90%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 250（Put Wall，弱结构）；上方 266（MaxPain，仅结算参考） / 280（Call Wall，弱结构）。
• Gamma 区域：切换参考 271（全链重定价，覆盖 97%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 262.0P — Vol 36,257 | 最新价 $2.32 | OI 1385→36784 (ΔOI +35399张) | ΔOI/Volume 97.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增35399张（+2555.9% vs前日OI），连续性待观察（方向未知）
12-31 260.0P — Vol 17,368 | 最新价 $0.53 | OI 37226→46298 (ΔOI +9072张) | ΔOI/Volume 52.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9072张（+24.4% vs前日OI），连续性待观察（方向未知）
01-15 250.0P — Vol 21,410 | 最新价 $0.76 | OI 135045→140124 (ΔOI +5079张) | ΔOI/Volume 23.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5079张（+3.8% vs前日OI），连续性待观察（方向未知）
01-15 245.0P — Vol 9,552 | 最新价 $0.51 | OI 50121→55112 (ΔOI +4991张) | ΔOI/Volume 52.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4991张（+10.0% vs前日OI），连续性待观察（方向未知）
12-31 250.0P — Vol 13,247 | 最新价 $0.11 | OI 36062→40940 (ΔOI +4878张) | ΔOI/Volume 36.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4878张（+13.5% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 59,419 张（Put 59,419 / Call 0），跨 2 个期限｜近端保护（2 档，距现价 ≤5%，权利金合计约 $8M，买/卖方向不可观测）｜多期限 Put 集中加仓呈尾部对冲特征（买/卖方向不可观测）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 23.3k / P 22.9k，今日成交量: C 58.1k / P 137.5k，平值价格ATM: C $0.41 / P $0.93 ｜ ATM IV 22.3%，预期波动 ±0.5%，Max Pain 266
Top ΔOI: P 266 +3,568 ｜ P 265 +2,603 ｜ C 269 +2,391

📆 Forward Expiration Structure

12-23  C +5.7k / P +3.2k ｜ Activity HIGH ｜ 1D
12-24  C +8.1k / P +1.6k ｜ Activity HIGH ｜ 2D
12-28  C +1.1k / P +1.7k ｜ Activity HIGH ｜ 6D
12-29  C +1.3k / P +0.7k ｜ Activity HIGH ｜ 7D

📆 12-23 Forward Structure
存量OI: C 16.7k / P 13.4k，今日变化ΔOI: C +5.7k / P +3.2k，平值价格ATM: C $0.88 / P $1.38 ｜ ATM IV 18.0%，净 delta 敞口 54k shares
Top ΔOI: C 265 +2,517 ｜ C 266 +1,640 ｜ P 267 +1,112
仓位参考: Max Pain 265 ｜ Call Wall 265（-0.2%）（OI 4.4k） ｜ Put Wall 267（+0.5%，弱）（OI 1.7k）
量化解读： 存量 Call 重｜ATM IV 18.0%｜历史 Rank 34%（近端代理）｜IV/RV 0.90×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 54,352 股

📆 12-24 Forward Structure
存量OI: C 76.6k / P 108.5k，今日变化ΔOI: C +8.1k / P +1.6k，平值价格ATM: C $1.18 / P $1.51 ｜ ATM IV 16.3%，净 delta 敞口 -236k shares
Top ΔOI: C 273 +3,385 ｜ P 253 -2,281 ｜ P 263 -2,101
仓位参考: Max Pain 265 ｜ Call Wall 291（+9.6%，弱）（OI 9.4k） ｜ Put Wall 260（-2.1%，弱）（OI 10.4k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 16.3%｜历史 Rank 34%（近端代理）｜IV/RV 0.81×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 236,305 股

📆 12-28 Forward Structure
存量OI: C 6.7k / P 11.9k，今日变化ΔOI: C +1.1k / P +1.7k，平值价格ATM: C $1.72 / P $1.85 ｜ ATM IV 12.3%，净 delta 敞口 -57k shares
Top ΔOI: P 269 +345 ｜ C 275 +317 ｜ P 242 +284
仓位参考: Max Pain 266 ｜ Call Wall 270（+1.7%，弱）（OI 0.9k） ｜ Put Wall 263（-1.0%，弱）（OI 2.1k）
量化解读： 存量 Put 重｜ATM IV 12.3%｜历史 Rank 34%（近端代理）｜IV/RV 0.61×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 56,603 股

📆 12-29 Forward Structure
存量OI: C 8.8k / P 3.4k，今日变化ΔOI: C +1.3k / P +0.7k，平值价格ATM: C $1.97 / P $1.89 ｜ ATM IV 13.2%，净 delta 敞口 -11k shares
Top ΔOI: C 272 +325 ｜ C 275 +293 ｜ P 267 +245
仓位参考: Max Pain 262 ｜ Call Wall 276（+3.9%，弱）（OI 1.7k） ｜ Put Wall 240（-9.6%）（OI 0.9k）
量化解读： 存量 Call 重｜ATM IV 13.2%｜历史 Rank 34%（近端代理）｜IV/RV 0.66×（近似）｜净 delta 敞口 负 10,532 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 3 ｜ ? 1（? put_buy_confirmation）
验证状态: N=125 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=125）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-22/IWM_morning.json