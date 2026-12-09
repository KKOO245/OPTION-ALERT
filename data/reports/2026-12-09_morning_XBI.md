# 期权晨报 2026-12-09（快照 10:20 ET）

📊 市场环境

SPY $724.52 ｜ QQQ $653.69
VIX 20.83 ↓4.6%（5D +13.3%） ｜ Vol Regime: ELEVATED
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
🟡 **近现价集中开仓**: 12-11 161C ΔOI +4,222（距现价 +2.0%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-18 35P ΔOI -35,536 占该期限总 OI 12.8%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## XBI---YAHOO

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
XBI  昨收 157.57 → 今开 158.66（+0.7%） | 较昨收变动（含盘初走势） ｜ 今日高 161.32 ｜ 低 158.21

Options: P/C成交量 0.88 | OI比 1.73 | ATM IV 49.5% | Skew 11.4pp | Term 0.76 | ExpMove ±4.2%（近端） | Rank 96%
量化视角： IV 历史高位（Rank 96%，期权偏贵）｜期限结构倒挂（Term 0.76，近月 IV 高于远月）｜保护溢价显著（Skew 11.4pp，Put 明显贵于 Call）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.88×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 1.73×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 12-11（2D）±4.2% ｜ 12-18（9D）±5.5% ｜ 12-24（15D）±6.7% ｜ 12-31（22D）±6.8%
   ⇒ IV–VIX Spread: +28.7pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 8,195,413 | GEX Change vs 上次快照 6,652,204 | Flip: Primary Flip: 156.50（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 93%（带内） ｜ IV 有效性: VALID 502 / LOW 176 / INVALID 67
结构观察区: Primary Flip 156.50（全链重定价，覆盖 93%）
Put Wall 150（弱结构｜现价高于该位 5.3%）
最近结构参考: Flip 157（现价高于该位 0.9%）
量化视角： 正 Gamma（820万，无历史分位）｜正 Gamma 增强（+665万）｜现价位于 Flip 上方 0.90%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 150（Put Wall，弱结构）；上方 160（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 157（全链重定价，覆盖 93%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 175.0C — Vol 8 | 最新价 $0.14 | OI 40767→45577 (ΔOI +4810张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增4810张（+11.8% vs前日OI），值得跟踪（方向未知）
12-11 161.0C — Vol 4,373 | 最新价 $0.88 | OI 10→4232 (ΔOI +4222张) | ΔOI/Volume 96.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4222张（+42220.0% vs前日OI），连续性待观察（方向未知）
12-18 153.0P — Vol 3,633 | 最新价 $1.79 | OI 147→3682 (ΔOI +3535张) | ΔOI/Volume 97.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3535张（+2404.8% vs前日OI），连续性待观察（方向未知）
12-11 155.0P — Vol 35 | 最新价 $1.26 | OI 18→3437 (ΔOI +3419张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3419张（+18994.4% vs前日OI），连续性待观察（方向未知）
12-18 157.0P — Vol 50 | 最新价 $3.17 | OI 167→2991 (ΔOI +2824张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2824张（+1691.0% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 18,810 张（Put 9,778 / Call 9,032），跨 2 个期限｜近端保护（3 档，距现价 ≤5%，权利金合计约 $2M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-11  C +13.3k / P +11.3k ｜ Activity HIGH ｜ 2D（新行权价 C 93）
12-18  C +1.2k / P -33.2k ｜ Activity HIGH ｜ 9D
12-24  C +0.5k / P +0.5k ｜ Activity MEDIUM △ ｜ 15D
12-31  C +0.7k / P +1.8k ｜ Activity HIGH ｜ 22D
※ ΔOI 口径：跨源衔接（LOW，仅作参考，不进 Activity） —— 跨源衔接（CBOE → YFINANCE，隔 1 个交易日）：口径同源但含少量合约噪声，仅作参考

📆 12-11 Forward Structure
存量OI: C 16.2k / P 28.1k，今日变化ΔOI: C +13.3k / P +11.3k（新行权价 C 93），平值价格ATM: C $4.17 / P $2.38 ｜ ATM IV 49.5%，净 delta 敞口 -286k shares
Top ΔOI: C 161 +4,222 ｜ P 155 +3,419 ｜ P 158 +2,694
仓位参考: Max Pain 160 ｜ Call Wall 161（+2.0%）（OI 4.2k） ｜ Put Wall 150（-5.0%，弱）（OI 4.0k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 49.5%｜历史 Rank 96%（近端代理）｜IV/RV 1.45×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 285,575 股

📆 12-18 Forward Structure
存量OI: C 175.7k / P 102.3k，今日变化ΔOI: C +1.2k / P -33.2k，平值价格ATM: C $5.05 / P $3.62 ｜ ATM IV 39.7%，净 delta 敞口 -575k shares
Top ΔOI: P 35 -35,536 ｜ C 175 +4,810 ｜ P 70 -3,839
仓位参考: Max Pain 144 ｜ Put Wall 150（-5.0%，弱）（OI 5.4k）
量化解读： 存量 Call 重｜ATM IV 39.7%｜历史 Rank 96%（近端代理）｜IV/RV 1.17×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 574,809 股

12-24（MEDIUM △）Top ΔOI: 148P +203 ｜ 145C +76
12-24（MEDIUM △）仓位参考: Max Pain 153 ｜ Call Wall 155（-1.8%）（OI 0.3k） ｜ Put Wall 148（-6.3%，弱）（OI 0.2k）

📆 12-31 Forward Structure
存量OI: C 1.3k / P 2.2k，今日变化ΔOI: C +0.7k / P +1.8k，平值价格ATM: C $5.96 / P $4.75 ｜ ATM IV 37.1%，净 delta 敞口 -29k shares
Top ΔOI: P 150 +307 ｜ C 171 +159
仓位参考: Max Pain 159 ｜ Call Wall 162（+2.6%，弱）（OI 0.1k） ｜ Put Wall 150（-5.0%，弱）（OI 0.3k）
量化解读： 存量 Put 重｜ATM IV 37.1%｜历史 Rank 96%（近端代理）｜IV/RV 1.09×（近似）｜净 delta 敞口 负 28,698 股

📅 事件差分（观察，非因果）: 12-11（2D）ATM IV 49.5% vs 12-18 39.7%（差 +9.8pp）——覆盖 成屋销售、美联储利率决议、Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime DOWN | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-09/XBI_morning.json