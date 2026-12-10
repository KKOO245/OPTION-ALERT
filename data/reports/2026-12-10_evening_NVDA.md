# 期权晚报 2026-12-10（快照 16:40 ET）

📊 市场环境

SPY $703.50 ｜ QQQ $632.60
VIX 26.23 ↑26.5%（5D +42.1%） ｜ Vol Regime: STRESS
CNN 恐惧贪婪 24.1（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-10 21:40） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周四 12-10 08:30　【高】Core Inflation Rate MoM　预测 0.2 ｜ 实际 0.2 ｜ 前值 0.3　✅ 今日已公布
- 周四 12-10 08:30　【高】Core Inflation Rate YoY　预测 2.9 ｜ 实际 2.9 ｜ 前值 2.6　✅ 今日已公布
- 周四 12-10 08:30　【高】Inflation Rate MoM　预测 -0.1 ｜ 实际 -0.1 ｜ 前值 0.4　✅ 今日已公布
- 周四 12-10 08:30　【高】Inflation Rate YoY　预测 3.7 ｜ 实际 3.7 ｜ 前值 3.7　✅ 今日已公布

🔍 重点速览
🔴 **Vol Regime 升档**: ELEVATED → STRESS（vol_regime_v1）
   ⇒ 波动环境升档仅作环境标签，不判方向、不参与 Gate
🟡 **近现价集中开仓**: 12-16 130P ΔOI +1,443（距现价 +3.5%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-14 230C ΔOI +15,247 占该期限总 OI 10.0%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## NVDA---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
NVDA: 今开 130.77 → 收盘 125.57（-4.0%） ｜ 今日高 132.89 ｜ 低 125.08 ｜ 昨收 132.82 → 收盘 125.57（-5.5%）
Target 等待验证: 3D 收盘涨跌 <= -0.02（3D） — PENDING（评估日 ≈ 2026-12-15，窗口结束前不做对错判定）

Options: P/C成交量 0.54 | OI比 0.59 | ATM IV 71.5% | Skew 5.7pp | Term 1.12 | ExpMove ±0.0%（近端） | Rank 88%
量化视角： IV 历史高位（Rank 88%，期权偏贵）｜期限结构正常（Term 1.12）｜保护溢价中性（Skew 5.7pp）｜存量 Call 偏重（OI比 0.59）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.54×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.59×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-11（1D）±0.0% ｜ 12-14（4D）±5.6% ｜ 12-16（6D）±7.7% ｜ 12-18（8D）±0.0%
   ⇒ IV–VIX Spread: +45.3pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -155,878,781 | GEX Change vs 上次快照 -94,673,931 | Flip: Primary Flip: 131.18（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 1196 / LOW 269 / INVALID 1607
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 131.18（全链重定价，覆盖 100%）
最近结构参考: Flip 131（现价低于该位 4.3%）
量化视角： 负 Gamma（1.56亿，无历史分位）｜负 Gamma 加深（9467万）｜现价位于 Flip 下方 4.28%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 135（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 131（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 150.0C — Vol 49,018 | 最新价 $0.49 | OI 31415→48287 (ΔOI +16872张) | ΔOI/Volume 34.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增16872张（+53.7% vs前日OI），连续性待观察（方向未知）
12-11 145.0C — Vol 29,935 | 最新价 $0.94 | OI 13657→23312 (ΔOI +9655张) | ΔOI/Volume 32.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9655张（+70.7% vs前日OI），连续性待观察（方向未知）
12-11 140.0C — Vol 60,831 | 最新价 $1.94 | OI 31679→41055 (ΔOI +9376张) | ΔOI/Volume 15.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9376张（+29.6% vs前日OI），连续性待观察（方向未知）
12-11 125.0P — Vol 23,810 | 最新价 $1.84 | OI 12713→21327 (ΔOI +8614张) | ΔOI/Volume 36.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8614张（+67.8% vs前日OI），连续性待观察（方向未知）
12-11 107.0P — Vol 318 | 最新价 $0.26 | OI 1015→7063 (ΔOI +6048张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6048张（+595.9% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 50,565 张（Put 14,662 / Call 35,903），跨 1 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $2M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-11  C +123.9k / P +66.0k ｜ Activity HIGH ｜ 1D
12-14  C +48.4k / P +14.3k ｜ Activity HIGH ｜ 4D
12-16  C +9.2k / P +6.7k ｜ Activity HIGH ｜ 6D
12-18  C +22.1k / P +10.2k ｜ Activity MEDIUM △ ｜ 8D

📆 12-11 Forward Structure
存量OI: C 728.2k / P 430.5k，今日变化ΔOI: C +123.9k / P +66.0k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 55.9%，净 delta 敞口 -210k shares
Top ΔOI: P 117 +17,040 ｜ C 150 +16,523 ｜ C 140 +12,682
仓位参考: Max Pain 135 ｜ Call Wall 135（+7.5%，弱）（OI 18.2k） ｜ Put Wall 120（-4.4%，弱）（OI 23.1k）
量化解读： 存量 Call 重｜ATM IV 55.9%｜历史 Rank 88%（近端代理）｜IV/RV 0.45×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 210,470 股

📆 12-14 Forward Structure
存量OI: C 105.2k / P 46.5k，今日变化ΔOI: C +48.4k / P +14.3k，平值价格ATM: C $3.35 / P $3.65 ｜ ATM IV 67.3%，净 delta 敞口 -109k shares
仓位参考: Max Pain 134 ｜ Call Wall 130（+3.5%，弱）（OI 3.7k） ｜ Put Wall 130（+3.5%，弱）（OI 5.0k）
量化解读： 存量 Call 重｜ATM IV 67.3%｜历史 Rank 88%（近端代理）｜IV/RV 0.54×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 108,901 股

📆 12-16 Forward Structure
存量OI: C 38.3k / P 27.7k，今日变化ΔOI: C +9.2k / P +6.7k，平值价格ATM: C $4.61 / P $5.05 ｜ ATM IV 74.2%，净 delta 敞口 -152k shares
Top ΔOI: P 130 +1,443 ｜ C 135 +1,158
仓位参考: Max Pain 132 ｜ Call Wall 135（+7.5%，弱）（OI 1.9k） ｜ Put Wall 125（-0.5%）（OI 5.7k）
量化解读： 存量 Call 重｜ATM IV 74.2%｜历史 Rank 88%（近端代理）｜IV/RV 0.60×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 151,969 股

12-18（MEDIUM △）Top ΔOI: 165C +5,500 ｜ 145C +4,619
12-18（MEDIUM △）仓位参考: Max Pain 160 ｜ Call Wall 130（+3.5%，弱）（OI 32.3k） ｜ Put Wall 120（-4.4%，弱）（OI 68.3k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 1（? put_buy_confirmation）
验证状态: N=118 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=118）
环境: Vol STRESS（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-10/NVDA_evening.json