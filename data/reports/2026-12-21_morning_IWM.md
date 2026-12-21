# 期权晨报 2026-12-21（快照 10:21 ET）

📊 市场环境

SPY $730.60 ｜ QQQ $675.47
VIX 17.79 ↑2.3%（5D -27.7%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 40.3（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-21 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-23 08:30　【高】Personal Spending MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】PCE 物价 Price Index MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】Personal Income MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.7
- 周三 12-23 08:30　【高】GDP 增速 Rate QoQ Final　预测 4.3 ｜ 实际 待公布 ｜ 前值 2.2
- 周三 12-23 08:30　【高】耐用品订单 Orders MoM　预测 -0.6 ｜ 实际 待公布 ｜ 前值 0.2

🔍 重点速览
🟡 **近现价集中开仓**: 12-22 268C ΔOI +649（距现价 +0.7%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-28 263P ΔOI +1,953 占该期限总 OI 12.4%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## IWM---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
IWM  昨收 266.81 → 今开 267.46（+0.2%） | 较昨收变动（含盘初走势） ｜ 今日高 268.35 ｜ 低 265.83

Options: P/C成交量 1.21 | OI比 1.59 | ATM IV 22.1% | Skew 1.7pp | Term 0.76 | ExpMove ±0.8%（近端） | Rank 33%
量化视角： IV 中性（Rank 33%）｜期限结构倒挂（Term 0.76，近月 IV 高于远月）｜保护溢价薄（Skew 1.7pp）｜当日成交偏 Put（P/C量 1.21）——观察点，非方向信号
   ⇒ Put/Call Volume: 1.21×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 1.59×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 12-22（1D）±0.8% ｜ 12-23（2D）±1.0% ｜ 12-24（3D）±1.2% ｜ 12-28（7D）±1.9%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -336,231,558 | GEX Change vs 上次快照 -107,529,053 | Flip: Primary Flip: 271.13（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 98%（带内） ｜ IV 有效性: VALID 1222 / LOW 247 / INVALID 2247
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 271.13（全链重定价，覆盖 98%）
Put Wall 250（弱结构｜现价高于该位 6.5%） | Call Wall 290（弱结构｜现价低于该位 8.2%）
最近结构参考: Flip 271（现价低于该位 1.8%）
量化视角： 负 Gamma（3.36亿，无历史分位）｜负 Gamma 加深（1.08亿）｜现价位于 Flip 下方 1.83%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 250（Put Wall，弱结构） / 265（MaxPain，仅结算参考）；上方 290（Call Wall，弱结构）。
• Gamma 区域：切换参考 271（全链重定价，覆盖 98%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 254.0P — Vol 56,252 | 最新价 $1.35 | OI 512→56288 (ΔOI +55776张) | ΔOI/Volume 99.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增55776张（+10893.8% vs前日OI），连续性待观察（方向未知）
01-15 255.0P — Vol 52,335 | 最新价 $1.44 | OI 104397→122300 (ΔOI +17903张) | ΔOI/Volume 34.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增17903张（+17.1% vs前日OI），连续性待观察（方向未知）
12-31 260.0P — Vol 9,989 | 最新价 $0.88 | OI 29381→37226 (ΔOI +7845张) | ΔOI/Volume 78.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7845张（+26.7% vs前日OI），连续性待观察（方向未知）
12-24 253.0P — Vol 7,331 | 最新价 $0.03 | OI 1049→8036 (ΔOI +6987张) | ΔOI/Volume 95.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6987张（+666.1% vs前日OI），连续性待观察（方向未知）
01-15 270.0C — Vol 10,438 | 最新价 $3.49 | OI 15539→22420 (ΔOI +6881张) | ΔOI/Volume 65.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6881张（+44.3% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 95,392 张（Put 88,511 / Call 6,881），跨 3 个期限｜近端保护（4 档，距现价 ≤5%，权利金合计约 $10M，买/卖方向不可观测）｜彩票/名义 1 档（价 ≤$0.05）｜多期限 Put 集中加仓呈尾部对冲特征（买/卖方向不可观测）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 24.4k / P 38.8k，今日成交量: C 85.3k / P 103.5k，平值价格ATM: C $0.71 / P $0.58 ｜ ATM IV 22.1%，预期波动 ±0.5%，Max Pain 265
Top ΔOI: P 267 +2,509 ｜ P 266 +2,328 ｜ P 265 +2,179

📆 Forward Expiration Structure

12-22  C +5.6k / P +1.7k ｜ Activity HIGH ｜ 1D
12-23  C +1.7k / P +1.7k ｜ Activity HIGH ｜ 2D
12-24  C +9.4k / P +7.1k ｜ Activity HIGH ｜ 3D
12-28  C +3.1k / P +6.0k ｜ Activity HIGH ｜ 7D

📆 12-22 Forward Structure
存量OI: C 13.5k / P 11.3k，今日变化ΔOI: C +5.6k / P +1.7k，平值价格ATM: C $1.19 / P $0.99 ｜ ATM IV 17.6%，净 delta 敞口 24k shares
Top ΔOI: C 286 +1,279 ｜ C 285 +937 ｜ C 268 +649
仓位参考: Max Pain 264 ｜ Call Wall 286（+7.5%，弱）（OI 1.3k） ｜ Put Wall 250（-6.1%，弱）（OI 0.9k）
量化解读： 存量 Call 重｜ATM IV 17.6%｜历史 Rank 33%（近端代理）｜IV/RV 0.83×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 23,759 股

📆 12-23 Forward Structure
存量OI: C 11.0k / P 10.2k，今日变化ΔOI: C +1.7k / P +1.7k，平值价格ATM: C $1.51 / P $1.27 ｜ ATM IV 16.7%，净 delta 敞口 -37k shares
Top ΔOI: P 267 +565 ｜ P 266 +397 ｜ C 268 +395
仓位参考: Max Pain 262 ｜ Call Wall 265（-0.4%）（OI 1.9k） ｜ Put Wall 267（+0.3%，弱）（OI 0.6k）
量化解读： 存量两侧均衡｜ATM IV 16.7%｜历史 Rank 33%（近端代理）｜IV/RV 0.79×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 36,661 股

📆 12-24 Forward Structure
存量OI: C 68.5k / P 106.9k，今日变化ΔOI: C +9.4k / P +7.1k，平值价格ATM: C $1.77 / P $1.41 ｜ ATM IV 15.9%，净 delta 敞口 -283k shares
Top ΔOI: P 259 -7,940 ｜ P 249 -7,857 ｜ P 253 +6,987
仓位参考: Max Pain 264 ｜ Call Wall 291（+9.3%，弱）（OI 9.4k） ｜ Put Wall 260（-2.3%，弱）（OI 11.8k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 15.9%｜历史 Rank 33%（近端代理）｜IV/RV 0.75×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 282,557 股

📆 12-28 Forward Structure
存量OI: C 5.6k / P 10.1k，今日变化ΔOI: C +3.1k / P +6.0k，平值价格ATM: C $3.29 / P $1.69 ｜ ATM IV 12.8%，净 delta 敞口 -109k shares
Top ΔOI: P 263 +1,953 ｜ P 264 +1,282 ｜ P 266 +1,009
仓位参考: Max Pain 266 ｜ Call Wall 270（+1.4%，弱）（OI 0.8k） ｜ Put Wall 263（-1.2%，弱）（OI 2.0k）
量化解读： 存量 Put 重｜ATM IV 12.8%｜历史 Rank 33%（近端代理）｜IV/RV 0.61×（近似）｜净 delta 敞口 负 108,607 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-21/IWM_morning.json