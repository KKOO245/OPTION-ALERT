# 期权晨报 2026-12-23（快照 10:21 ET）

📊 市场环境

SPY $734.46 ｜ QQQ $677.26
VIX 16.75 ↓1.5%（5D -34.1%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 48.7（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-23 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-23 08:30　【高】Personal Spending MoM　预测 0.3 ｜ 实际 0.4 ｜ 前值 0.2　✅ 今日已公布
- 周三 12-23 08:30　【高】PCE 物价 Price Index MoM　预测 0.2 ｜ 实际 0.2 ｜ 前值 0.3　✅ 今日已公布
- 周三 12-23 08:30　【高】Personal Income MoM　预测 0.3 ｜ 实际 0.3 ｜ 前值 0.8　✅ 今日已公布
- 周三 12-23 08:30　【高】GDP 增速 Rate QoQ Final　预测 4.3 ｜ 实际 4.3 ｜ 前值 2.2　✅ 今日已公布
- 周三 12-23 08:30　【高】耐用品订单 Orders MoM　预测 -0.6 ｜ 实际 -1.6 ｜ 前值 0.2　✅ 今日已公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-24 260P ΔOI +5,145（距现价 -2.1%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## IWM---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
IWM  昨收 265.58 → 今开 265.82（+0.1%） | 较昨收变动（含盘初走势） ｜ 今日高 266.69 ｜ 低 264.65

Options: P/C成交量 0.63 | OI比 1.05 | ATM IV 20.5% | Skew 1.4pp | Term 0.77 | ExpMove ±0.7%（近端） | Rank 27%
量化视角： IV 中性（Rank 27%）｜期限结构倒挂（Term 0.77，近月 IV 高于远月）｜保护溢价薄（Skew 1.4pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.63×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 1.05×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-24（1D）±0.7% ｜ 12-28（5D）±1.0% ｜ 12-29（6D）±1.2% ｜ 12-30（7D）±1.5%
   ⇒ IV–VIX Spread: +3.8pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -437,444,969 | GEX Change vs 上次快照 -33,069,863 | Flip: Primary Flip: 269.67（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 95%（带内） ｜ IV 有效性: VALID 1132 / LOW 252 / INVALID 2322
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 269.67（全链重定价，覆盖 95%）
Put Wall 250（弱结构｜现价高于该位 6.2%） | Call Wall 280（弱结构｜现价低于该位 5.2%）
最近结构参考: Flip 270（现价低于该位 1.5%）
量化视角： 负 Gamma（4.37亿，无历史分位）｜负 Gamma 加深（3307万）｜现价位于 Flip 下方 1.54%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 250（Put Wall，弱结构） / 265（MaxPain，仅结算参考）；上方 280（Call Wall，弱结构）。
• Gamma 区域：切换参考 270（全链重定价，覆盖 95%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 253.0P — Vol 62,131 | 最新价 $1.18 | OI 5590→66950 (ΔOI +61360张) | ΔOI/Volume 98.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增61360张（+1097.7% vs前日OI），连续性待观察（方向未知）
01-15 245.0P — Vol 18,520 | 最新价 $0.63 | OI 55112→67977 (ΔOI +12865张) | ΔOI/Volume 69.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增12865张（+23.3% vs前日OI），连续性待观察（方向未知）
12-31 263.0C — Vol 7,641 | 最新价 $4.35 | OI 447→8077 (ΔOI +7630张) | ΔOI/Volume 99.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7630张（+1706.9% vs前日OI），连续性待观察（方向未知）
12-31 263.0P — Vol 7,916 | 最新价 $1.44 | OI 3442→9733 (ΔOI +6291张) | ΔOI/Volume 79.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6291张（+182.8% vs前日OI），连续性待观察（方向未知）
12-24 260.0P — Vol 8,950 | 最新价 $0.07 | OI 10398→15543 (ΔOI +5145张) | ΔOI/Volume 57.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5145张（+49.5% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 93,291 张（Put 85,661 / Call 7,630），跨 3 个期限｜近端保护（3 档，距现价 ≤5%，权利金合计约 $8M，买/卖方向不可观测）｜多期限 Put 集中加仓呈尾部对冲特征（买/卖方向不可观测）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 27.1k / P 28.5k，今日成交量: C 103.0k / P 65.0k，平值价格ATM: C $0.34 / P $0.93 ｜ ATM IV 20.5%，预期波动 ±0.5%，Max Pain 265
Top ΔOI: P 265 +3,944 ｜ C 267 +3,216 ｜ C 268 +3,186

