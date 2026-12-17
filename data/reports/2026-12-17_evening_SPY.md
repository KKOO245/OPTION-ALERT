# 期权晚报 2026-12-17（快照 16:40 ET）

📊 市场环境

SPY $719.14 ｜ QQQ $667.39
VIX 20.38 ↓14.3%（5D -22.3%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 32.0（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-17 21:39） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周四 12-17 08:30　【高】新屋开工　预测 1.254 ｜ 实际 1.191 ｜ 前值 1.282　✅ 今日已公布
- 周四 12-17 08:30　【高】建筑许可 Prel　预测 1.31 ｜ 实际 1.191 ｜ 前值 1.295　✅ 今日已公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-18 700P ΔOI -20,086（距现价 -2.7%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SPY---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SPY: 今开 704.91 → 收盘 719.14（+2.0%） ｜ 今日高 719.24 ｜ 低 704.87 ｜ 昨收 696.15 → 收盘 719.14（+3.3%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-24，窗口结束前不做对错判定）

Options: P/C成交量 0.85 | OI比 0.90 | ATM IV 29.0% | Skew 4.4pp | Term 0.58 | ExpMove ±0.9%（近端） | Rank 94%
量化视角： IV 历史高位（Rank 94%，期权偏贵）｜期限结构倒挂（Term 0.58，近月 IV 高于远月）｜保护溢价中性（Skew 4.4pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.85×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.90×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量接近均衡
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 59% ｜ P/C OI(近端) 1%
量化视角的组合解读： Gamma 处于历史中位（GEX 分位 59%）｜近端持仓极端 Call 重（P/C OI 分位 1%，历史极低区）——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-18（1D）±0.9% ｜ 12-21（4D）±1.4% ｜ 12-22（5D）±1.6% ｜ 12-23（6D）±1.7%
   ⇒ IV–VIX Spread: +8.6pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 125,260,470 | GEX Change vs 上次快照 238,703,214 | Flip: Primary Flip: 717.74（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 83%（带内） ｜ IV 有效性: VALID 2971 / LOW 528 / INVALID 2821
结构观察区: Primary Flip 717.74（全链重定价，覆盖 83%）
最近结构参考: Flip 718（现价高于该位 0.2%）
量化视角： 正 Gamma（1.25亿，历史分位 59%，中性区）｜由负转正（+2.39亿）｜现价位于 Flip 上方 0.20%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 696（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 718（全链重定价，覆盖 83%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 605.0P — Vol 135 | 最新价 $0.83 | OI 55628→75551 (ΔOI +19923张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增19923张（+35.8% vs前日OI），连续性待观察（方向未知）
01-15 535.0P — Vol 116 | 最新价 $0.34 | OI 51810→71686 (ΔOI +19876张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增19876张（+38.4% vs前日OI），连续性待观察（方向未知）
12-18 700.0C — Vol 93,925 | 最新价 $18.12 | OI 20982→34092 (ΔOI +13110张) | ΔOI/Volume 14.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增13110张（+62.5% vs前日OI），连续性待观察（方向未知）
12-18 710.0C — Vol 51,829 | 最新价 $8.03 | OI 22678→34658 (ΔOI +11980张) | ΔOI/Volume 23.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增11980张（+52.8% vs前日OI），连续性待观察（方向未知）
量化视角： 4 个事件合计 ΔOI ≈ 64,889 张（Put 39,799 / Call 25,090），跨 2 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-18  C +77.5k / P -42.9k ｜ Activity MEDIUM △ ｜ 1D
12-21  C +22.3k / P +11.6k ｜ Activity HIGH ｜ 4D
12-22  C +21.7k / P +7.0k ｜ Activity HIGH ｜ 5D
12-23  C +39.0k / P +12.8k ｜ Activity HIGH ｜ 6D

📆 12-18 Forward Structure
存量OI: C 1762.0k / P 2321.1k，今日变化ΔOI: C +77.5k / P -42.9k，平值价格ATM: C $2.09 / P $4.73 ｜ ATM IV 20.8%，净 delta 敞口 7.1M shares
Top ΔOI: P 700 -20,086 ｜ P 665 -14,198 ｜ C 700 +13,110
仓位参考: Max Pain 720 ｜ Call Wall 730（+1.5%，弱）（OI 36.2k） ｜ Put Wall 700（-2.7%，弱）（OI 54.1k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 20.8%｜历史 Rank 94%（近端代理）｜IV/RV 1.15×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 7,060,356 股

📆 12-21 Forward Structure
存量OI: C 153.2k / P 59.3k，今日变化ΔOI: C +22.3k / P +11.6k，平值价格ATM: C $3.52 / P $6.38 ｜ ATM IV 15.6%，净 delta 敞口 652k shares
Top ΔOI: C 720 +5,599 ｜ C 690 -3,460 ｜ P 665 +2,699
仓位参考: Max Pain 691 ｜ Call Wall 720（+0.1%，弱）（OI 7.2k） ｜ Put Wall 700（-2.7%，弱）（OI 1.4k）
量化解读： 存量 Call 重｜ATM IV 15.6%｜历史 Rank 94%（近端代理）｜IV/RV 0.86×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 651,613 股

📆 12-22 Forward Structure
存量OI: C 87.5k / P 43.1k，今日变化ΔOI: C +21.7k / P +7.0k，平值价格ATM: C $4.18 / P $7.20 ｜ ATM IV 16.6%，净 delta 敞口 1.7M shares
Top ΔOI: C 705 +6,618 ｜ C 690 +4,530 ｜ C 695 +2,975
仓位参考: Max Pain 690 ｜ Call Wall 705（-2.0%，弱）（OI 7.6k）
量化解读： 存量 Call 重｜ATM IV 16.6%｜历史 Rank 94%（近端代理）｜IV/RV 0.92×（近似）｜净 delta 敞口 正 1,664,645 股

📆 12-23 Forward Structure
存量OI: C 78.2k / P 42.5k，今日变化ΔOI: C +39.0k / P +12.8k，平值价格ATM: C $5.06 / P $7.25 ｜ ATM IV 17.1%，净 delta 敞口 1.1M shares
Top ΔOI: P 688 +5,439 ｜ C 719 +4,949 ｜ C 711 +4,785
仓位参考: Max Pain 698 ｜ Call Wall 719（-0.0%，弱）（OI 5.2k） ｜ Put Wall 705（-2.0%，弱）（OI 2.6k）
量化解读： 存量 Call 重｜ATM IV 17.1%｜历史 Rank 94%（近端代理）｜IV/RV 0.95×（近似）｜净 delta 敞口 正 1,066,401 股

📅 事件差分（观察，非因果）: 12-18（1D）ATM IV 20.8% vs 12-21 15.6%（差 +5.3pp）——覆盖 新屋开工、建筑许可 Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-17/SPY_evening.json