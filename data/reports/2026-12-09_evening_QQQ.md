# 期权晚报 2026-12-09（快照 16:40 ET）

📊 市场环境

SPY $724.75 ｜ QQQ $653.69
VIX 20.73 ↓5.0%（5D +12.8%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 28.8（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-09 21:39） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-09 10:00　【高】成屋销售　预测 3.65 ｜ 实际 3.49 ｜ 前值 3.72　✅ 今日已公布
- 周三 12-09 14:00　【高】美联储利率决议　预测 4.25 ｜ 实际 4.25 ｜ 前值 4　✅ 今日已公布
- 周四 12-10 08:30　【高】Core Inflation Rate MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周四 12-10 08:30　【高】Core Inflation Rate YoY　预测 2.9 ｜ 实际 待公布 ｜ 前值 2.6
- 周四 12-10 08:30　【高】Inflation Rate MoM　预测 -0.1 ｜ 实际 待公布 ｜ 前值 0.4
- 周四 12-10 08:30　【高】Inflation Rate YoY　预测 3.7 ｜ 实际 待公布 ｜ 前值 3.7

🔍 重点速览
🟡 **近现价集中开仓**: 12-10 627P ΔOI +10,296（距现价 -4.1%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-15 545P ΔOI +7,896 占该期限总 OI 16.9%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## QQQ---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
QQQ: 今开 646.61 → 收盘 653.69（+1.1%） ｜ 今日高 655.39 ｜ 低 641.40 ｜ 昨收 649.73 → 收盘 653.69（+0.6%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-16，窗口结束前不做对错判定）

Options: P/C成交量 0.98 | OI比 1.53 | ATM IV 122.3% | Skew -11.8pp | Term 0.22 | ExpMove ±1.7%（近端） | Rank 100%
量化视角： IV 历史高位（Rank 100%，期权偏贵）｜期限结构倒挂（Term 0.22，近月 IV 高于远月）｜Put 保护异常便宜（Skew -11.8pp，Put IV < Call IV）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.98×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 1.53×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Put-dominant
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 31% ｜ P/C OI(近端) 41%
量化视角的组合解读： Gamma 处于历史中位（GEX 分位 31%）｜近端持仓结构中性（P/C OI 分位 41%）——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-10（1D）±1.7% ｜ 12-11（2D）±2.4% ｜ 12-14（5D）±2.8% ｜ 12-15（6D）±3.1%
   ⇒ IV–VIX Spread: +101.6pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -297,239,891 | GEX Change vs 上次快照 190,517,534 | Flip: Primary Flip: 661.81（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 94%（带内） ｜ IV 有效性: VALID 2748 / LOW 1165 / INVALID 2909
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 661.81（全链重定价，覆盖 94%）
最近结构参考: Flip 662（现价低于该位 1.2%）
量化视角： 负 Gamma（2.97亿，历史分位 31%，中性区）｜负 Gamma 缓解（+1.91亿）｜现价位于 Flip 下方 1.23%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 650（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 662（全链重定价，覆盖 94%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 555.0P — Vol 820 | 最新价 $0.07 | OI 8556→30861 (ΔOI +22305张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增22305张（+260.7% vs前日OI），连续性待观察（方向未知）
12-18 635.0P — Vol 3,638 | 最新价 $8.20 | OI 72285→86285 (ΔOI +14000张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增14000张（+19.4% vs前日OI），值得跟踪（方向未知）
12-10 650.0C — Vol 4,824 | 最新价 $7.03 | OI 194→7954 (ΔOI +7760张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7760张（+4000.0% vs前日OI），连续性待观察（方向未知）
12-31 605.0P — Vol 570 | 最新价 $5.84 | OI 7294→14408 (ΔOI +7114张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7114张（+97.5% vs前日OI），连续性待观察（方向未知）
量化视角： 4 个事件合计 ΔOI ≈ 51,179 张（Put 43,419 / Call 7,760），跨 4 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $16M，买/卖方向不可观测）｜多期限 Put 集中加仓呈尾部对冲特征（买/卖方向不可观测）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-10  C +22.9k / P +61.2k ｜ Activity HIGH ｜ 1D
12-11  C +35.2k / P +110.8k ｜ Activity HIGH ｜ 2D
12-14  C +10.4k / P +20.8k ｜ Activity HIGH ｜ 5D
12-15  C +8.8k / P +20.4k ｜ Activity HIGH ｜ 6D

📆 12-10 Forward Structure
存量OI: C 55.0k / P 110.0k，今日变化ΔOI: C +22.9k / P +61.2k，平值价格ATM: C $5.20 / P $6.01 ｜ ATM IV 40.8%，净 delta 敞口 605k shares
Top ΔOI: P 627 +10,296 ｜ P 637 +10,210 ｜ C 650 +8,015
仓位参考: Max Pain 650 ｜ Call Wall 650（-0.6%）（OI 8.2k） ｜ Put Wall 637（-2.6%，弱）（OI 10.6k）
量化解读： 存量 Put 重｜ATM IV 40.8%｜历史 Rank 100%（近端代理）｜IV/RV 1.06×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 604,749 股

📆 12-11 Forward Structure
存量OI: C 195.4k / P 349.0k，今日变化ΔOI: C +35.2k / P +110.8k，平值价格ATM: C $7.50 / P $7.95 ｜ ATM IV 39.8%，净 delta 敞口 182k shares
Top ΔOI: P 555 +22,369 ｜ P 645 +13,185 ｜ P 627 +10,137
仓位参考: Max Pain 656 ｜ Call Wall 670（+2.5%，弱）（OI 13.7k） ｜ Put Wall 645（-1.3%，弱）（OI 17.3k）
量化解读： 存量 Put 重｜ATM IV 39.8%｜历史 Rank 100%（近端代理）｜IV/RV 1.03×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 181,697 股

📆 12-14 Forward Structure
存量OI: C 29.9k / P 36.9k，今日变化ΔOI: C +10.4k / P +20.8k，平值价格ATM: C $9.04 / P $9.23 ｜ ATM IV 29.2%，净 delta 敞口 177k shares
Top ΔOI: P 600 +3,060 ｜ P 590 +1,478
仓位参考: Max Pain 655 ｜ Call Wall 660（+1.0%，弱）（OI 1.5k） ｜ Put Wall 640（-2.1%，弱）（OI 1.6k）
量化解读： 存量 Put 重｜ATM IV 29.2%｜历史 Rank 100%（近端代理）｜IV/RV 0.76×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 176,942 股

📆 12-15 Forward Structure
存量OI: C 16.5k / P 30.3k，今日变化ΔOI: C +8.8k / P +20.4k，平值价格ATM: C $10.05 / P $10.05 ｜ ATM IV 31.1%，净 delta 敞口 187k shares
Top ΔOI: P 545 +7,896 ｜ P 600 +2,608
仓位参考: Max Pain 650 ｜ Call Wall 669（+2.3%）（OI 2.3k）
量化解读： 存量 Put 重｜ATM IV 31.1%｜历史 Rank 100%（近端代理）｜IV/RV 0.81×（近似）｜净 delta 敞口 正 186,888 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-09/QQQ_evening.json