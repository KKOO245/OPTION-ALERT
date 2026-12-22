# 期权晨报 2026-12-21（快照 10:21 ET）

📊 市场环境

SPY $731.32 ｜ QQQ $677.99
VIX 17.79 ↑2.3%（5D -27.7%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 40.1（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-11-26 01:05） —— 已自动降级 ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-23 08:30　【高】Personal Spending MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】PCE 物价 Price Index MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】Personal Income MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.7
- 周三 12-23 08:30　【高】GDP 增速 Rate QoQ Final　预测 4.3 ｜ 实际 待公布 ｜ 前值 2.2
- 周三 12-23 08:30　【高】耐用品订单 Orders MoM　预测 -0.6 ｜ 实际 待公布 ｜ 前值 0.2

🔍 重点速览
🔴 **Gamma Regime 切换**: POSITIVE → NEGATIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）
🟡 **近现价集中开仓**: 12-24 158P ΔOI +3,116（距现价 -0.1%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-24 158P ΔOI +3,116 占该期限总 OI 32.0%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## XBI---YAHOO

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
XBI  昨收 158.43 → 今开 158.90（+0.3%） | 较昨收变动（含盘初走势） ｜ 今日高 159.31 ｜ 低 157.75

Options: P/C成交量 0.30 | OI比 1.73 | ATM IV 36.2% | Skew -3.4pp | Term 0.86 | ExpMove ±2.5%（近端） | Rank 62%
量化视角： IV 中性（Rank 62%）｜期限结构倒挂（Term 0.86，近月 IV 高于远月）｜Put 保护异常便宜（Skew -3.4pp，Put IV < Call IV）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.30×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 1.73×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 12-24（3D）±2.5% ｜ 12-31（10D）±4.3% ｜ 01-08（18D）±6.7% ｜ 01-15（25D）±6.3%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -2,282,658 | GEX Change vs 上次快照 nan | Flip: Primary Flip: 159.32（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 98%（带内） ｜ IV 有效性: VALID 340 / LOW 126 / INVALID 57
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 159.32（全链重定价，覆盖 98%）
Put Wall 150（弱结构｜现价高于该位 5.4%）
最近结构参考: Flip 159（现价低于该位 0.7%）
量化视角： 负 Gamma（228万，无历史分位）｜GEX 变化（nan万）｜现价位于 Flip 下方 0.73%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 150（Put Wall，弱结构） / 158（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 159（全链重定价，覆盖 98%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 75.0P — Vol 1,096 | 最新价 $0.06 | OI 0→7918 (ΔOI +7918张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增7918张（前日OI缺失），值得跟踪（方向未知）
12-24 158.0P — Vol 3,318 | 最新价 $1.83 | OI 7→3123 (ΔOI +3116张) | ΔOI/Volume 93.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3116张（+44514.3% vs前日OI），连续性待观察（方向未知）
01-15 152.0P — Vol 967 | 最新价 $2.56 | OI 79→1398 (ΔOI +1319张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1319张（+1669.6% vs前日OI），连续性待观察（方向未知）
01-15 130.0P — Vol 29 | 最新价 $0.10 | OI 4412→5105 (ΔOI +693张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增693张（+15.7% vs前日OI），值得跟踪（方向未知）
01-08 160.0C — Vol 46 | 最新价 $3.80 | OI 4→544 (ΔOI +540张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增540张（+13500.0% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 13,586 张（Put 13,046 / Call 540），跨 3 个期限｜近端保护（2 档，距现价 ≤5%，权利金合计约 $1M，买/卖方向不可观测）｜多期限 Put 集中加仓呈尾部对冲特征（买/卖方向不可观测）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +0.8k / P +4.2k ｜ Activity HIGH ｜ 3D（新行权价 C 1 / P 25）
12-31  C +0.3k / P +1.2k ｜ Activity HIGH ｜ 10D（新行权价 C 6 / P 6）
01-08  C +0.7k / P +0.5k ｜ Activity HIGH ｜ 18D（新行权价 C 0.2k / P 49）
01-15  C -1.4k / P +10.2k ｜ Activity HIGH ｜ 25D

📆 12-24 Forward Structure
存量OI: C 3.6k / P 6.2k，今日变化ΔOI: C +0.8k / P +4.2k（新行权价 C 1 / P 25），平值价格ATM: C $2.35 / P $1.59 ｜ ATM IV 36.2%，净 delta 敞口 -160k shares
Top ΔOI: P 158 +3,116 ｜ C 165 +386 ｜ P 145 +268
仓位参考: Max Pain 158 ｜ Call Wall 160（+1.2%）（OI 0.9k） ｜ Put Wall 158（-0.1%）（OI 3.1k）
量化解读： 存量 Put 重｜ATM IV 36.2%｜历史 Rank 62%（近端代理）｜IV/RV 1.50×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 159,638 股

📆 12-31 Forward Structure
存量OI: C 2.5k / P 3.5k，今日变化ΔOI: C +0.3k / P +1.2k（新行权价 C 6 / P 6），平值价格ATM: C $3.20 / P $3.62 ｜ ATM IV 32.9%，净 delta 敞口 -16k shares
Top ΔOI: P 155 +511 ｜ P 145 +345
仓位参考: Max Pain 160 ｜ Put Wall 155（-2.0%，弱）（OI 0.6k）
量化解读： 存量 Put 重｜ATM IV 32.9%｜历史 Rank 62%（近端代理）｜IV/RV 1.37×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 16,066 股

📆 01-08 Forward Structure
存量OI: C 1.0k / P 1.0k，今日变化ΔOI: C +0.7k / P +0.5k（新行权价 C 0.2k / P 49），平值价格ATM: C $4.76 / P $5.75 ｜ ATM IV 33.2%，净 delta 敞口 21k shares
Top ΔOI: C 160 +540 ｜ P 154 +62
仓位参考: Max Pain 158 ｜ Call Wall 160（+1.2%）（OI 0.5k） ｜ Put Wall 155（-2.0%，弱）（OI 0.1k）
量化解读： 存量两侧均衡｜ATM IV 33.2%｜历史 Rank 62%（近端代理）｜IV/RV 1.38×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 21,119 股

📆 01-15 Forward Structure
存量OI: C 70.4k / P 96.2k，今日变化ΔOI: C -1.4k / P +10.2k，平值价格ATM: C $5.10 / P $4.95 ｜ ATM IV 31.3%，净 delta 敞口 -55k shares
Top ΔOI: P 152 +1,319
仓位参考: Max Pain 150 ｜ Call Wall 165（+4.3%，弱）（OI 5.0k） ｜ Put Wall 150（-5.2%，弱）（OI 7.7k）
量化解读： 存量 Put 重｜ATM IV 31.3%｜历史 Rank 62%（近端代理）｜IV/RV 1.30×（近似）｜净 delta 敞口 负 54,628 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-21/XBI_morning.json