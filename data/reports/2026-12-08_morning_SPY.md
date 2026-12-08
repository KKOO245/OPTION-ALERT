# 期权晨报 2026-12-08（快照 10:20 ET）

📊 市场环境

SPY $722.98 ｜ QQQ $647.05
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
🟡 **近现价集中开仓**: 12-09 715P ΔOI +67,570（距现价 -1.0%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-09 715P ΔOI +67,570 占该期限总 OI 12.7%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## SPY

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SPY  昨收 721.14 → 今开 722.79（+0.2%） | 较昨收变动（含盘初走势） ｜ 今日高 725.82 ｜ 低 721.64

Options: P/C成交量 1.04 | OI比 1.14 | ATM IV 24.7% | Skew 4.0pp | Term 0.74 | ExpMove ±1.2%（近端） | Rank 91%
量化视角： IV 历史高位（Rank 91%，期权偏贵）｜期限结构倒挂（Term 0.74，近月 IV 高于远月）｜保护溢价中性（Skew 4.0pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 1.04×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 1.14×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量接近均衡
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 32% ｜ P/C OI(近端) 5%
量化视角的组合解读： Gamma 处于历史中位（GEX 分位 32%）｜近端持仓极端 Call 重（P/C OI 分位 5%，历史极低区）——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-09（1D）±1.2% ｜ 12-10（2D）±1.6% ｜ 12-11（3D）±1.9% ｜ 12-14（6D）±2.2%
   ⇒ IV–VIX Spread: +2.0pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -1,051,891,157 | GEX Change vs 上次快照 123,366,683 | Flip: Primary Flip: 732.39（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 97%（带内） ｜ IV 有效性: VALID 3171 / LOW 493 / INVALID 2654
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 732.39（全链重定价，覆盖 97%）
最近结构参考: Flip 732（现价低于该位 1.4%）
量化视角： 负 Gamma（10.52亿，历史分位 32%，中性区）｜负 Gamma 缓解（+1.23亿）｜现价位于 Flip 下方 1.37%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 722（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 732（全链重定价，覆盖 97%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-09 715.0P — Vol 74,017 | 最新价 $2.91 | OI 1291→68861 (ΔOI +67570张) | ΔOI/Volume 91.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增67570张（+5233.9% vs前日OI），连续性待观察（方向未知）
12-09 705.0P — Vol 71,820 | 最新价 $0.97 | OI 5213→72334 (ΔOI +67121张) | ΔOI/Volume 93.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增67121张（+1287.6% vs前日OI），连续性待观察（方向未知）
01-08 750.0C — Vol 28,178 | 最新价 $3.66 | OI 1795→29681 (ΔOI +27886张) | ΔOI/Volume 99.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增27886张（+1553.5% vs前日OI），连续性待观察（方向未知）
01-08 765.0C — Vol 28,417 | 最新价 $1.12 | OI 916→28667 (ΔOI +27751张) | ΔOI/Volume 97.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增27751张（+3029.6% vs前日OI），连续性待观察（方向未知）
12-11 715.0P — Vol 24,382 | 最新价 $5.01 | OI 9653→22828 (ΔOI +13175张) | ΔOI/Volume 54.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增13175张（+136.5% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 203,503 张（Put 147,866 / Call 55,637），跨 3 个期限｜近端保护（3 档，距现价 ≤5%，权利金合计约 $26M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 175.6k / P 200.6k，今日成交量: C 647.7k / P 672.3k，平值价格ATM: C $2.23 / P $1.67 ｜ ATM IV 24.7%，预期波动 ±0.5%，Max Pain 722
Top ΔOI: P 702 +12,152 ｜ C 733 +10,077 ｜ P 720 +7,836

📆 Forward Expiration Structure

12-09  C +61.7k / P +185.4k ｜ Activity HIGH ｜ 1D
12-10  C +16.9k / P -25.5k ｜ Activity HIGH ｜ 2D
12-11  C +31.0k / P -41.2k ｜ Activity MEDIUM △ ｜ 3D
12-14  C +23.1k / P +22.9k ｜ Activity HIGH ｜ 6D

📆 12-09 Forward Structure
存量OI: C 183.5k / P 348.4k，今日变化ΔOI: C +61.7k / P +185.4k，平值价格ATM: C $4.72 / P $4.01 ｜ ATM IV 25.5%，净 delta 敞口 -1.7M shares
Top ΔOI: P 715 +67,570 ｜ P 705 +67,121 ｜ P 702 +11,680
仓位参考: Max Pain 728 ｜ Call Wall 743（+2.9%，弱）（OI 5.9k） ｜ Put Wall 705（-2.4%，弱）（OI 72.3k）
量化解读： 存量 Put 重｜ATM IV 25.5%｜历史 Rank 91%（近端代理）｜IV/RV 0.99×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 1,744,653 股

📆 12-10 Forward Structure
存量OI: C 123.0k / P 139.7k，今日变化ΔOI: C +16.9k / P -25.5k，平值价格ATM: C $6.32 / P $5.44 ｜ ATM IV 25.9%，净 delta 敞口 1.7M shares
Top ΔOI: P 715 -16,894 ｜ P 730 -15,080 ｜ C 776 +1,462
仓位参考: Max Pain 731 ｜ Call Wall 740（+2.4%，弱）（OI 7.0k） ｜ Put Wall 730（+1.1%，弱）（OI 25.4k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 25.9%｜历史 Rank 91%（近端代理）｜IV/RV 1.00×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 1,681,373 股

12-11（MEDIUM △）Top ΔOI: 660P -28,097 ｜ 685P -21,060
12-11（MEDIUM △）仓位参考: Max Pain 730 ｜ Call Wall 740（+2.4%，弱）（OI 10.2k） ｜ Put Wall 715（-1.0%，弱）（OI 22.8k）

📆 12-14 Forward Structure
存量OI: C 55.7k / P 48.1k，今日变化ΔOI: C +23.1k / P +22.9k，平值价格ATM: C $8.48 / P $7.25 ｜ ATM IV 20.8%，净 delta 敞口 221k shares
Top ΔOI: P 680 +12,043 ｜ P 712 -2,805 ｜ P 701 -2,709
仓位参考: Max Pain 730 ｜ Call Wall 735（+1.8%，弱）（OI 3.3k）
量化解读： 存量两侧均衡｜ATM IV 20.8%｜历史 Rank 91%（近端代理）｜IV/RV 0.81×（近似）｜净 delta 敞口 正 221,493 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime RANGE | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-08/SPY_morning.json