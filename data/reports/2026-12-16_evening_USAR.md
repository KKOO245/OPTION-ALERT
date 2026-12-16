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
🔴 **事件差分**: 12-18（2D）ATM IV 142.2% vs 12-24 112.2%（差 +30.0pp），覆盖 零售销售 MoM、新屋开工、建筑许可 Prel
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-31 4P ΔOI +106（距现价 +0.9%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## USAR---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
USAR: 今开 5.25 → 收盘 4.46（-15.0%） ｜ 今日高 4.84 ｜ 低 4.37 ｜ 昨收 4.69 → 收盘 4.46（-4.9%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-23，窗口结束前不做对错判定）

Options: P/C成交量 0.58 | OI比 0.49 | ATM IV 142.2% | Skew -11.4pp | Term 0.84 | ExpMove ±8.3%（近端） | Rank 79%
量化视角： IV 历史高位（Rank 79%，期权偏贵）｜期限结构倒挂（Term 0.84，近月 IV 高于远月）｜Put 保护异常便宜（Skew -11.4pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.49）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.58×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.49×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-18（2D）±8.3% ｜ 12-24（8D）±14.1% ｜ 12-31（15D）±18.2% ｜ 01-08（23D）±23.1%
   ⇒ IV–VIX Spread: +118.5pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 1,550,440 | GEX Change vs 上次快照 149,672 | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 82%（带内） ｜ IV 有效性: VALID 138 / LOW 103 / INVALID 147
结构观察区: NO_CROSS
量化视角： 正 Gamma（155万，无历史分位）｜正 Gamma 增强（+15万）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 9（MaxPain，仅结算参考）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 8.0C — Vol 9,352 | 最新价 $0.07 | OI 18795→42347 (ΔOI +23552张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增23552张（+125.3% vs前日OI），连续性待观察（方向未知）
12-31 7.0C — Vol 50 | 最新价 $0.06 | OI 214→4174 (ΔOI +3960张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3960张（+1850.5% vs前日OI），连续性待观察（方向未知）
12-18 6.0P — Vol 2,550 | 最新价 $1.32 | OI 1644→4920 (ΔOI +3276张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3276张（+199.3% vs前日OI），连续性待观察（方向未知）
12-18 6.0C — Vol 2,263 | 最新价 $0.01 | OI 126→2684 (ΔOI +2558张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2558张（+2030.2% vs前日OI），连续性待观察（方向未知）
12-18 5.5C — Vol 4,277 | 最新价 $0.03 | OI 13→2339 (ΔOI +2326张) | ΔOI/Volume 54.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2326张（+17892.3% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 35,672 张（Put 3,276 / Call 32,396），跨 3 个期限｜有实质成本保护 1 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-18  C +4.3k / P -4.2k ｜ Activity HIGH ｜ 2D
12-24  C +0.6k / P +0.8k ｜ Activity HIGH ｜ 8D
12-31  C +0.5k / P +28 ｜ Activity HIGH ｜ 15D
01-08  C +0.2k / P +0.3k ｜ Activity HIGH ｜ 23D

📆 12-18 Forward Structure
存量OI: C 111.3k / P 54.2k，今日变化ΔOI: C +4.3k / P -4.2k，平值价格ATM: C $0.16 / P $0.21 ｜ ATM IV 142.2%，净 delta 敞口 524k shares
Top ΔOI: P 11 -2,144 ｜ P 8 -1,258
仓位参考: Max Pain 9
量化解读： 存量 Call 重｜ATM IV 142.2%｜历史 Rank 79%（近端代理）｜IV/RV 1.22×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 523,764 股

📆 12-24 Forward Structure
存量OI: C 6.5k / P 2.2k，今日变化ΔOI: C +0.6k / P +0.8k，平值价格ATM: C $0.29 / P $0.34 ｜ ATM IV 112.2%，净 delta 敞口 -29k shares
Top ΔOI: P 4 +227
仓位参考: Max Pain 6 ｜ Put Wall 4.5（+0.9%，弱）（OI 0.3k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 112.2%｜历史 Rank 79%（近端代理）｜IV/RV 0.96×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 28,986 股

📆 12-31 Forward Structure
存量OI: C 10.5k / P 1.9k，今日变化ΔOI: C +0.5k / P +28，平值价格ATM: C $0.39 / P $0.42 ｜ ATM IV 117.8%，净 delta 敞口 22k shares
Top ΔOI: P 4 +106
仓位参考: Max Pain 6 ｜ Put Wall 4.5（+0.9%，弱）（OI 0.2k）
量化解读： 存量 Call 重｜ATM IV 117.8%｜历史 Rank 79%（近端代理）｜IV/RV 1.01×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 21,566 股

📆 01-08 Forward Structure
存量OI: C 3.2k / P 1.2k，今日变化ΔOI: C +0.2k / P +0.3k，平值价格ATM: C $0.51 / P $0.52 ｜ ATM IV 111.0%，净 delta 敞口 -17k shares
仓位参考: Max Pain 6
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 111.0%｜历史 Rank 79%（近端代理）｜IV/RV 0.95×（近似）｜净 delta 敞口 负 16,554 股

📅 事件差分（观察，非因果）: 12-18（2D）ATM IV 142.2% vs 12-24 112.2%（差 +30.0pp）——覆盖 零售销售 MoM、新屋开工、建筑许可 Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime DOWN | Location ? | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-16/USAR_evening.json