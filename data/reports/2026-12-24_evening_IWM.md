# 期权晚报 2026-12-24（快照 16:40 ET）

📊 市场环境

SPY $740.23 ｜ QQQ $680.84
VIX 14.82 ↓5.5%（5D -27.3%） ｜ Vol Regime: LOW
CNN 恐惧贪婪 54.3（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-24 21:40） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-28 266C ΔOI +877（距现价 -0.8%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## IWM---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
IWM: 今开 267.55 → 收盘 268.07（+0.2%） ｜ 今日高 268.88 ｜ 低 266.73 ｜ 昨收 266.77 → 收盘 268.07（+0.5%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.60 | OI比 1.43 | ATM IV 9.2% | Skew 9.5pp | Term 1.54 | ExpMove ±0.6%（近端） | Rank 0%
量化视角： IV 历史低位（Rank 0%，期权偏便宜）｜期限结构正常偏陡（Term 1.54）｜保护溢价显著（Skew 9.5pp，Put 明显贵于 Call）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.60×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 1.43×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 12-28（4D）±0.6% ｜ 12-29（5D）±0.8% ｜ 12-30（6D）±1.0% ｜ 12-31（7D）±1.3%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -203,663,166 | GEX Change vs 上次快照 -4,629,964 | Flip: Primary Flip: 271.03（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 93%（带内） ｜ IV 有效性: VALID 1007 / LOW 293 / INVALID 2394
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 271.03（全链重定价，覆盖 93%）
Put Wall 250（弱结构｜现价高于该位 7.2%） | Call Wall 280（弱结构｜现价低于该位 4.3%）
最近结构参考: Flip 271（现价低于该位 1.1%）
量化视角： 负 Gamma（2.04亿，无历史分位）｜负 Gamma 加深（463万）｜现价位于 Flip 下方 1.09%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 250（Put Wall，弱结构） / 265（MaxPain，仅结算参考）；上方 280（Call Wall，弱结构）。
• Gamma 区域：切换参考 271（全链重定价，覆盖 93%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 253.0P — Vol 8,081 | 最新价 $0.82 | OI 5590→66950 (ΔOI +61360张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增61360张（+1097.7% vs前日OI），连续性待观察（方向未知）
01-15 245.0P — Vol 475 | 最新价 $0.39 | OI 55112→67977 (ΔOI +12865张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增12865张（+23.3% vs前日OI），连续性待观察（方向未知）
12-31 263.0C — Vol 23 | 最新价 $4.75 | OI 447→8077 (ΔOI +7630张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7630张（+1706.9% vs前日OI），连续性待观察（方向未知）
12-31 263.0P — Vol 262 | 最新价 $0.67 | OI 3442→9733 (ΔOI +6291张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6291张（+182.8% vs前日OI），连续性待观察（方向未知）
量化视角： 4 个事件合计 ΔOI ≈ 88,146 张（Put 80,516 / Call 7,630），跨 2 个期限｜多期限 Put 集中加仓呈尾部对冲特征（买/卖方向不可观测）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-28  C +2.7k / P +2.4k ｜ Activity HIGH ｜ 4D
12-29  C +2.9k / P +3.4k ｜ Activity HIGH ｜ 5D
12-30  C +1.0k / P +1.3k ｜ Activity HIGH ｜ 6D
12-31  C +3.2k / P -16.6k ｜ Activity HIGH ｜ 7D

📆 12-28 Forward Structure
存量OI: C 10.5k / P 15.3k，今日变化ΔOI: C +2.7k / P +2.4k，平值价格ATM: C $0.77 / P $0.81 ｜ ATM IV 7.0%，净 delta 敞口 139k shares
Top ΔOI: C 266 +877 ｜ C 268 +852 ｜ P 260 +538
仓位参考: Max Pain 266 ｜ Call Wall 267（-0.4%，弱）（OI 1.7k） ｜ Put Wall 263（-1.9%）（OI 2.5k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 7.0%｜历史 Rank 0%（近端代理）｜IV/RV 0.34×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 138,660 股

📆 12-29 Forward Structure
存量OI: C 12.1k / P 8.4k，今日变化ΔOI: C +2.9k / P +3.4k，平值价格ATM: C $1.13 / P $1.14 ｜ ATM IV 8.7%，净 delta 敞口 44k shares
Top ΔOI: P 259 +1,912 ｜ C 279 +974 ｜ P 262 +892
仓位参考: Max Pain 263 ｜ Call Wall 269（+0.3%，弱）（OI 2.0k） ｜ Put Wall 259（-3.4%，弱）（OI 2.0k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 8.7%｜历史 Rank 0%（近端代理）｜IV/RV 0.43×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 43,581 股

📆 12-30 Forward Structure
存量OI: C 5.9k / P 6.2k，今日变化ΔOI: C +1.0k / P +1.3k，平值价格ATM: C $1.39 / P $1.26 ｜ ATM IV 9.9%，净 delta 敞口 23k shares
Top ΔOI: C 271 +264 ｜ P 265 +231 ｜ C 273 +222
仓位参考: Max Pain 266 ｜ Call Wall 271（+1.1%，弱）（OI 0.7k） ｜ Put Wall 266（-0.8%）（OI 0.8k）
量化解读： 存量两侧均衡｜ATM IV 9.9%｜历史 Rank 0%（近端代理）｜IV/RV 0.49×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 23,394 股

📆 12-31 Forward Structure
存量OI: C 178.7k / P 234.2k，今日变化ΔOI: C +3.2k / P -16.6k，平值价格ATM: C $1.84 / P $1.62 ｜ ATM IV 11.1%，净 delta 敞口 344k shares
Top ΔOI: P 260 -11,272 ｜ P 250 -4,437 ｜ C 267 +1,195
仓位参考: Max Pain 265 ｜ Call Wall 280（+4.5%，弱）（OI 14.9k） ｜ Put Wall 260（-3.0%，弱）（OI 35.0k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 11.1%｜历史 Rank 0%（近端代理）｜IV/RV 0.55×（近似）｜净 delta 敞口 正 343,945 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-24/IWM_evening.json