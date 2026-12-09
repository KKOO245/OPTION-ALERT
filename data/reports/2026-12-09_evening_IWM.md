# 期权晚报 2026-12-09（快照 16:40 ET）

📊 市场环境

SPY $724.75 ｜ QQQ $653.69
VIX 20.73 ↓5.0%（5D +12.8%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 28.8（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-09 21:40） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-09 10:00　【高】成屋销售　预测 3.65 ｜ 实际 3.49 ｜ 前值 3.72　✅ 今日已公布
- 周三 12-09 14:00　【高】美联储利率决议　预测 4.25 ｜ 实际 4.25 ｜ 前值 4　✅ 今日已公布
- 周四 12-10 08:30　【高】Core Inflation Rate MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周四 12-10 08:30　【高】Core Inflation Rate YoY　预测 2.9 ｜ 实际 待公布 ｜ 前值 2.6
- 周四 12-10 08:30　【高】Inflation Rate MoM　预测 -0.1 ｜ 实际 待公布 ｜ 前值 0.4
- 周四 12-10 08:30　【高】Inflation Rate YoY　预测 3.7 ｜ 实际 待公布 ｜ 前值 3.7

🔍 重点速览
🟡 **近现价集中开仓**: 12-10 269P ΔOI +18,197（距现价 -1.3%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-10 269P ΔOI +18,197 占该期限总 OI 18.8%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## IWM---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
IWM: 今开 270.53 → 收盘 272.44（+0.7%） ｜ 今日高 273.32 ｜ 低 268.42 ｜ 昨收 270.49 → 收盘 272.44（+0.7%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 1.14 | OI比 1.30 | ATM IV 24.7% | Skew 5.3pp | Term 0.80 | ExpMove ±1.3%（近端） | Rank 42%
量化视角： IV 中性（Rank 42%）｜期限结构倒挂（Term 0.80，近月 IV 高于远月）｜保护溢价中性（Skew 5.3pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 1.14×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 1.30×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 12-10（1D）±1.3% ｜ 12-11（2D）±1.7% ｜ 12-14（5D）±2.0% ｜ 12-15（6D）±2.8%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -807,288,224 | GEX Change vs 上次快照 205,172,406 | Flip: Primary Flip: 281.67（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 95%（带内） ｜ IV 有效性: VALID 1204 / LOW 266 / INVALID 1418
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 281.67（全链重定价，覆盖 95%）
Put Wall 260（弱结构｜现价高于该位 4.8%）
最近结构参考: Flip 282（现价低于该位 3.3%）
量化视角： 负 Gamma（8.07亿，无历史分位）｜负 Gamma 缓解（+2.05亿）｜现价位于 Flip 下方 3.28%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 260（Put Wall，弱结构） / 272（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 282（全链重定价，覆盖 95%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 261.0P — Vol 20,489 | 最新价 $1.65 | OI 21619→46530 (ΔOI +24911张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增24911张（+115.2% vs前日OI），连续性待观察（方向未知）
12-10 269.0P — Vol 3,516 | 最新价 $1.80 | OI 370→20149 (ΔOI +19779张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增19779张（+5345.7% vs前日OI），连续性待观察（方向未知）
12-11 259.0P — Vol 6,304 | 最新价 $0.28 | OI 1631→15877 (ΔOI +14246张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增14246张（+873.5% vs前日OI），连续性待观察（方向未知）
12-18 262.0P — Vol 625 | 最新价 $1.88 | OI 39356→51240 (ΔOI +11884张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增11884张（+30.2% vs前日OI），连续性待观察（方向未知）
12-10 266.0P — Vol 3,136 | 最新价 $0.92 | OI 11648→20662 (ΔOI +9014张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9014张（+77.4% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 79,834 张（Put 79,834 / Call 0），跨 3 个期限｜近端保护（5 档，距现价 ≤5%，权利金合计约 $10M，买/卖方向不可观测）｜多期限 Put 集中加仓呈尾部对冲特征（买/卖方向不可观测）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-10  C +18.0k / P +2.3k ｜ Activity HIGH ｜ 1D
12-11  C +32.6k / P +40.7k ｜ Activity HIGH ｜ 2D
12-14  C +5.4k / P +5.7k ｜ Activity HIGH ｜ 5D
12-15  C +1.7k / P +3.0k ｜ Activity HIGH ｜ 6D

📆 12-10 Forward Structure
存量OI: C 40.1k / P 56.9k，今日变化ΔOI: C +18.0k / P +2.3k，平值价格ATM: C $1.96 / P $1.64 ｜ ATM IV 32.1%，净 delta 敞口 48k shares
Top ΔOI: P 269 +18,197 ｜ P 268 -13,479 ｜ P 263 -9,232
仓位参考: Max Pain 272 ｜ Call Wall 287（+5.3%）（OI 10.4k） ｜ Put Wall 269（-1.3%，弱）（OI 18.6k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 32.1%｜历史 Rank 42%（近端代理）｜IV/RV 1.48×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 47,858 股

📆 12-11 Forward Structure
存量OI: C 107.8k / P 187.4k，今日变化ΔOI: C +32.6k / P +40.7k，平值价格ATM: C $2.24 / P $2.28 ｜ ATM IV 27.9%，净 delta 敞口 1.0M shares
Top ΔOI: P 259 +14,293 ｜ C 273 +10,697 ｜ C 277 +6,262
仓位参考: Max Pain 273 ｜ Call Wall 273（+0.2%，弱）（OI 11.4k） ｜ Put Wall 259（-4.9%，弱）（OI 15.9k）
量化解读： 存量 Put 重｜ATM IV 27.9%｜历史 Rank 42%（近端代理）｜IV/RV 1.29×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 1,018,281 股

📆 12-14 Forward Structure
存量OI: C 11.5k / P 12.5k，今日变化ΔOI: C +5.4k / P +5.7k，平值价格ATM: C $2.89 / P $2.51 ｜ ATM IV 21.1%，净 delta 敞口 95k shares
Top ΔOI: C 275 +1,621 ｜ C 280 +1,364 ｜ P 269 +990
仓位参考: Max Pain 275 ｜ Call Wall 280（+2.8%，弱）（OI 1.9k） ｜ Put Wall 260（-4.6%，弱）（OI 1.4k）
量化解读： 存量两侧均衡｜ATM IV 21.1%｜历史 Rank 42%（近端代理）｜IV/RV 0.98×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 94,951 股

📆 12-15 Forward Structure
存量OI: C 4.4k / P 15.3k，今日变化ΔOI: C +1.7k / P +3.0k，平值价格ATM: C $2.48 / P $5.03 ｜ ATM IV 20.9%，净 delta 敞口 -48k shares
Top ΔOI: P 266 +370 ｜ P 279 +368 ｜ P 260 +297
仓位参考: Max Pain 279 ｜ Call Wall 285（+4.6%）（OI 0.7k） ｜ Put Wall 250（-8.2%）（OI 5.9k）
量化解读： 存量 Put 重｜ATM IV 20.9%｜历史 Rank 42%（近端代理）｜IV/RV 0.96×（近似）｜净 delta 敞口 负 47,922 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-09/IWM_evening.json