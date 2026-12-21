# 期权晨报 2026-12-21（快照 10:21 ET）

📊 市场环境

SPY $730.60 ｜ QQQ $675.37
VIX 17.79 ↑2.3%（5D -27.7%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 40.3（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-11-23 15:15） —— 已自动降级 ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-23 08:30　【高】Personal Spending MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】PCE 物价 Price Index MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】Personal Income MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.7
- 周三 12-23 08:30　【高】GDP 增速 Rate QoQ Final　预测 4.3 ｜ 实际 待公布 ｜ 前值 2.2
- 周三 12-23 08:30　【高】耐用品订单 Orders MoM　预测 -0.6 ｜ 实际 待公布 ｜ 前值 0.2

🔍 重点速览
🔴 **Gamma Regime 切换**: NEGATIVE → POSITIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）
🔵 **期限 OI 集中**: 01-08 445C ΔOI +86 占该期限总 OI 10.1%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## ISRG---YAHOO

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
ISRG  昨收 417.49 → 今开 418.00（+0.1%） | 较昨收变动（含盘初走势） ｜ 今日高 424.42 ｜ 低 413.94

Options: P/C成交量 0.46 | OI比 0.62 | ATM IV 41.8% | Skew 15.9pp | Term 1.10 | ExpMove ±2.4%（近端） | Rank 64%
量化视角： IV 中性（Rank 64%）｜期限结构正常（Term 1.10）｜保护溢价显著（Skew 15.9pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.62）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.46×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.62×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-24（3D）±2.4% ｜ 12-31（10D）±5.7% ｜ 01-08（18D）±6.0% ｜ 01-15（25D）±7.7%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 625,587 | GEX Change vs 上次快照 nan | Flip: Primary Flip: 413.98（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 96%（带内） ｜ IV 有效性: VALID 263 / LOW 166 / INVALID 51
结构观察区: Primary Flip 413.98（全链重定价，覆盖 96%）
最近结构参考: Flip 414（现价高于该位 1.5%）
量化视角： 正 Gamma（63万，无历史分位）｜GEX 变化（nan万）｜现价位于 Flip 上方 1.52%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 410（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 414（全链重定价，覆盖 96%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 480.0C — Vol 20 | 最新价 $1.75 | OI 580→1965 (ΔOI +1385张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1385张（+238.8% vs前日OI），连续性待观察（方向未知）
01-15 370.0P — Vol 345 | 最新价 $2.40 | OI 278→668 (ΔOI +390张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增390张（+140.3% vs前日OI），值得跟踪（方向未知）
01-15 230.0P — Vol 2 | 最新价 $0.05 | OI 0→180 (ΔOI +180张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: LOW | 完整度: HIGH
   ⇒ 净增180张（量数据缺失），以日内换手为主
01-15 270.0P — Vol 1 | 最新价 $0.08 | OI 0→112 (ΔOI +112张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: LOW | 完整度: HIGH
   ⇒ 净增112张（量数据缺失），以日内换手为主
01-22 400.0C — Vol 93 | 最新价 $25.70 | OI 0→94 (ΔOI +94张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: LOW | 完整度: HIGH
   ⇒ 净增94张（量数据缺失），以日内换手为主
量化视角： 5 个事件合计 ΔOI ≈ 2,161 张（Put 682 / Call 1,479），跨 2 个期限｜有实质成本保护 1 档（权利金 >$1，买/卖方向不可观测）｜远端彩票/名义（3 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +0.3k / P +0.1k ｜ Activity HIGH ｜ 3D（新行权价 C 71 / P 51）
12-31  C +0.2k / P +39 ｜ Activity HIGH ｜ 10D（新行权价 C 39 / P 50）
01-08  C +0.1k / P +72 ｜ Activity HIGH ｜ 18D（新行权价 C 10 / P 15）
01-15  C +1.6k / P +0.8k ｜ Activity HIGH ｜ 25D（新行权价 C 3）

📆 12-24 Forward Structure
存量OI: C 1.3k / P 0.8k，今日变化ΔOI: C +0.3k / P +0.1k（新行权价 C 71 / P 51），平值价格ATM: C $5.50 / P $4.40 ｜ ATM IV 41.8%，净 delta 敞口 8k shares
Top ΔOI: C 420 +61 ｜ C 435 +41
仓位参考: Max Pain 410 ｜ Call Wall 450（+7.1%，弱）（OI 0.1k） ｜ Put Wall 400（-4.8%，弱）（OI 53）
量化解读： 存量 Call 重｜ATM IV 41.8%｜历史 Rank 64%（近端代理）｜IV/RV 1.58×（近似）｜净 delta 敞口 正 7,637 股

📆 12-31 Forward Structure
存量OI: C 0.7k / P 1.0k，今日变化ΔOI: C +0.2k / P +39（新行权价 C 39 / P 50），平值价格ATM: C $9.06 / P $14.70 ｜ ATM IV 38.4%，净 delta 敞口 4k shares
Top ΔOI: C 430 +24 ｜ C 425 +21
仓位参考: Max Pain 420 ｜ Call Wall 450（+7.1%，弱）（OI 69） ｜ Put Wall 400（-4.8%）（OI 0.3k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 38.4%｜历史 Rank 64%（近端代理）｜IV/RV 1.45×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 4,101 股

📆 01-08 Forward Structure
存量OI: C 0.6k / P 0.2k，今日变化ΔOI: C +0.1k / P +72（新行权价 C 10 / P 15），平值价格ATM: C $11.40 / P $14.02 ｜ ATM IV 37.4%，净 delta 敞口 3k shares
Top ΔOI: C 445 +86
仓位参考: Max Pain 410 ｜ Call Wall 445（+5.9%，弱）（OI 87） ｜ Put Wall 400（-4.8%，弱）（OI 12）
量化解读： 存量 Call 重｜ATM IV 37.4%｜历史 Rank 64%（近端代理）｜IV/RV 1.41×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 2,972 股

📆 01-15 Forward Structure
存量OI: C 15.3k / P 11.6k，今日变化ΔOI: C +1.6k / P +0.8k（新行权价 C 3），平值价格ATM: C $16.80 / P $15.50 ｜ ATM IV 42.2%，净 delta 敞口 26k shares
Top ΔOI: C 480 +1,385 ｜ P 370 +390
仓位参考: Max Pain 430 ｜ Call Wall 450（+7.1%，弱）（OI 0.6k） ｜ Put Wall 400（-4.8%，弱）（OI 0.8k）
量化解读： 存量 Call 重｜ATM IV 42.2%｜历史 Rank 64%（近端代理）｜IV/RV 1.59×（近似）｜净 delta 敞口 正 26,250 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-21/ISRG_morning.json