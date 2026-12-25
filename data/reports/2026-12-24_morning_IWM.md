# 期权晨报 2026-12-24（快照 10:20 ET）

📊 市场环境

SPY $740.23 ｜ QQQ $680.84
VIX 15.22 ↓2.9%（5D -25.3%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 54.3（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-24 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-28 266C ΔOI +877（距现价 -0.9%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## IWM---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
IWM  昨收 266.77 → 今开 267.55（+0.3%） | 较昨收变动（含盘初走势） ｜ 今日高 268.74 ｜ 低 266.73

Options: P/C成交量 0.42 | OI比 1.43 | ATM IV 16.9% | Skew 1.0pp | Term 0.85 | ExpMove ±0.7%（近端） | Rank 13%
量化视角： IV 历史低位（Rank 13%，期权偏便宜）｜期限结构倒挂（Term 0.85，近月 IV 高于远月）｜保护溢价薄（Skew 1.0pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.42×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 1.43×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 12-28（4D）±0.7% ｜ 12-29（5D）±0.9% ｜ 12-30（6D）±1.2% ｜ 12-31（7D）±1.4%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -199,033,202 | GEX Change vs 上次快照 171,646,821 | Flip: Primary Flip: 270.87（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 95%（带内） ｜ IV 有效性: VALID 1011 / LOW 265 / INVALID 2418
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 270.87（全链重定价，覆盖 95%）
Put Wall 250（弱结构｜现价高于该位 7.3%） | Call Wall 280（弱结构｜现价低于该位 4.2%）
最近结构参考: Flip 271（现价低于该位 0.9%）
量化视角： 负 Gamma（1.99亿，无历史分位）｜负 Gamma 缓解（+1.72亿）｜现价位于 Flip 下方 0.94%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 250（Put Wall，弱结构） / 265（MaxPain，仅结算参考）；上方 280（Call Wall，弱结构）。
• Gamma 区域：切换参考 271（全链重定价，覆盖 95%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-24 264.0P — Vol 28,348 | 最新价 $0.06 | OI 8350→21052 (ΔOI +12702张) | ΔOI/Volume 44.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增12702张（+152.1% vs前日OI），连续性待观察（方向未知）
01-08 252.0P — Vol 9,810 | 最新价 $0.34 | OI 346→10026 (ΔOI +9680张) | ΔOI/Volume 98.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9680张（+2797.7% vs前日OI），连续性待观察（方向未知）
01-08 262.5P — Vol 9,701 | 最新价 $1.44 | OI 420→9601 (ΔOI +9181张) | ΔOI/Volume 94.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9181张（+2185.9% vs前日OI），连续性待观察（方向未知）
01-15 253.0P — Vol 8,081 | 最新价 $0.82 | OI 66950→74601 (ΔOI +7651张) | ΔOI/Volume 94.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7651张（+11.4% vs前日OI），连续性待观察（方向未知）
12-24 266.0C — Vol 13,931 | 最新价 $1.45 | OI 2462→5635 (ΔOI +3173张) | ΔOI/Volume 22.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3173张（+128.9% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 42,387 张（Put 39,214 / Call 3,173），跨 3 个期限｜近端保护（2 档，距现价 ≤5%，权利金合计约 $1M，买/卖方向不可观测）｜多期限 Put 集中加仓呈尾部对冲特征（买/卖方向不可观测）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 94.4k / P 135.1k，今日成交量: C 131.0k / P 55.3k，平值价格ATM: C $0.58 / P $0.21 ｜ ATM IV 16.9%，预期波动 ±0.3%，Max Pain 265
Top ΔOI: P 264 +12,702 ｜ C 266 +3,173 ｜ C 268 +2,966

📆 Forward Expiration Structure

12-28  C +2.7k / P +2.4k ｜ Activity HIGH ｜ 4D
12-29  C +2.9k / P +3.4k ｜ Activity HIGH ｜ 5D
12-30  C +1.0k / P +1.3k ｜ Activity HIGH ｜ 6D
12-31  C +3.2k / P -16.6k ｜ Activity HIGH ｜ 7D

📆 12-28 Forward Structure
存量OI: C 10.5k / P 15.3k，今日变化ΔOI: C +2.7k / P +2.4k，平值价格ATM: C $1.15 / P $0.75 ｜ ATM IV 8.1%，净 delta 敞口 154k shares
Top ΔOI: C 266 +877 ｜ C 268 +852 ｜ P 260 +538
仓位参考: Max Pain 266 ｜ Call Wall 267（-0.5%，弱）（OI 1.7k） ｜ Put Wall 263（-2.0%）（OI 2.5k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 8.1%｜历史 Rank 13%（近端代理）｜IV/RV 0.40×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 153,995 股

📆 12-29 Forward Structure
存量OI: C 12.1k / P 8.4k，今日变化ΔOI: C +2.9k / P +3.4k，平值价格ATM: C $1.34 / P $1.06 ｜ ATM IV 9.4%，净 delta 敞口 49k shares
Top ΔOI: P 259 +1,912 ｜ C 279 +974 ｜ P 262 +892
仓位参考: Max Pain 263 ｜ Call Wall 269（+0.3%，弱）（OI 2.0k） ｜ Put Wall 259（-3.5%，弱）（OI 2.0k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 9.4%｜历史 Rank 13%（近端代理）｜IV/RV 0.47×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 49,073 股

📆 12-30 Forward Structure
存量OI: C 5.9k / P 6.2k，今日变化ΔOI: C +1.0k / P +1.3k，平值价格ATM: C $1.74 / P $1.44 ｜ ATM IV 10.6%，净 delta 敞口 28k shares
Top ΔOI: C 271 +264 ｜ P 265 +231 ｜ C 273 +222
仓位参考: Max Pain 266 ｜ Call Wall 271（+1.0%，弱）（OI 0.7k） ｜ Put Wall 266（-0.9%）（OI 0.8k）
量化解读： 存量两侧均衡｜ATM IV 10.6%｜历史 Rank 13%（近端代理）｜IV/RV 0.52×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 28,129 股

📆 12-31 Forward Structure
存量OI: C 178.7k / P 234.2k，今日变化ΔOI: C +3.2k / P -16.6k，平值价格ATM: C $2.10 / P $1.55 ｜ ATM IV 11.8%，净 delta 敞口 361k shares
Top ΔOI: P 260 -11,272 ｜ P 250 -4,437 ｜ C 267 +1,195
仓位参考: Max Pain 265 ｜ Call Wall 280（+4.4%，弱）（OI 14.9k） ｜ Put Wall 260（-3.1%，弱）（OI 35.0k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 11.8%｜历史 Rank 13%（近端代理）｜IV/RV 0.58×（近似）｜净 delta 敞口 正 361,239 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-24/IWM_morning.json