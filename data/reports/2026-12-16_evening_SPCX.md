# 期权晚报 2026-12-16（快照 16:40 ET）

📊 市场环境

SPY $696.15 ｜ QQQ $638.94
VIX 23.77 ↓6.4%（5D +14.7%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 22.6（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-16 21:40） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-16 08:30　【高】零售销售 MoM　预测 0 ｜ 实际 0 ｜ 前值 0.3　✅ 今日已公布
- 周四 12-17 08:30　【高】新屋开工　预测 1.254 ｜ 实际 待公布 ｜ 前值 1.309
- 周四 12-17 08:30　【高】建筑许可 Prel　预测 1.31 ｜ 实际 待公布 ｜ 前值 1.295

🔍 重点速览
🔴 **事件差分**: 12-18（2D）ATM IV 72.4% vs 12-21 52.8%（差 +19.6pp），覆盖 零售销售 MoM、新屋开工、建筑许可 Prel
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-18 147P ΔOI +32,839（距现价 -0.1%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-21 155C ΔOI +20,142 占该期限总 OI 42.4%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## SPCX---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SPCX: 今开 146.98 → 收盘 147.21（+0.2%） ｜ 今日高 151.00 ｜ 低 144.33 ｜ 昨收 149.25 → 收盘 147.21（-1.4%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.61 | OI比 0.87 | ATM IV 47.6% | Skew -2.4pp | Term 1.23 | ExpMove ±0.0%（近端） | Rank 18%
量化视角： IV 历史低位（Rank 18%，期权偏便宜）｜期限结构正常偏陡（Term 1.23）｜Put 保护异常便宜（Skew -2.4pp，Put IV < Call IV）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.61×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.87×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-18（2D）±0.0% ｜ 12-21（5D）±5.1% ｜ 12-23（7D）±6.1% ｜ 12-24（8D）±0.0%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 128,730,867 | GEX Change vs 上次快照 -63,924,998 | Flip: Primary Flip: 139.83（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 97%（带内） ｜ IV 有效性: VALID 730 / LOW 198 / INVALID 1574
结构观察区: Primary Flip 139.83（全链重定价，覆盖 97%）
Call Wall 155（弱结构｜现价低于该位 5.0%）
最近结构参考: Call Wall 155（现价低于该位 5.0%）
量化视角： 正 Gamma（1.29亿，无历史分位）｜正 Gamma 减弱（6392万）｜现价位于 Flip 上方 5.28%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 146（MaxPain，仅结算参考）；上方 155（Call Wall，弱结构）。
• Gamma 区域：切换参考 140（全链重定价，覆盖 97%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 162.5C — Vol 2,132 | 最新价 $0.22 | OI 735→29466 (ΔOI +28731张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增28731张（+3909.0% vs前日OI），连续性待观察（方向未知）
12-18 160.0C — Vol 12,609 | 最新价 $0.39 | OI 25248→52681 (ΔOI +27433张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增27433张（+108.7% vs前日OI），连续性待观察（方向未知）
12-31 131.0P — Vol 57 | 最新价 $1.11 | OI 0→20153 (ΔOI +20153张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增20153张（前日OI缺失），值得跟踪（方向未知）
12-18 142.0P — Vol 1,451 | 最新价 $0.96 | OI 941→11374 (ΔOI +10433张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增10433张（+1108.7% vs前日OI），连续性待观察（方向未知）
12-18 155.0C — Vol 18,922 | 最新价 $1.20 | OI 35609→41991 (ΔOI +6382张) | ΔOI/Volume 33.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6382张（+17.9% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 93,132 张（Put 30,586 / Call 62,546），跨 2 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $2M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-18  C -14.2k / P +53.7k ｜ Activity HIGH ｜ 2D
12-21  C +21.5k / P +1.1k ｜ Activity HIGH ｜ 5D
12-23  C +1.5k / P +2.3k ｜ Activity HIGH ｜ 7D
12-24  C +4.5k / P +4.3k ｜ Activity HIGH ｜ 8D

📆 12-18 Forward Structure
存量OI: C 696.0k / P 652.4k，今日变化ΔOI: C -14.2k / P +53.7k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 72.4%，净 delta 敞口 -2.5M shares
Top ΔOI: P 147 +32,839 ｜ C 150 -22,969
仓位参考: Max Pain 144 ｜ Call Wall 160（+8.7%，弱）（OI 57.3k） ｜ Put Wall 134（-9.0%，弱）（OI 37.5k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 72.4%｜历史 Rank 18%（近端代理）｜IV/RV 1.72×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 2,451,560 股

📆 12-21 Forward Structure
存量OI: C 39.5k / P 8.0k，今日变化ΔOI: C +21.5k / P +1.1k，平值价格ATM: C $4.10 / P $3.45 ｜ ATM IV 52.8%，净 delta 敞口 398k shares
Top ΔOI: C 155 +20,142 ｜ P 140 +319
仓位参考: Max Pain 139 ｜ Call Wall 155（+5.3%）（OI 20.5k） ｜ Put Wall 144（-2.2%，弱）（OI 0.8k）
量化解读： 存量 Call 重｜ATM IV 52.8%｜历史 Rank 18%（近端代理）｜IV/RV 1.26×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 398,395 股

📆 12-23 Forward Structure
存量OI: C 4.7k / P 10.0k，今日变化ΔOI: C +1.5k / P +2.3k，平值价格ATM: C $4.70 / P $4.31 ｜ ATM IV 54.4%，净 delta 敞口 -62k shares
Top ΔOI: P 149 +1,232 ｜ C 155 +442 ｜ C 160 +410
仓位参考: Max Pain 148 ｜ Call Wall 150（+1.9%，弱）（OI 0.8k） ｜ Put Wall 145（-1.5%）（OI 4.8k）
量化解读： 存量 Put 重｜ATM IV 54.4%｜历史 Rank 18%（近端代理）｜IV/RV 1.29×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 61,545 股

📆 12-24 Forward Structure
存量OI: C 77.6k / P 40.0k，今日变化ΔOI: C +4.5k / P +4.3k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 64.9%，净 delta 敞口 -67k shares
Top ΔOI: C 162 +2,173 ｜ P 142 +1,143 ｜ P 143 +1,103
仓位参考: Max Pain 140 ｜ Call Wall 160（+8.7%，弱）（OI 11.8k） ｜ Put Wall 140（-4.9%）（OI 8.0k）
量化解读： 存量 Call 重｜ATM IV 64.9%｜历史 Rank 18%（近端代理）｜IV/RV 1.54×（近似）｜净 delta 敞口 负 66,720 股

📅 事件差分（观察，非因果）: 12-18（2D）ATM IV 72.4% vs 12-21 52.8%（差 +19.6pp）——覆盖 零售销售 MoM、新屋开工、建筑许可 Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-16/SPCX_evening.json