# 期权晨报 2026-12-08（快照 10:20 ET）

📊 市场环境

SPY $722.98 ｜ QQQ $646.89
VIX 22.74 ↓2.2%（5D +18.1%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 31.0（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据来源：全部更新自 2026-12-08

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-09 10:00　【高】成屋销售　预测 3.65 ｜ 实际 待公布 ｜ 前值 3.75
- 周三 12-09 14:00　【高】美联储利率决议　预测 4.25 ｜ 实际 待公布
- 周四 12-10 08:30　【高】Core Inflation Rate MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周四 12-10 08:30　【高】Core Inflation Rate YoY　预测 2.9 ｜ 实际 待公布 ｜ 前值 2.6
- 周四 12-10 08:30　【高】Inflation Rate MoM　预测 -0.1 ｜ 实际 待公布 ｜ 前值 0.4
- 周四 12-10 08:30　【高】Inflation Rate YoY　预测 3.7 ｜ 实际 待公布 ｜ 前值 3.7

🔍 重点速览
🟡 **近现价集中开仓**: 12-09 270P ΔOI +2,658（距现价 +0.1%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-10 269P ΔOI +19,779 占该期限总 OI 22.6%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## IWM

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
IWM  昨收 271.44 → 今开 271.97（+0.2%） | 较昨收变动（含盘初走势） ｜ 今日高 272.08 ｜ 低 269.29

Options: P/C成交量 1.43 | OI比 1.30 | ATM IV 27.1% | Skew 3.6pp | Term 0.78 | ExpMove ±1.5%（近端） | Rank 51%
量化视角： IV 中性（Rank 51%）｜期限结构倒挂（Term 0.78，近月 IV 高于远月）｜保护溢价中性（Skew 3.6pp）｜当日成交偏 Put（P/C量 1.43）——观察点，非方向信号
   ⇒ Put/Call Volume: 1.43×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 1.30×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 12-09（1D）±1.5% ｜ 12-10（2D）±2.0% ｜ 12-11（3D）±0.0% ｜ 12-14（6D）±2.6%
   ⇒ IV–VIX Spread: +4.4pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -1,065,964,632 | GEX Change vs 上次快照 -120,813,693 | Flip: Primary Flip: 281.34（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 95%（带内） ｜ IV 有效性: VALID 1333 / LOW 198 / INVALID 1371
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 281.34（全链重定价，覆盖 95%）
Put Wall 260（弱结构｜现价高于该位 3.7%）
最近结构参考: Put Wall 260（现价高于该位 3.7%）
量化视角： 负 Gamma（10.66亿，无历史分位）｜负 Gamma 加深（1.21亿）｜现价位于 Flip 下方 4.17%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 260（Put Wall，弱结构）；上方 273（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 281（全链重定价，覆盖 95%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 261.0P — Vol 39,873 | 最新价 $1.76 | OI 21619→46530 (ΔOI +24911张) | ΔOI/Volume 62.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增24911张（+115.2% vs前日OI），连续性待观察（方向未知）
12-10 269.0P — Vol 20,626 | 最新价 $1.90 | OI 370→20149 (ΔOI +19779张) | ΔOI/Volume 95.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增19779张（+5345.7% vs前日OI），连续性待观察（方向未知）
12-11 259.0P — Vol 16,420 | 最新价 $0.40 | OI 1631→15877 (ΔOI +14246张) | ΔOI/Volume 86.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增14246张（+873.5% vs前日OI），连续性待观察（方向未知）
12-18 262.0P — Vol 60,718 | 最新价 $1.94 | OI 39356→51240 (ΔOI +11884张) | ΔOI/Volume 19.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增11884张（+30.2% vs前日OI），连续性待观察（方向未知）
12-10 266.0P — Vol 9,153 | 最新价 $1.03 | OI 11648→20662 (ΔOI +9014张) | ΔOI/Volume 98.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9014张（+77.4% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 79,834 张（Put 79,834 / Call 0），跨 3 个期限｜近端保护（5 档，距现价 ≤5%，权利金合计约 $11M，买/卖方向不可观测）｜多期限 Put 集中加仓呈尾部对冲特征（买/卖方向不可观测）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 28.7k / P 37.3k，今日成交量: C 100.6k / P 143.4k，平值价格ATM: C $0.58 / P $1.03 ｜ ATM IV 27.1%，预期波动 ±0.6%，Max Pain 273
Top ΔOI: P 269 +4,917 ｜ C 272 +2,249 ｜ P 272 +1,988

