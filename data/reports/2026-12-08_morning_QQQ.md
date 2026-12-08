# 期权晨报 2026-12-08（快照 10:20 ET）

📊 市场环境

SPY $722.98 ｜ QQQ $646.93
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
🟡 **近现价集中开仓**: 12-09 645P ΔOI +9,265（距现价 -0.3%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## QQQ

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
QQQ  昨收 644.16 → 今开 646.23（+0.3%） | 较昨收变动（含盘初走势） ｜ 今日高 652.18 ｜ 低 645.50

Options: P/C成交量 0.99 | OI比 1.54 | ATM IV 37.1% | Skew 6.4pp | Term 0.75 | ExpMove ±1.9%（近端） | Rank 92%
量化视角： IV 历史高位（Rank 92%，期权偏贵）｜期限结构倒挂（Term 0.75，近月 IV 高于远月）｜保护溢价显著（Skew 6.4pp，Put 明显贵于 Call）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.99×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 1.54×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Put-dominant
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 21% ｜ P/C OI(近端) 41%
量化视角的组合解读： Gamma 异常偏负（GEX 分位 21%）｜近端持仓结构中性（P/C OI 分位 41%）——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-09（1D）±1.9% ｜ 12-10（2D）±2.5% ｜ 12-11（3D）±2.9% ｜ 12-14（6D）±3.4%
   ⇒ IV–VIX Spread: +14.3pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -482,423,109 | GEX Change vs 上次快照 144,277,341 | Flip: Primary Flip: 659.71（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 3610 / LOW 445 / INVALID 2853
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 659.71（全链重定价，覆盖 99%）
最近结构参考: Flip 660（现价低于该位 2.0%）
量化视角： 负 Gamma（4.82亿，历史分位偏负区，比 79% 的交易日更负）｜负 Gamma 缓解（+1.44亿）｜现价位于 Flip 下方 1.98%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 647（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 660（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 555.0P — Vol 41,017 | 最新价 $0.12 | OI 8556→30861 (ΔOI +22305张) | ΔOI/Volume 54.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增22305张（+260.7% vs前日OI），连续性待观察（方向未知）
12-18 635.0P — Vol 23,359 | 最新价 $10.95 | OI 72285→86285 (ΔOI +14000张) | ΔOI/Volume 59.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增14000张（+19.4% vs前日OI），连续性待观察（方向未知）
12-09 645.0P — Vol 14,105 | 最新价 $7.58 | OI 1986→11251 (ΔOI +9265张) | ΔOI/Volume 65.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9265张（+466.5% vs前日OI），连续性待观察（方向未知）
12-08 623.0P — Vol 11,268 | 最新价 $0.26 | OI 174→8772 (ΔOI +8598张) | ΔOI/Volume 76.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8598张（+4941.4% vs前日OI），连续性待观察（方向未知）
12-08 540.0P — Vol 10,618 | 最新价 $0.01 | OI 175→8431 (ΔOI +8256张) | ΔOI/Volume 77.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8256张（+4717.7% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 62,424 张（Put 62,424 / Call 0），跨 4 个期限｜近端保护（3 档，距现价 ≤5%，权利金合计约 $22M，买/卖方向不可观测）｜远端彩票/名义（2 档，距现价 >10%，价 ≤$0.05）｜多期限 Put 集中加仓呈尾部对冲特征（买/卖方向不可观测）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 117.0k / P 179.7k，今日成交量: C 541.4k / P 538.2k，平值价格ATM: C $2.74 / P $2.46 ｜ ATM IV 37.1%，预期波动 ±0.8%，Max Pain 647
Top ΔOI: P 623 +8,598 ｜ P 540 +8,256 ｜ C 651 +6,452

📆 Forward Expiration Structure

12-09  C +37.8k / P +37.8k ｜ Activity HIGH ｜ 1D
12-10  C +18.7k / P +8.6k ｜ Activity HIGH ｜ 2D
12-11  C +18.9k / P +47.0k ｜ Activity MEDIUM △ ｜ 3D
12-14  C +8.3k / P +10.0k ｜ Activity HIGH ｜ 6D

📆 12-09 Forward Structure
存量OI: C 76.6k / P 100.6k，今日变化ΔOI: C +37.8k / P +37.8k，平值价格ATM: C $6.22 / P $5.83 ｜ ATM IV 39.4%，净 delta 敞口 374k shares
Top ΔOI: P 645 +9,265 ｜ C 658 +5,624 ｜ C 664 +5,062
仓位参考: Max Pain 658 ｜ Call Wall 660（+2.1%，弱）（OI 6.0k） ｜ Put Wall 645（-0.3%，弱）（OI 11.3k）
量化解读： 存量 Put 重｜ATM IV 39.4%｜历史 Rank 92%（近端代理）｜IV/RV 1.00×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 374,497 股

📆 12-10 Forward Structure
存量OI: C 50.7k / P 57.4k，今日变化ΔOI: C +18.7k / P +8.6k，平值价格ATM: C $8.38 / P $7.84 ｜ ATM IV 40.0%，净 delta 敞口 529k shares
Top ΔOI: C 650 +7,760 ｜ C 665 +2,795 ｜ P 610 +1,503
仓位参考: Max Pain 650 ｜ Call Wall 650（+0.5%，弱）（OI 8.0k） ｜ Put Wall 640（-1.0%，弱）（OI 2.8k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 40.0%｜历史 Rank 92%（近端代理）｜IV/RV 1.01×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 528,714 股

12-11（MEDIUM △）Top ΔOI: 555P +22,305 ｜ 605P +4,732
12-11（MEDIUM △）仓位参考: Max Pain 657 ｜ Call Wall 660（+2.1%，弱）（OI 6.8k） ｜ Put Wall 650（+0.5%，弱）（OI 14.0k）

📆 12-14 Forward Structure
存量OI: C 27.8k / P 26.1k，今日变化ΔOI: C +8.3k / P +10.0k，平值价格ATM: C $11.17 / P $10.56 ｜ ATM IV 31.9%，净 delta 敞口 96k shares
Top ΔOI: P 600 +2,797 ｜ C 679 +1,140 ｜ P 585 +614
仓位参考: Max Pain 656 ｜ Put Wall 660（+2.1%，弱）（OI 1.3k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 31.9%｜历史 Rank 92%（近端代理）｜IV/RV 0.81×（近似）｜净 delta 敞口 正 96,496 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime RANGE | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 3 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-08/QQQ_morning.json