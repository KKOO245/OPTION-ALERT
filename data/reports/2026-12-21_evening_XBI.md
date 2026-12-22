# 期权晚报 2026-12-21（快照 21:35 ET）

📊 市场环境

SPY $731.48 ｜ QQQ $677.99
VIX 17.00 ↓2.2%（5D -30.9%） ｜ Vol Regime: NORMAL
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
🟡 **近现价集中开仓**: 12-24 158P ΔOI +3,116（距现价 -0.1%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-24 158P ΔOI +3,116 占该期限总 OI 32.0%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## XBI---YAHOO

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
XBI: 今开 158.90 → 收盘 158.12（-0.5%） ｜ 今日高 159.61 ｜ 低 157.75 ｜ 昨收 158.43 → 收盘 158.12（-0.2%）
Target 等待验证: 3D 收盘涨跌 <= -0.02（3D） — PENDING（评估日 ≈ 2026-12-24，窗口结束前不做对错判定）

Options: P/C成交量 1.83 | OI比 1.73 | ATM IV 36.5% | Skew -6.8pp | Term 0.80 | ExpMove ±2.4%（近端） | Rank 63%
量化视角： IV 中性（Rank 63%）｜期限结构倒挂（Term 0.80，近月 IV 高于远月）｜Put 保护异常便宜（Skew -6.8pp，Put IV < Call IV）｜当日成交偏 Put（P/C量 1.83）——观察点，非方向信号
   ⇒ Put/Call Volume: 1.83×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 1.73×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 12-24（3D）±2.4% ｜ 12-31（10D）±3.5% ｜ 01-08（18D）±5.1% ｜ 01-15（25D）±5.8%
   ⇒ IV–VIX Spread: +19.5pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -2,898,559 | GEX Change vs 上次快照 -615,901 | Flip: Primary Flip: 159.36（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 93%（带内） ｜ IV 有效性: VALID 302 / LOW 164 / INVALID 57
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 159.36（全链重定价，覆盖 93%）
Put Wall 150（弱结构｜现价高于该位 5.4%）
最近结构参考: Flip 159（现价低于该位 0.8%）
量化视角： 负 Gamma（290万，无历史分位）｜负 Gamma 加深（62万）｜现价位于 Flip 下方 0.78%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 150（Put Wall，弱结构） / 158（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 159（全链重定价，覆盖 93%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 75.0P — Vol 1,096 | 最新价 $0.06 | OI 0→7918 (ΔOI +7918张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增7918张（前日OI缺失），值得跟踪（方向未知）
12-24 158.0P — Vol 742 | 最新价 $1.40 | OI 7→3123 (ΔOI +3116张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3116张（+44514.3% vs前日OI），连续性待观察（方向未知）
01-15 152.0P — Vol 40 | 最新价 $2.04 | OI 79→1398 (ΔOI +1319张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1319张（+1669.6% vs前日OI），连续性待观察（方向未知）
01-15 130.0P — Vol 17 | 最新价 $0.06 | OI 4412→5105 (ΔOI +693张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增693张（+15.7% vs前日OI），值得跟踪（方向未知）
01-08 160.0C — Vol 12 | 最新价 $3.00 | OI 4→544 (ΔOI +540张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增540张（+13500.0% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 13,586 张（Put 13,046 / Call 540），跨 3 个期限｜近端保护（2 档，距现价 ≤5%，权利金合计约 $1M，买/卖方向不可观测）｜多期限 Put 集中加仓呈尾部对冲特征（买/卖方向不可观测）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +0.8k / P +4.2k ｜ Activity HIGH ｜ 3D（新行权价 C 1 / P 25）
12-31  C +0.3k / P +1.2k ｜ Activity HIGH ｜ 10D（新行权价 C 6 / P 6）
01-08  C +0.7k / P +0.5k ｜ Activity HIGH ｜ 18D（新行权价 C 0.2k / P 49）
01-15  C -1.4k / P +10.2k ｜ Activity HIGH ｜ 25D

📆 12-24 Forward Structure
存量OI: C 3.6k / P 6.2k，今日变化ΔOI: C +0.8k / P +4.2k（新行权价 C 1 / P 25），平值价格ATM: C $2.35 / P $1.40 ｜ ATM IV 36.5%，净 delta 敞口 -151k shares
Top ΔOI: P 158 +3,116 ｜ C 165 +386 ｜ P 145 +268
仓位参考: Max Pain 158 ｜ Call Wall 160（+1.2%）（OI 0.9k） ｜ Put Wall 158（-0.1%）（OI 3.1k）
量化解读： 存量 Put 重｜ATM IV 36.5%｜历史 Rank 63%（近端代理）｜IV/RV 1.53×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 150,787 股

📆 12-31 Forward Structure
存量OI: C 2.5k / P 3.5k，今日变化ΔOI: C +0.3k / P +1.2k（新行权价 C 6 / P 6），平值价格ATM: C $3.20 / P $2.35 ｜ ATM IV 33.3%，净 delta 敞口 -16k shares
Top ΔOI: P 155 +511 ｜ P 145 +345
仓位参考: Max Pain 160 ｜ Put Wall 155（-2.0%，弱）（OI 0.6k）
量化解读： 存量 Put 重｜ATM IV 33.3%｜历史 Rank 63%（近端代理）｜IV/RV 1.40×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 16,049 股

📆 01-08 Forward Structure
存量OI: C 1.0k / P 1.0k，今日变化ΔOI: C +0.7k / P +0.5k（新行权价 C 0.2k / P 49），平值价格ATM: C $4.76 / P $3.32 ｜ ATM IV 33.4%，净 delta 敞口 19k shares
Top ΔOI: C 160 +540 ｜ P 154 +62
仓位参考: Max Pain 158 ｜ Call Wall 160（+1.2%）（OI 0.5k） ｜ Put Wall 155（-2.0%，弱）（OI 0.1k）
量化解读： 存量两侧均衡｜ATM IV 33.4%｜历史 Rank 63%（近端代理）｜IV/RV 1.40×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 19,272 股

📆 01-15 Forward Structure
存量OI: C 70.4k / P 96.2k，今日变化ΔOI: C -1.4k / P +10.2k，平值价格ATM: C $5.04 / P $4.20 ｜ ATM IV 29.1%，净 delta 敞口 -58k shares
Top ΔOI: P 152 +1,319
仓位参考: Max Pain 150 ｜ Call Wall 165（+4.4%，弱）（OI 5.0k） ｜ Put Wall 150（-5.1%，弱）（OI 7.7k）
量化解读： 存量 Put 重｜ATM IV 29.1%｜历史 Rank 63%（近端代理）｜IV/RV 1.22×（近似）｜净 delta 敞口 负 57,937 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 1（? put_buy_confirmation）
验证状态: N=125 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=125）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-21/XBI_evening.json