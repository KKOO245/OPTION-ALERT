# 期权晨报 2026-12-17（快照 10:20 ET）

📊 市场环境

SPY $717.82 ｜ QQQ $667.39
VIX 21.35 ↓10.2%（5D -18.6%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 32.0（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-17 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周四 12-17 08:30　【高】新屋开工　预测 1.254 ｜ 实际 1.191 ｜ 前值 1.282　✅ 今日已公布
- 周四 12-17 08:30　【高】建筑许可 Prel　预测 1.31 ｜ 实际 1.191 ｜ 前值 1.295　✅ 今日已公布

🔍 重点速览
🔴 **Gamma Regime 切换**: NEGATIVE → POSITIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）
🟡 **近现价集中开仓**: 12-18 700P ΔOI -20,086（距现价 -1.5%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SPY---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SPY  昨收 696.15 → 今开 704.91（+1.3%） | 较昨收变动（含盘初走势） ｜ 今日高 712.86 ｜ 低 704.87

Options: P/C成交量 0.64 | OI比 0.90 | ATM IV 24.5% | Skew 3.8pp | Term 0.73 | ExpMove ±1.1%（近端） | Rank 90%
量化视角： IV 历史高位（Rank 90%，期权偏贵）｜期限结构倒挂（Term 0.73，近月 IV 高于远月）｜保护溢价中性（Skew 3.8pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.64×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.90×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 53% ｜ P/C OI(近端) 1%
量化视角的组合解读： Gamma 处于历史中位（GEX 分位 53%）｜近端持仓极端 Call 重（P/C OI 分位 1%，历史极低区）——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-18（1D）±1.1% ｜ 12-21（4D）±1.5% ｜ 12-22（5D）±1.8% ｜ 12-23（6D）±2.0%
   ⇒ IV–VIX Spread: +3.2pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) -113,442,744 | GEX Change vs 上次快照 858,456,068 | Flip: Primary Flip: 712.74（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 90%（带内） ｜ IV 有效性: VALID 2939 / LOW 572 / INVALID 2809
结构观察区: Primary Flip 712.74（全链重定价，覆盖 90%）
最近结构参考: Flip 713（现价低于该位 0.2%）
量化视角： 负 Gamma（1.13亿，历史分位 53%，中性区）｜负 Gamma 缓解（+8.58亿）｜现价位于 Flip 下方 0.25%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 696（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 713（全链重定价，覆盖 90%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 605.0P — Vol 531 | 最新价 $1.62 | OI 55628→75551 (ΔOI +19923张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增19923张（+35.8% vs前日OI），连续性待观察（方向未知）
01-15 535.0P — Vol 136 | 最新价 $0.55 | OI 51810→71686 (ΔOI +19876张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增19876张（+38.4% vs前日OI），连续性待观察（方向未知）
12-18 700.0C — Vol 74,258 | 最新价 $2.98 | OI 20982→34092 (ΔOI +13110张) | ΔOI/Volume 17.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增13110张（+62.5% vs前日OI），连续性待观察（方向未知）
12-17 690.0P — Vol 68,666 | 最新价 $1.68 | OI 2924→15866 (ΔOI +12942张) | ΔOI/Volume 18.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增12942张（+442.6% vs前日OI），连续性待观察（方向未知）
12-18 710.0C — Vol 37,482 | 最新价 $0.61 | OI 22678→34658 (ΔOI +11980张) | ΔOI/Volume 32.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增11980张（+52.8% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 77,831 张（Put 52,741 / Call 25,090），跨 3 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $5M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 227.6k / P 205.0k，今日成交量: C 910.4k / P 585.3k，平值价格ATM: C $1.98 / P $1.79 ｜ ATM IV 24.5%，预期波动 ±0.5%，Max Pain 696
Top ΔOI: P 690 +12,942 ｜ P 670 +8,008 ｜ P 676 +7,665

📆 Forward Expiration Structure

12-18  C +77.5k / P -42.9k ｜ Activity HIGH ｜ 1D
12-21  C +22.3k / P +11.6k ｜ Activity HIGH ｜ 4D
12-22  C +21.7k / P +7.0k ｜ Activity HIGH ｜ 5D
12-23  C +39.0k / P +12.8k ｜ Activity HIGH ｜ 6D

📆 12-18 Forward Structure
存量OI: C 1762.0k / P 2321.1k，今日变化ΔOI: C +77.5k / P -42.9k，平值价格ATM: C $3.20 / P $4.96 ｜ ATM IV 22.6%，净 delta 敞口 6.3M shares
Top ΔOI: P 700 -20,086 ｜ P 665 -14,198 ｜ C 700 +13,110
仓位参考: Max Pain 720 ｜ Call Wall 730（+2.7%，弱）（OI 36.2k） ｜ Put Wall 700（-1.5%，弱）（OI 54.1k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 22.6%｜历史 Rank 90%（近端代理）｜IV/RV 1.25×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 6,344,934 股

📆 12-21 Forward Structure
存量OI: C 153.2k / P 59.3k，今日变化ΔOI: C +22.3k / P +11.6k，平值价格ATM: C $4.58 / P $6.30 ｜ ATM IV 17.6%，净 delta 敞口 343k shares
Top ΔOI: C 720 +5,599 ｜ C 690 -3,460 ｜ P 665 +2,699
仓位参考: Max Pain 691 ｜ Call Wall 720（+1.3%，弱）（OI 7.2k） ｜ Put Wall 690（-3.0%，弱）（OI 2.3k）
量化解读： 存量 Call 重｜ATM IV 17.6%｜历史 Rank 90%（近端代理）｜IV/RV 0.97×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 342,942 股

📆 12-22 Forward Structure
存量OI: C 87.5k / P 43.1k，今日变化ΔOI: C +21.7k / P +7.0k，平值价格ATM: C $5.40 / P $7.20 ｜ ATM IV 18.3%，净 delta 敞口 1.4M shares
Top ΔOI: C 705 +6,618 ｜ C 690 +4,530 ｜ C 695 +2,975
仓位参考: Max Pain 690 ｜ Call Wall 705（-0.8%，弱）（OI 7.6k）
量化解读： 存量 Call 重｜ATM IV 18.3%｜历史 Rank 90%（近端代理）｜IV/RV 1.01×（近似）｜净 delta 敞口 正 1,363,835 股

📆 12-23 Forward Structure
存量OI: C 78.2k / P 42.5k，今日变化ΔOI: C +39.0k / P +12.8k，平值价格ATM: C $5.96 / P $8.23 ｜ ATM IV 18.6%，净 delta 敞口 721k shares
Top ΔOI: P 688 +5,439 ｜ C 719 +4,949 ｜ C 711 +4,785
仓位参考: Max Pain 698 ｜ Call Wall 719（+1.1%，弱）（OI 5.2k） ｜ Put Wall 705（-0.8%，弱）（OI 2.6k）
量化解读： 存量 Call 重｜ATM IV 18.6%｜历史 Rank 90%（近端代理）｜IV/RV 1.03×（近似）｜净 delta 敞口 正 720,762 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location below_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 3 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-17/SPY_morning.json