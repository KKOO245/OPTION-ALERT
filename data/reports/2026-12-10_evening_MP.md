# 期权晚报 2026-12-10（快照 16:40 ET）

📊 市场环境

SPY $703.50 ｜ QQQ $632.60
VIX 26.23 ↑26.5%（5D +42.1%） ｜ Vol Regime: STRESS
CNN 恐惧贪婪 24.1（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-11-23 17:05） —— 已自动降级 ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周四 12-10 08:30　【高】Core Inflation Rate MoM　预测 0.2 ｜ 实际 0.2 ｜ 前值 0.3　✅ 今日已公布
- 周四 12-10 08:30　【高】Core Inflation Rate YoY　预测 2.9 ｜ 实际 2.9 ｜ 前值 2.6　✅ 今日已公布
- 周四 12-10 08:30　【高】Inflation Rate MoM　预测 -0.1 ｜ 实际 -0.1 ｜ 前值 0.4　✅ 今日已公布
- 周四 12-10 08:30　【高】Inflation Rate YoY　预测 3.7 ｜ 实际 3.7 ｜ 前值 3.7　✅ 今日已公布

🔍 重点速览
🔴 **Gamma Regime 切换**: POSITIVE → NEGATIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）
🔴 **Vol Regime 升档**: ELEVATED → STRESS（vol_regime_v1）
   ⇒ 波动环境升档仅作环境标签，不判方向、不参与 Gate


## MP---YAHOO

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
MP: 今开 38.07 → 收盘 36.29（-4.7%） ｜ 今日高 39.03 ｜ 低 35.85 ｜ 昨收 38.73 → 收盘 36.29（-6.3%）
Target 等待验证: 3D 收盘涨跌 <= -0.02（3D） — PENDING（评估日 ≈ 2026-12-15，窗口结束前不做对错判定）

Options: P/C成交量 1.57 | OI比 0.36 | ATM IV 68.8% | Skew -19.1pp | Term 0.99 | ExpMove ±5.2%（近端） | Rank 51%
量化视角： IV 中性（Rank 51%）｜期限结构正常（Term 0.99）｜Put 保护异常便宜（Skew -19.1pp，Put IV < Call IV）｜⚠️ 重点观察：存量 Call 重（OI比 0.36）+ 当日成交偏 Put（P/C量 1.57）——结构背离，买/卖方向不可观测——观察点，非方向信号
   ⇒ Put/Call Volume: 1.57×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 0.36×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-11（1D）±5.2% ｜ 12-18（8D）±9.1% ｜ 12-24（14D）±16.1% ｜ 12-31（21D）±13.2%
   ⇒ IV–VIX Spread: +42.6pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -304,611 | GEX Change vs 上次快照 -3,522,237 | Flip: Primary Flip: 36.40（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 281 / LOW 88 / INVALID 25
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 36.40（全链重定价，覆盖 99%）
最近结构参考: Flip 36（现价低于该位 0.3%）
量化视角： 负 Gamma（30万，无历史分位）｜由正转负（352万）｜现价位于 Flip 下方 0.29%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 38（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 36（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 40.0C — Vol 171 | 最新价 $1.30 | OI 10042→10389 (ΔOI +347张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: LOW | 完整度: HIGH
   ⇒ 净增347张（量数据缺失），以日内换手为主
12-18 37.0C — Vol 387 | 最新价 $2.90 | OI 102→342 (ΔOI +240张) | ΔOI/Volume 62.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增240张（+235.3% vs前日OI），连续性待观察（方向未知）
12-11 39.5C — Vol 87 | 最新价 $0.60 | OI 144→345 (ΔOI +201张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增201张（+139.6% vs前日OI），值得跟踪（方向未知）
12-11 37.0C — Vol 44 | 最新价 $1.47 | OI 129→237 (ΔOI +108张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增108张（+83.7% vs前日OI），值得跟踪（方向未知）
12-11 35.0P — Vol 24 | 最新价 $0.15 | OI 323→429 (ΔOI +106张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增106张（+32.8% vs前日OI），值得跟踪（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 1,002 张（Put 106 / Call 896），跨 2 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-11  C +47 / P +70 ｜ Activity LOW ｜ 1D
12-18  C -8 / P +5 ｜ Activity LOW ｜ 8D
12-24  C +0 / P +0.1k ｜ Activity MEDIUM △ ｜ 14D
12-31  C -8 / P +29 ｜ Activity LOW ｜ 21D

📆 12-11 Forward Structure
存量OI: C 10.7k / P 3.9k，今日变化ΔOI: C +47 / P +70，平值价格ATM: C $0.91 / P $0.96 ｜ ATM IV 68.8%，净 delta 敞口 -9k shares
Top ΔOI: P 36 +161 ｜ P 33 -88
仓位参考: Max Pain 38 ｜ Call Wall 38（+4.7%，弱）（OI 1.0k） ｜ Put Wall 35（-3.6%，弱）（OI 0.4k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 68.8%｜历史 Rank 51%（近端代理）｜IV/RV 1.14×（近似）｜净 delta 敞口 负 9,373 股

12-18（Activity LOW）仓位参考: Max Pain 40 ｜ Put Wall 35（-3.6%）（OI 6.9k）

12-24（MEDIUM △）仓位参考: Max Pain 41

12-31（Activity LOW）仓位参考: Max Pain 40 ｜ Put Wall 33（-9.1%，弱）（OI 93）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 3 ｜ ? 1（? put_buy_confirmation）
验证状态: N=118 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=118）
环境: Vol STRESS（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-10/MP_evening.json