# 期权晚报 2026-11-30（快照 16:40 ET）

📊 市场环境

SPY $732.92 ｜ QQQ $658.15
VIX 21.96 ↓7.8%（5D -17.5%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 29.1（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据来源：全部更新自 2026-11-30

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周二 12-01 10:00　【高】ISM 制造业 PMI　预测 55 ｜ 实际 待公布 ｜ 前值 55.5
- 周二 12-01 10:00　【高】职位空缺(JOLTS) Job Openings　预测 7.45 ｜ 实际 待公布 ｜ 前值 7.523
- 周四 12-03 10:00　【高】ISM 非制造业 PMI　预测 54.5 ｜ 实际 待公布 ｜ 前值 54.5
- 周五 12-04 08:30　【高】Non Farm Payrolls　预测 90 ｜ 实际 待公布 ｜ 前值 165
- 周五 12-04 08:30　【高】失业率　预测 4.1 ｜ 实际 待公布 ｜ 前值 4.1
- 周五 12-04 10:00　【高】密歇根消费者信心 Consumer Sentiment Prel　预测 53 ｜ 实际 待公布 ｜ 前值 51

🔍 重点速览
🟡 **近现价集中开仓**: 12-02 80C ΔOI +184（距现价 +2.6%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-04 78C ΔOI +14,194 占该期限总 OI 13.7%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## GDX

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
GDX: 今开 77.40 → 收盘 77.99（+0.8%） ｜ 今日高 78.84 ｜ 低 77.37 ｜ 昨收 79.18 → 收盘 77.99（-1.5%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-07，窗口结束前不做对错判定）

Options: P/C成交量 1.08 | OI比 1.14 | ATM IV 51.8% | Skew 37.2pp | Term 0.90 | ExpMove ±3.0%（近端） | Rank 83%
量化视角： IV 历史高位（Rank 83%，期权偏贵）｜期限结构倒挂（Term 0.90，近月 IV 高于远月）｜保护溢价显著（Skew 37.2pp，Put 明显贵于 Call）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 1.08×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 1.14×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-02（2D）±3.0% ｜ 12-04（4D）±4.6% ｜ 12-07（7D）±5.1% ｜ 12-09（9D）±6.5%
   ⇒ IV–VIX Spread: +29.9pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 24,533,628 | GEX Change vs 上次快照 -4,143,523 | Flip: Primary Flip: 75.47（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 98%（带内） ｜ IV 有效性: VALID 554 / LOW 183 / INVALID 567
结构观察区: Primary Flip 75.47（全链重定价，覆盖 98%）
Put Wall 75（弱结构｜现价高于该位 4.0%）
最近结构参考: Flip 75（现价高于该位 3.3%）
量化视角： 正 Gamma（2453万，无历史分位）｜正 Gamma 减弱（414万）｜现价位于 Flip 上方 3.33%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 75（Put Wall，弱结构） / 75（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 75（全链重定价，覆盖 98%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-04 78.0C — Vol 561 | 最新价 $1.83 | OI 526→14720 (ΔOI +14194张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增14194张（+2698.5% vs前日OI），连续性待观察（方向未知）
12-04 80.5C — Vol 117 | 最新价 $0.85 | OI 286→14251 (ΔOI +13965张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增13965张（+4882.9% vs前日OI），连续性待观察（方向未知）
12-04 65.0P — Vol 5 | 最新价 $0.03 | OI 1952→6321 (ΔOI +4369张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4369张（+223.8% vs前日OI），连续性待观察（方向未知）
12-18 90.0C — Vol 324 | 最新价 $0.41 | OI 22376→25722 (ΔOI +3346张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增3346张（+14.9% vs前日OI），值得跟踪（方向未知）
量化视角： 4 个事件合计 ΔOI ≈ 35,874 张（Put 4,369 / Call 31,505），跨 2 个期限｜远端彩票/名义（1 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-02  C +0.9k / P +0.2k ｜ Activity HIGH ｜ 2D
12-04  C +29.3k / P +5.2k ｜ Activity HIGH ｜ 4D
12-07  C +78 / P +40 ｜ Activity MEDIUM △ ｜ 7D
12-09  C +72 / P +19 ｜ Activity HIGH ｜ 9D

📆 12-02 Forward Structure
存量OI: C 2.1k / P 1.6k，今日变化ΔOI: C +0.9k / P +0.2k，平值价格ATM: C $1.16 / P $1.18 ｜ ATM IV 51.6%，净 delta 敞口 7k shares
Top ΔOI: C 84 +302 ｜ C 82 +250 ｜ C 80 +184
仓位参考: Max Pain 74 ｜ Call Wall 82（+5.1%，弱）（OI 0.4k）
量化解读： 存量 Call 重｜ATM IV 51.6%｜历史 Rank 83%（近端代理）｜IV/RV 0.87×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 6,743 股

📆 12-04 Forward Structure
存量OI: C 77.7k / P 26.1k，今日变化ΔOI: C +29.3k / P +5.2k，平值价格ATM: C $1.83 / P $1.75 ｜ ATM IV 54.3%，净 delta 敞口 1.1M shares
Top ΔOI: C 78 +14,194 ｜ C 80 +13,965
仓位参考: Max Pain 76 ｜ Call Wall 76（-2.6%，弱）（OI 20.1k） ｜ Put Wall 75（-3.8%，弱）（OI 1.4k）
量化解读： 存量 Call 重｜ATM IV 54.3%｜历史 Rank 83%（近端代理）｜IV/RV 0.91×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 1,145,498 股

12-07（MEDIUM △）Top ΔOI: 77P +38 ｜ 85C +27
12-07（MEDIUM △）仓位参考: Max Pain 74 ｜ Call Wall 77（-1.3%）（OI 0.6k）

📆 12-09 Forward Structure
存量OI: C 0.4k / P 77，今日变化ΔOI: C +72 / P +19，平值价格ATM: C $2.90 / P $2.20 ｜ ATM IV 50.0%，净 delta 敞口 3k shares
Top ΔOI: C 78 +17 ｜ C 77 +10
仓位参考: Max Pain 73 ｜ Call Wall 83（+6.4%，弱）（OI 0.1k） ｜ Put Wall 73（-6.4%）（OI 34）
量化解读： 存量 Call 重｜ATM IV 50.0%｜历史 Rank 83%（近端代理）｜IV/RV 0.84×（近似）｜净 delta 敞口 正 2,894 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-11-30/GDX_evening.json