# 期权晚报 2026-12-16（快照 16:40 ET）

📊 市场环境

SPY $696.15 ｜ QQQ $638.94
VIX 23.77 ↓6.4%（5D +14.7%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 22.6（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-16 21:39） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-16 08:30　【高】零售销售 MoM　预测 0 ｜ 实际 0 ｜ 前值 0.3　✅ 今日已公布
- 周四 12-17 08:30　【高】新屋开工　预测 1.254 ｜ 实际 待公布 ｜ 前值 1.309
- 周四 12-17 08:30　【高】建筑许可 Prel　预测 1.31 ｜ 实际 待公布 ｜ 前值 1.295

🔍 重点速览
🟡 **近现价集中开仓**: 12-17 711C ΔOI +7,171（距现价 +2.1%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SPY---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SPY: 今开 701.15 → 收盘 696.15（-0.7%） ｜ 今日高 698.62 ｜ 低 687.77 ｜ 昨收 688.57 → 收盘 696.15（+1.1%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-23，窗口结束前不做对错判定）

Options: P/C成交量 1.26 | OI比 0.89 | ATM IV 26.1% | Skew 2.3pp | Term 0.77 | ExpMove ±1.1%（近端） | Rank 91%
量化视角： IV 历史高位（Rank 91%，期权偏贵）｜期限结构倒挂（Term 0.77，近月 IV 高于远月）｜保护溢价中性（Skew 2.3pp）｜当日成交偏 Put（P/C量 1.26）——观察点，非方向信号
   ⇒ Put/Call Volume: 1.26×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 0.89×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量接近均衡
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 34% ｜ P/C OI(近端) 1%
量化视角的组合解读： Gamma 处于历史中位（GEX 分位 34%）｜近端持仓极端 Call 重（P/C OI 分位 1%，历史极低区）——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-17（1D）±1.1% ｜ 12-18（2D）±1.6% ｜ 12-21（5D）±1.9% ｜ 12-22（6D）±2.1%
   ⇒ IV–VIX Spread: +2.3pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -971,898,812 | GEX Change vs 上次快照 266,796,058 | Flip: Primary Flip: 709.97（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 85%（带内） ｜ IV 有效性: VALID 3086 / LOW 660 / INVALID 2698
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 709.97（全链重定价，覆盖 85%）
Put Wall 700（弱结构｜现价低于该位 0.5%）
最近结构参考: Put Wall 700（现价低于该位 0.5%）
量化视角： 负 Gamma（9.72亿，历史分位 34%，中性区）｜负 Gamma 缓解（+2.67亿）｜现价位于 Flip 下方 1.95%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 696（MaxPain，仅结算参考）；上方 700（Put Wall，弱结构）。
• Gamma 区域：切换参考 710（全链重定价，覆盖 85%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 735.0C — Vol 12,243 | 最新价 $0.01 | OI 28233→39026 (ΔOI +10793张) | ΔOI/Volume 88.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增10793张（+38.2% vs前日OI），连续性待观察（方向未知）
12-18 730.0C — Vol 6,755 | 最新价 $0.02 | OI 30261→38995 (ΔOI +8734张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8734张（+28.9% vs前日OI），连续性待观察（方向未知）
12-31 675.0P — Vol 15,380 | 最新价 $7.99 | OI 15220→22447 (ΔOI +7227张) | ΔOI/Volume 47.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7227张（+47.5% vs前日OI），连续性待观察（方向未知）
量化视角： 3 个事件合计 ΔOI ≈ 26,754 张（Put 7,227 / Call 19,527），跨 2 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $6M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-17  C +73.1k / P +24.1k ｜ Activity HIGH ｜ 1D
12-18  C +61.2k / P -23.6k ｜ Activity MEDIUM △ ｜ 2D
12-21  C +36.2k / P +8.5k ｜ Activity HIGH ｜ 5D
12-22  C +22.4k / P +17.5k ｜ Activity HIGH ｜ 6D

📆 12-17 Forward Structure
存量OI: C 152.5k / P 76.2k，今日变化ΔOI: C +73.1k / P +24.1k，平值价格ATM: C $4.11 / P $3.54 ｜ ATM IV 26.1%，净 delta 敞口 1.2M shares
Top ΔOI: C 711 +7,171 ｜ C 732 +4,977 ｜ C 702 +4,767
仓位参考: Max Pain 700 ｜ Call Wall 711（+2.1%，弱）（OI 7.6k） ｜ Put Wall 678（-2.6%，弱）（OI 4.4k）
量化解读： 存量 Call 重｜ATM IV 26.1%｜历史 Rank 91%（近端代理）｜IV/RV 1.63×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 1,247,390 股

12-18（MEDIUM △）Top ΔOI: 700P -10,097 ｜ 670P -9,447
12-18（MEDIUM △）仓位参考: Max Pain 724 ｜ Call Wall 710（+2.0%，弱）（OI 22.7k） ｜ Put Wall 700（+0.6%，弱）（OI 74.2k）

📆 12-21 Forward Structure
存量OI: C 130.9k / P 47.7k，今日变化ΔOI: C +36.2k / P +8.5k，平值价格ATM: C $6.14 / P $7.31 ｜ ATM IV 20.4%，净 delta 敞口 669k shares
Top ΔOI: C 690 +8,066 ｜ C 708 +4,590 ｜ C 713 +4,518
仓位参考: Max Pain 690 ｜ Call Wall 690（-0.9%，弱）（OI 8.1k） ｜ Put Wall 695（-0.2%，弱）（OI 1.5k）
量化解读： 存量 Call 重｜ATM IV 20.4%｜历史 Rank 91%（近端代理）｜IV/RV 1.27×（近似）｜净 delta 敞口 正 669,199 股

📆 12-22 Forward Structure
存量OI: C 65.8k / P 36.2k，今日变化ΔOI: C +22.4k / P +17.5k，平值价格ATM: C $6.74 / P $8.11 ｜ ATM IV 20.9%，净 delta 敞口 143k shares
Top ΔOI: C 714 +5,847 ｜ P 655 +5,342 ｜ C 709 +3,760
仓位参考: Max Pain 700 ｜ Call Wall 714（+2.6%）（OI 6.1k） ｜ Put Wall 680（-2.3%，弱）（OI 1.9k）
量化解读： 存量 Call 重｜ATM IV 20.9%｜历史 Rank 91%（近端代理）｜IV/RV 1.31×（近似）｜净 delta 敞口 正 143,285 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location near_put_concentration | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 3 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-16/SPY_evening.json