📆 Forward Expiration Structure

12-09  C +4.9k / P +10.7k ｜ Activity HIGH ｜ 1D
12-10  C +6.5k / P +4.3k ｜ Activity HIGH ｜ 2D
12-11  C +16.9k / P +24.6k ｜ Activity HIGH ｜ 3D
12-14  C +2.6k / P +3.1k ｜ Activity HIGH ｜ 6D

📆 12-09 Forward Structure
存量OI: C 20.0k / P 25.4k，今日变化ΔOI: C +4.9k / P +10.7k，平值价格ATM: C $1.84 / P $2.24 ｜ ATM IV 31.8%，净 delta 敞口 -250k shares
Top ΔOI: P 270 +2,658 ｜ C 273 +1,600 ｜ P 264 +1,453
仓位参考: Max Pain 274 ｜ Call Wall 286（+6.1%，弱）（OI 2.5k） ｜ Put Wall 270（+0.1%）（OI 4.7k）
量化解读： 存量 Put 重｜ATM IV 31.8%｜历史 Rank 51%（近端代理）｜IV/RV 1.42×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 250,188 股

📆 12-10 Forward Structure
存量OI: C 28.6k / P 58.9k，今日变化ΔOI: C +6.5k / P +4.3k，平值价格ATM: C $2.50 / P $2.90 ｜ ATM IV 31.9%，净 delta 敞口 -429k shares
Top ΔOI: P 269 +19,779 ｜ P 268 -13,587 ｜ P 263 -9,278
仓位参考: Max Pain 275 ｜ Call Wall 287（+6.4%）（OI 10.4k） ｜ Put Wall 266（-1.3%，弱）（OI 20.7k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 31.9%｜历史 Rank 51%（近端代理）｜IV/RV 1.42×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 429,187 股

📆 12-11 Forward Structure
存量OI: C 92.1k / P 171.3k，今日变化ΔOI: C +16.9k / P +24.6k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 19.1%，净 delta 敞口 24k shares
Top ΔOI: P 259 +14,246 ｜ C 273 +4,076 ｜ C 278 +4,005
仓位参考: Max Pain 275 ｜ Call Wall 278（+3.1%，弱）（OI 9.5k） ｜ Put Wall 259（-3.9%，弱）（OI 15.9k）
量化解读： 存量 Put 重｜ATM IV 19.1%｜历史 Rank 51%（近端代理）｜IV/RV 0.85×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 23,663 股

📆 12-14 Forward Structure
存量OI: C 8.7k / P 9.9k，今日变化ΔOI: C +2.6k / P +3.1k，平值价格ATM: C $3.33 / P $3.60 ｜ ATM IV 24.4%，净 delta 敞口 -57k shares
Top ΔOI: C 275 +1,554 ｜ P 286 +936 ｜ P 269 +920
仓位参考: Max Pain 275 ｜ Call Wall 275（+2.0%，弱）（OI 1.8k） ｜ Put Wall 270（+0.1%，弱）（OI 1.0k）
量化解读： 存量两侧均衡｜ATM IV 24.4%｜历史 Rank 51%（近端代理）｜IV/RV 1.09×（近似）｜净 delta 敞口 负 57,262 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 3 ｜ ? 1（? put_buy_confirmation）
验证状态: N=114 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=114）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-08/IWM_morning.json