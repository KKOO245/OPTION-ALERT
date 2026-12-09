# 期权晚报 2026-12-09（快照 16:40 ET）

📊 市场环境

SPY $724.75 ｜ QQQ $653.69
VIX 20.73 ↓5.0%（5D +12.8%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 28.8（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-11-23 15:59） —— 已自动降级 ｜ ΔOI 口径：跨源衔接（LOW，仅作参考，不进 Activity）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-09 10:00　【高】成屋销售　预测 3.65 ｜ 实际 3.49 ｜ 前值 3.72　✅ 今日已公布
- 周三 12-09 14:00　【高】美联储利率决议　预测 4.25 ｜ 实际 4.25 ｜ 前值 4　✅ 今日已公布
- 周四 12-10 08:30　【高】Core Inflation Rate MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周四 12-10 08:30　【高】Core Inflation Rate YoY　预测 2.9 ｜ 实际 待公布 ｜ 前值 2.6
- 周四 12-10 08:30　【高】Inflation Rate MoM　预测 -0.1 ｜ 实际 待公布 ｜ 前值 0.4
- 周四 12-10 08:30　【高】Inflation Rate YoY　预测 3.7 ｜ 实际 待公布 ｜ 前值 3.7

🔍 重点速览
🔴 **事件差分**: 12-11（2D）ATM IV 115.2% vs 12-18 91.8%（差 +23.4pp），覆盖 成屋销售、美联储利率决议、Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🔵 **期限 OI 集中**: 12-11 12C ΔOI +285 占该期限总 OI 10.8%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## NNE---YAHOO

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
NNE: 今开 7.68 → 收盘 7.68（+0.0%） ｜ 今日高 8.14 ｜ 低 7.41 ｜ 昨收 7.67 → 收盘 7.68（+0.1%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.17 | OI比 0.29 | ATM IV 115.2% | Skew 17.6pp | Term 0.84 | ExpMove ±6.9%（近端） | Rank 66%
量化视角： IV 中性（Rank 66%）｜期限结构倒挂（Term 0.84，近月 IV 高于远月）｜保护溢价显著（Skew 17.6pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.29）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.17×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.29×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-11（2D）±6.9% ｜ 12-31（22D）±18.1%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 215,389 | GEX Change vs 上次快照 74,697 | Flip: Primary Flip: 6.65（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 96%（带内） ｜ IV 有效性: VALID 150 / LOW 112 / INVALID 30
结构观察区: Primary Flip 6.65（全链重定价，覆盖 96%）
最近结构参考: Flip 7（现价高于该位 15.5%）
量化视角： 正 Gamma（22万，无历史分位）｜正 Gamma 增强（+7万）｜现价位于 Flip 上方 15.53%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 9（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 7（全链重定价，覆盖 96%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 12.5C — Vol 300 | 最新价 $0.05 | OI 18→303 (ΔOI +285张) | ΔOI/Volume 95.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增285张（+1583.3% vs前日OI），连续性待观察（方向未知）
12-11 9.0C — Vol 8 | 最新价 $0.02 | OI 1→284 (ΔOI +283张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增283张（+28300.0% vs前日OI），值得跟踪（方向未知）
12-18 9.0P — Vol 5 | 最新价 $1.47 | OI 171→441 (ΔOI +270张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增270张（+157.9% vs前日OI），值得跟踪（方向未知）
12-11 11.0C — Vol 2 | 最新价 $0.06 | OI 45→293 (ΔOI +248张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增248张（+551.1% vs前日OI），值得跟踪（方向未知）
01-08 9.0C — Vol 12 | 最新价 $0.30 | OI 0→194 (ΔOI +194张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: LOW | 完整度: HIGH
   ⇒ 净增194张（量数据缺失），以日内换手为主
量化视角： 5 个事件合计 ΔOI ≈ 1,280 张（Put 270 / Call 1,010），跨 3 个期限｜有实质成本保护 1 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-11  C +1.7k / P +0.5k ｜ Activity HIGH ｜ 2D（新行权价 C 4）
12-18  C +0.9k / P +0.4k ｜ Activity HIGH ｜ 9D
12-24  C +0.1k / P +82 ｜ Activity MEDIUM △ ｜ 15D
12-31  C +0.7k / P +0.2k ｜ Activity HIGH ｜ 22D
※ ΔOI 口径：跨源衔接（LOW，仅作参考，不进 Activity） —— 跨源衔接（CBOE → YFINANCE，隔 1 个交易日）：口径同源但含少量合约噪声，仅作参考

📆 12-11 Forward Structure
存量OI: C 2.0k / P 0.6k，今日变化ΔOI: C +1.7k / P +0.5k（新行权价 C 4），平值价格ATM: C $0.28 / P $0.25 ｜ ATM IV 115.2%，净 delta 敞口 -17k shares
仓位参考: Max Pain 9 ｜ Call Wall 8（+4.2%，弱）（OI 0.1k） ｜ Put Wall 8（+4.2%，弱）（OI 40）
量化解读： 存量 Call 重｜ATM IV 115.2%｜历史 Rank 66%（近端代理）｜IV/RV 1.33×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 17,227 股

📆 12-18 Forward Structure
存量OI: C 2.1k / P 1.1k，今日变化ΔOI: C +0.9k / P +0.4k，ATM IV 91.8%，净 delta 敞口 -11k shares
仓位参考: Max Pain 10 ｜ Put Wall 8（+4.2%，弱）（OI 0.1k）
量化解读： 存量 Call 重｜ATM IV 91.8%｜历史 Rank 66%（近端代理）｜IV/RV 1.06×（近似）｜净 delta 敞口 负 10,762 股

12-24（MEDIUM △）仓位参考: Max Pain 11 ｜ Call Wall 8（+4.2%，弱）（OI 20） ｜ Put Wall 8（+4.2%，弱）（OI 30）

📆 12-31 Forward Structure
存量OI: C 0.8k / P 0.2k，今日变化ΔOI: C +0.7k / P +0.2k，平值价格ATM: C $0.52 / P $0.87 ｜ ATM IV 92.7%，净 delta 敞口 2k shares
仓位参考: Max Pain 10 ｜ Put Wall 8（+4.2%，弱）（OI 19）
量化解读： 存量 Call 重｜ATM IV 92.7%｜历史 Rank 66%（近端代理）｜IV/RV 1.07×（近似）｜净 delta 敞口 正 1,645 股

📅 事件差分（观察，非因果）: 12-11（2D）ATM IV 115.2% vs 12-18 91.8%（差 +23.4pp）——覆盖 成屋销售、美联储利率决议、Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-09/NNE_evening.json