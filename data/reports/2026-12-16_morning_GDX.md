# 期权晨报 2026-12-16（快照 09:08 ET）

📊 市场环境

SPY $697.07 ｜ QQQ $638.94
VIX 24.38 ↓4.0%（5D +17.6%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 22.6（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-16 14:08） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-16 08:30　【高】零售销售 MoM　预测 0 ｜ 实际 0 ｜ 前值 0.3　✅ 今日已公布
- 周四 12-17 08:30　【高】新屋开工　预测 1.254 ｜ 实际 待公布 ｜ 前值 1.309
- 周四 12-17 08:30　【高】建筑许可 Prel　预测 1.31 ｜ 实际 待公布 ｜ 前值 1.295

🔍 重点速览
🟡 **事件差分**: 12-18 ATM IV 58.3% vs 12-21 46.6%（差 +11.7pp）
   ⇒ 覆盖事件的期限隐含波动相对相邻期限偏高（观察，非因果）
🟡 **近现价集中开仓**: 12-18 78C ΔOI +1,062（距现价 +4.6%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-21 80C ΔOI +1,630 占该期限总 OI 33.8%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## GDX---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
GDX  昨收 76.47 → 今开 76.71（+0.3%） | 较昨收变动（含盘初走势） ｜ 今日高 77.72 ｜ 低 76.28

Options: P/C成交量 0.77 | OI比 0.61 | ATM IV 57.8% | Skew -1.4pp | Term 0.82 | ExpMove ±4.7%（近端） | Rank 90%
量化视角： IV 历史高位（Rank 90%，期权偏贵）｜期限结构倒挂（Term 0.82，近月 IV 高于远月）｜Put 保护异常便宜（Skew -1.4pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.61）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.77×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.61×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-18（2D）±4.7% ｜ 12-21（5D）±5.3% ｜ 12-23（7D）±6.7% ｜ 12-24（8D）±6.6%
   ⇒ IV–VIX Spread: +33.5pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -127,595,234 | GEX Change vs 上次快照 -40,048,725 | Flip: Primary Flip: 78.78（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 92%（带内） ｜ IV 有效性: VALID 626 / LOW 258 / INVALID 504
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 78.78（全链重定价，覆盖 92%）
Put Wall 75（现价低于该位 0.6%）
最近结构参考: Put Wall 75（现价低于该位 0.6%）
量化视角： 负 Gamma（1.28亿，无历史分位）｜负 Gamma 加深（4005万）｜现价位于 Flip 下方 5.33%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 75（Put Wall） / 76（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 79（全链重定价，覆盖 92%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 60.0P — Vol 4,107 | 最新价 $0.30 | OI 13130→16954 (ΔOI +3824张) | ΔOI/Volume 93.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3824张（+29.1% vs前日OI），连续性待观察（方向未知）
01-08 77.0P — Vol 2,501 | 最新价 $3.93 | OI 28→2519 (ΔOI +2491张) | ΔOI/Volume 99.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2491张（+8896.4% vs前日OI），连续性待观察（方向未知）
12-21 80.0C — Vol 1,650 | 最新价 $0.51 | OI 108→1738 (ΔOI +1630张) | ΔOI/Volume 98.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1630张（+1509.3% vs前日OI），连续性待观察（方向未知）
12-31 78.0C — Vol 1,179 | 最新价 $2.25 | OI 31→1184 (ΔOI +1153张) | ΔOI/Volume 97.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1153张（+3719.3% vs前日OI），连续性待观察（方向未知）
01-15 85.0P — Vol 134 | 最新价 $9.94 | OI 14109→15237 (ΔOI +1128张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增1128张（+8.0% vs前日OI），值得跟踪（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 10,226 张（Put 7,443 / Call 2,783），跨 4 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $2M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 11.6k / P 7.1k，今日成交量: C 3.0k / P 2.3k，平值价格ATM: C $1.94 / P $0.28 ｜ ATM IV 57.8%，预期波动 ±3.0%，Max Pain 76
Top ΔOI: C 80 +688 ｜ P 76 +539 ｜ P 73 +370

📆 Forward Expiration Structure

12-18  C +3.2k / P -3.0k ｜ Activity HIGH ｜ 2D
12-21  C +1.7k / P +35 ｜ Activity HIGH ｜ 5D
12-23  C +54 / P +60 ｜ Activity HIGH ｜ 7D
12-24  C +1.0k / P +0.1k ｜ Activity HIGH ｜ 8D

📆 12-18 Forward Structure
存量OI: C 460.8k / P 387.9k，今日变化ΔOI: C +3.2k / P -3.0k，平值价格ATM: C $2.56 / P $0.92 ｜ ATM IV 58.3%，净 delta 敞口 298k shares
Top ΔOI: P 80 -1,958 ｜ C 78 +1,062
仓位参考: Max Pain 80 ｜ Call Wall 75（+0.6%，弱）（OI 9.9k） ｜ Put Wall 75（+0.6%，弱）（OI 60.5k）
量化解读： 存量 Call 重｜ATM IV 58.3%｜历史 Rank 90%（近端代理）｜IV/RV 1.31×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 298,474 股

📆 12-21 Forward Structure
存量OI: C 3.4k / P 1.5k，今日变化ΔOI: C +1.7k / P +35，平值价格ATM: C $2.70 / P $1.25 ｜ ATM IV 46.6%，净 delta 敞口 33k shares
Top ΔOI: C 80 +1,630 ｜ P 76 +26 ｜ C 81 +10
仓位参考: Max Pain 80 ｜ Put Wall 74（-0.8%，弱）（OI 0.5k）
量化解读： 存量 Call 重｜ATM IV 46.6%｜历史 Rank 90%（近端代理）｜IV/RV 1.04×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 33,194 股

📆 12-23 Forward Structure
存量OI: C 0.5k / P 0.1k，今日变化ΔOI: C +54 / P +60，平值价格ATM: C $3.40 / P $1.58 ｜ ATM IV 49.8%，净 delta 敞口 -2k shares
Top ΔOI: P 80 +44 ｜ C 82 +22 ｜ P 75 +15
仓位参考: Max Pain 80 ｜ Put Wall 75（+0.6%，弱）（OI 15）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 49.8%｜历史 Rank 90%（近端代理）｜IV/RV 1.12×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 2,375 股

📆 12-24 Forward Structure
存量OI: C 22.5k / P 7.2k，今日变化ΔOI: C +1.0k / P +0.1k，平值价格ATM: C $3.19 / P $1.74 ｜ ATM IV 49.8%，净 delta 敞口 12k shares
Top ΔOI: C 80 +133 ｜ C 76 +88
仓位参考: Max Pain 78 ｜ Put Wall 70（-6.1%，弱）（OI 1.1k）
量化解读： 存量 Call 重｜ATM IV 49.8%｜历史 Rank 90%（近端代理）｜IV/RV 1.12×（近似）｜净 delta 敞口 正 11,635 股

📅 事件差分（观察，非因果）: 12-18（2D）ATM IV 58.3% vs 12-21 46.6%（差 +11.7pp）——覆盖 零售销售 MoM、新屋开工、建筑许可 Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location near_put_concentration | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 1（? put_buy_confirmation）
验证状态: N=125 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=125）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-16/GDX_morning.json