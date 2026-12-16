# 期权晚报 2026-12-16（快照 16:40 ET）

📊 市场环境

SPY $696.15 ｜ QQQ $638.94
VIX 23.77 ↓6.4%（5D +14.7%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 22.6（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-11-26 01:05） —— 已自动降级 ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-16 08:30　【高】零售销售 MoM　预测 0 ｜ 实际 0 ｜ 前值 0.3　✅ 今日已公布
- 周四 12-17 08:30　【高】新屋开工　预测 1.254 ｜ 实际 待公布 ｜ 前值 1.309
- 周四 12-17 08:30　【高】建筑许可 Prel　预测 1.31 ｜ 实际 待公布 ｜ 前值 1.295

🔍 重点速览
🔴 **Gamma Regime 切换**: POSITIVE → NEGATIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）


## XBI---YAHOO

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
XBI: 今开 157.14 → 收盘 156.50（-0.4%） ｜ 今日高 157.48 ｜ 低 153.60 ｜ 昨收 155.01 → 收盘 156.50（+1.0%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-23，窗口结束前不做对错判定）

Options: P/C成交量 1.60 | OI比 0.59 | ATM IV 42.4% | Skew 10.6pp | Term 0.87 | ExpMove ±2.7%（近端） | Rank 86%
量化视角： IV 历史高位（Rank 86%，期权偏贵）｜期限结构倒挂（Term 0.87，近月 IV 高于远月）｜保护溢价显著（Skew 10.6pp，Put 明显贵于 Call）｜⚠️ 重点观察：存量 Call 重（OI比 0.59）+ 当日成交偏 Put（P/C量 1.60）——结构背离，买/卖方向不可观测——观察点，非方向信号
   ⇒ Put/Call Volume: 1.60×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 0.59×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-18（2D）±2.7% ｜ 12-24（8D）±3.8% ｜ 12-31（15D）±5.3% ｜ 01-08（23D）±6.0%
   ⇒ IV–VIX Spread: +18.6pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) nan | GEX Change vs 上次快照 nan | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 待盘点 ｜ IV 有效性: VALID 434 / LOW 199 / INVALID 66
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: NO_CROSS
Put Wall 150（弱结构｜现价高于该位 4.3%）
最近结构参考: Put Wall 150（现价高于该位 4.3%）
量化视角： 正 Gamma（nan万，无历史分位）｜GEX 变化（nan万）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 150（Put Wall，弱结构） / 145（MaxPain，仅结算参考）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 145.0P — Vol 26 | 最新价 $1.92 | OI 4084→4189 (ΔOI +105张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: LOW | 完整度: HIGH
   ⇒ 净增105张（量数据缺失），以日内换手为主
12-24 163.0C — Vol 132 | 最新价 $0.96 | OI 132→236 (ΔOI +104张) | ΔOI/Volume 78.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增104张（+78.8% vs前日OI），连续性待观察（方向未知）
12-18 146.5P — Vol 1 | 最新价 $0.16 | OI 67→150 (ΔOI +83张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增83张（+123.9% vs前日OI），值得跟踪（方向未知）
01-15 158.0P — Vol 10 | 最新价 $7.24 | OI 2036→2116 (ΔOI +80张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: LOW | 完整度: HIGH
   ⇒ 净增80张（量数据缺失），以日内换手为主
12-24 149.5P — Vol 9 | 最新价 $1.00 | OI 7→78 (ΔOI +71张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增71张（+1014.3% vs前日OI），值得跟踪（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 443 张（Put 339 / Call 104），跨 3 个期限｜近端保护（2 档，距现价 ≤5%，权利金合计约 $0M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-18  C +32 / P +56 ｜ Activity LOW ｜ 2D
12-24  C +51 / P -24 ｜ Activity LOW ｜ 8D
12-31  C +4 / P +0 ｜ Activity LOW ｜ 15D
01-08  C +0 / P +0 ｜ Activity LOW ｜ 23D

📆 12-18 Forward Structure
存量OI: C 175.9k / P 103.1k，今日变化ΔOI: C +32 / P +56，平值价格ATM: C $2.06 / P $2.10 ｜ ATM IV 42.4%，净 delta 敞口 2k shares
Top ΔOI: C 164 -84 ｜ P 148 +71 ｜ C 159 +65
仓位参考: Max Pain 145 ｜ Put Wall 147（-6.1%，弱）（OI 7.8k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 42.4%｜历史 Rank 86%（近端代理）｜IV/RV 1.41×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 2,337 股

12-24（Activity LOW）仓位参考: Max Pain 153 ｜ Call Wall 155（-1.0%，弱）（OI 0.3k） ｜ Put Wall 148（-5.4%，弱）（OI 0.2k）

12-31（Activity LOW）仓位参考: Max Pain 159 ｜ Put Wall 150（-4.2%，弱）（OI 0.3k）

01-08（Activity LOW）仓位参考: Max Pain 158 ｜ Call Wall 159（+1.6%，弱）（OI 41） ｜ Put Wall 147（-6.1%，弱）（OI 66）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location ? | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-16/XBI_evening.json