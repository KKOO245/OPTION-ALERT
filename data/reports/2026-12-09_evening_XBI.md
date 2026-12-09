# 期权晚报 2026-12-09（快照 16:40 ET）

📊 市场环境

SPY $724.75 ｜ QQQ $653.69
VIX 20.73 ↓5.0%（5D +12.8%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 28.8（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-11-26 01:05） —— 已自动降级 ｜ ΔOI 口径：跨源衔接（LOW，仅作参考，不进 Activity）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-09 10:00　【高】成屋销售　预测 3.65 ｜ 实际 3.49 ｜ 前值 3.72　✅ 今日已公布
- 周三 12-09 14:00　【高】美联储利率决议　预测 4.25 ｜ 实际 4.25 ｜ 前值 4　✅ 今日已公布
- 周四 12-10 08:30　【高】Core Inflation Rate MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周四 12-10 08:30　【高】Core Inflation Rate YoY　预测 2.9 ｜ 实际 待公布 ｜ 前值 2.6
- 周四 12-10 08:30　【高】Inflation Rate MoM　预测 -0.1 ｜ 实际 待公布 ｜ 前值 0.4
- 周四 12-10 08:30　【高】Inflation Rate YoY　预测 3.7 ｜ 实际 待公布 ｜ 前值 3.7

🔍 重点速览
🟡 **事件差分**: 12-11 ATM IV 51.1% vs 12-18 40.7%（差 +10.4pp）
   ⇒ 覆盖事件的期限隐含波动相对相邻期限偏高（观察，非因果）
🟡 **近现价集中开仓**: 12-11 161C ΔOI +4,222（距现价 +0.3%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-18 35P ΔOI -35,536 占该期限总 OI 12.8%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## XBI---YAHOO

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
XBI: 今开 158.66 → 收盘 160.52（+1.2%） ｜ 今日高 161.33 ｜ 低 158.21 ｜ 昨收 157.57 → 收盘 160.52（+1.9%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-16，窗口结束前不做对错判定）

Options: P/C成交量 1.51 | OI比 1.73 | ATM IV 51.1% | Skew 10.2pp | Term 0.68 | ExpMove ±2.5%（近端） | Rank 97%
量化视角： IV 历史高位（Rank 97%，期权偏贵）｜期限结构倒挂（Term 0.68，近月 IV 高于远月）｜保护溢价显著（Skew 10.2pp，Put 明显贵于 Call）｜当日成交偏 Put（P/C量 1.51）——观察点，非方向信号
   ⇒ Put/Call Volume: 1.51×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 1.73×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 12-11（2D）±2.5% ｜ 12-18（9D）±4.7% ｜ 12-24（15D）±5.8% ｜ 12-31（22D）±5.1%
   ⇒ IV–VIX Spread: +30.3pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 26,316,766 | GEX Change vs 上次快照 18,121,353 | Flip: Primary Flip: 156.25（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 90%（带内） ｜ IV 有效性: VALID 460 / LOW 217 / INVALID 68
结构观察区: Primary Flip 156.25（全链重定价，覆盖 90%）
最近结构参考: Flip 156（现价高于该位 2.7%）
量化视角： 正 Gamma（2632万，无历史分位）｜正 Gamma 增强（+1812万）｜现价位于 Flip 上方 2.74%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 160（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 156（全链重定价，覆盖 90%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 175.0C — Vol 8 | 最新价 $0.14 | OI 40767→45571 (ΔOI +4804张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增4804张（+11.8% vs前日OI），值得跟踪（方向未知）
12-11 155.0P — Vol 35 | 最新价 $1.26 | OI 18→3423 (ΔOI +3405张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3405张（+18916.7% vs前日OI），连续性待观察（方向未知）
12-18 155.0P — Vol 4,863 | 最新价 $2.31 | OI 1116→4484 (ΔOI +3368张) | ΔOI/Volume 69.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3368张（+301.8% vs前日OI），连续性待观察（方向未知）
12-18 157.0P — Vol 50 | 最新价 $3.17 | OI 167→2962 (ΔOI +2795张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2795张（+1673.7% vs前日OI），连续性待观察（方向未知）
12-11 140.0P — Vol 6 | 最新价 $0.28 | OI 17→2264 (ΔOI +2247张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2247张（+13217.6% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 16,619 张（Put 11,815 / Call 4,804），跨 2 个期限｜近端保护（3 档，距现价 ≤5%，权利金合计约 $2M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-11  C +13.3k / P +11.3k ｜ Activity HIGH ｜ 2D（新行权价 C 93）
12-18  C +1.2k / P -33.2k ｜ Activity HIGH ｜ 9D
12-24  C +0.5k / P +0.5k ｜ Activity MEDIUM △ ｜ 15D
12-31  C +0.7k / P +1.8k ｜ Activity HIGH ｜ 22D
※ ΔOI 口径：跨源衔接（LOW，仅作参考，不进 Activity） —— 跨源衔接（CBOE → YFINANCE，隔 1 个交易日）：口径同源但含少量合约噪声，仅作参考

📆 12-11 Forward Structure
存量OI: C 16.2k / P 28.1k，今日变化ΔOI: C +13.3k / P +11.3k（新行权价 C 93），平值价格ATM: C $1.81 / P $2.21 ｜ ATM IV 51.1%，净 delta 敞口 65k shares
Top ΔOI: C 161 +4,222 ｜ P 155 +3,419 ｜ P 158 +2,694
仓位参考: Max Pain 160 ｜ Call Wall 161（+0.3%）（OI 4.2k） ｜ Put Wall 155（-3.4%，弱）（OI 3.4k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 51.1%｜历史 Rank 97%（近端代理）｜IV/RV 1.50×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 64,502 股

📆 12-18 Forward Structure
存量OI: C 175.7k / P 102.3k，今日变化ΔOI: C +1.2k / P -33.2k，平值价格ATM: C $3.65 / P $3.85 ｜ ATM IV 40.7%，净 delta 敞口 -487k shares
Top ΔOI: P 35 -35,536 ｜ C 175 +4,810 ｜ P 70 -3,839
仓位参考: Max Pain 144 ｜ Put Wall 160（-0.3%，弱）（OI 4.8k）
量化解读： 存量 Call 重｜ATM IV 40.7%｜历史 Rank 97%（近端代理）｜IV/RV 1.20×（近似）｜净 delta 敞口 负 486,633 股

12-24（MEDIUM △）Top ΔOI: 148P +203 ｜ 145C +76
12-24（MEDIUM △）仓位参考: Max Pain 153 ｜ Call Wall 155（-3.4%）（OI 0.3k） ｜ Put Wall 160（-0.3%，弱）（OI 0.1k）

📆 12-31 Forward Structure
存量OI: C 1.3k / P 2.2k，今日变化ΔOI: C +0.7k / P +1.8k，平值价格ATM: C $4.81 / P $3.42 ｜ ATM IV 40.8%，净 delta 敞口 -17k shares
Top ΔOI: P 150 +307 ｜ C 171 +159
仓位参考: Max Pain 159 ｜ Call Wall 162（+0.9%，弱）（OI 0.1k） ｜ Put Wall 154（-4.1%，弱）（OI 0.1k）
量化解读： 存量 Put 重｜ATM IV 40.8%｜历史 Rank 97%（近端代理）｜IV/RV 1.20×（近似）｜净 delta 敞口 负 16,853 股

📅 事件差分（观察，非因果）: 12-11（2D）ATM IV 51.1% vs 12-18 40.7%（差 +10.4pp）——覆盖 成屋销售、美联储利率决议、Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-09/XBI_evening.json