📆 Forward Expiration Structure

12-24  C +5.4k / P +10.3k ｜ Activity HIGH ｜ 1D
12-28  C +1.1k / P +1.1k ｜ Activity HIGH ｜ 5D
12-29  C +0.4k / P +1.6k ｜ Activity HIGH ｜ 6D
12-30  C +1.1k / P +1.7k ｜ Activity HIGH ｜ 7D

📆 12-24 Forward Structure
存量OI: C 81.9k / P 118.8k，今日变化ΔOI: C +5.4k / P +10.3k，平值价格ATM: C $0.68 / P $1.16 ｜ ATM IV 15.2%，净 delta 敞口 -17k shares
Top ΔOI: P 260 +5,145 ｜ P 264 +2,596 ｜ C 270 +1,887
仓位参考: Max Pain 265 ｜ Call Wall 291（+9.6%，弱）（OI 9.4k） ｜ Put Wall 260（-2.1%，弱）（OI 15.5k）
量化解读： 存量 Put 重｜ATM IV 15.2%｜历史 Rank 27%（近端代理）｜IV/RV 0.76×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 17,244 股

📆 12-28 Forward Structure
存量OI: C 7.8k / P 12.9k，今日变化ΔOI: C +1.1k / P +1.1k，平值价格ATM: C $1.22 / P $1.40 ｜ ATM IV 10.4%，净 delta 敞口 35k shares
Top ΔOI: P 265 +715 ｜ C 267 +420 ｜ C 262 +308
仓位参考: Max Pain 266 ｜ Call Wall 267（+0.6%，弱）（OI 1.2k） ｜ Put Wall 263（-1.0%，弱）（OI 2.1k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 10.4%｜历史 Rank 27%（近端代理）｜IV/RV 0.52×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 35,459 股

📆 12-29 Forward Structure
存量OI: C 9.2k / P 5.0k，今日变化ΔOI: C +0.4k / P +1.6k，平值价格ATM: C $1.59 / P $1.49 ｜ ATM IV 11.8%，净 delta 敞口 -20k shares
Top ΔOI: P 262 +1,007 ｜ P 254 +223 ｜ C 275 +178
仓位参考: Max Pain 262 ｜ Call Wall 276（+3.9%，弱）（OI 1.7k） ｜ Put Wall 262（-1.3%，弱）（OI 1.1k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 11.8%｜历史 Rank 27%（近端代理）｜IV/RV 0.58×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 19,623 股

📆 12-30 Forward Structure
存量OI: C 4.9k / P 5.0k，今日变化ΔOI: C +1.1k / P +1.7k，平值价格ATM: C $1.91 / P $2.03 ｜ ATM IV 12.8%，净 delta 敞口 13k shares
Top ΔOI: P 266 +507 ｜ P 248 +437 ｜ P 246 +430
仓位参考: Max Pain 266 ｜ Call Wall 267（+0.6%，弱）（OI 0.5k） ｜ Put Wall 266（+0.2%，弱）（OI 0.6k）
量化解读： 存量两侧均衡｜ATM IV 12.8%｜历史 Rank 27%（近端代理）｜IV/RV 0.63×（近似）｜净 delta 敞口 正 12,910 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 3 ｜ ? 1（? put_buy_confirmation）
验证状态: N=127 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=127）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-23/IWM_morning.json