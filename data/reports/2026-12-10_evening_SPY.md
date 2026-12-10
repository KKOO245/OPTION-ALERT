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
🟡 **近现价集中开仓**: 12-11 703P ΔOI +8,028（距现价 -0.1%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SPY---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SPY: 今开 717.96 → 收盘 703.50（-2.0%） ｜ 今日高 725.58 ｜ 低 702.75 ｜ 昨收 724.75 → 收盘 703.50（-2.9%）
Target 等待验证: 3D 收盘涨跌 <= -0.02（3D） — PENDING（评估日 ≈ 2026-12-15，窗口结束前不做对错判定）

Options: P/C成交量 1.08 | OI比 1.10 | ATM IV 36.3% | Skew 4.4pp | Term 0.60 | ExpMove ±1.3%（近端） | Rank 98%
量化视角： IV 历史高位（Rank 98%，期权偏贵）｜期限结构倒挂（Term 0.60，近月 IV 高于远月）｜保护溢价中性（Skew 4.4pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 1.08×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 1.10×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量接近均衡
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 27% ｜ P/C OI(近端) 4%
量化视角的组合解读： Gamma 处于历史中位（GEX 分位 27%）｜近端持仓极端 Call 重（P/C OI 分位 4%，历史极低区）——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-11（1D）±1.3% ｜ 12-14（4D）±1.9% ｜ 12-15（5D）±2.3% ｜ 12-16（6D）±2.6%
   ⇒ IV–VIX Spread: +10.1pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -1,317,477,393 | GEX Change vs 上次快照 -331,135,685 | Flip: Primary Flip: 725.26（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 89%（带内） ｜ IV 有效性: VALID 2917 / LOW 639 / INVALID 2388
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 725.26（全链重定价，覆盖 89%）
Put Wall 700（弱结构｜现价高于该位 0.5%）
最近结构参考: Put Wall 700（现价高于该位 0.5%）
量化视角： 负 Gamma（13.17亿，历史分位 27%，中性区）｜负 Gamma 加深（3.31亿）｜现价位于 Flip 下方 3.00%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 700（Put Wall，弱结构）；上方 727（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 725（全链重定价，覆盖 89%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 717.0P — Vol 4,409 | 最新价 $6.55 | OI 2676→15912 (ΔOI +13236张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增13236张（+494.6% vs前日OI），连续性待观察（方向未知）
12-18 680.0P — Vol 21,514 | 最新价 $1.11 | OI 46992→60137 (ΔOI +13145张) | ΔOI/Volume 61.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增13145张（+28.0% vs前日OI），连续性待观察（方向未知）
12-15 580.0P — Vol 7,959（Yahoo补） | 最新价 $0.07 | OI 37→7993 (ΔOI +7956张) | ΔOI/Volume 100.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7956张（+21502.7% vs前日OI），连续性待观察（方向未知）
12-16 750.0C — Vol 4,763 | 最新价 $0.35 | OI 254→7660 (ΔOI +7406张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7406张（+2915.8% vs前日OI），连续性待观察（方向未知）
量化视角： 4 个事件合计 ΔOI ≈ 41,743 张（Put 34,337 / Call 7,406），跨 3 个期限｜近端保护（2 档，距现价 ≤5%，权利金合计约 $10M，买/卖方向不可观测）｜多期限 Put 集中加仓呈尾部对冲特征（买/卖方向不可观测）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-11  C +72.2k / P +36.1k ｜ Activity HIGH ｜ 1D
12-14  C +24.7k / P +14.1k ｜ Activity HIGH ｜ 4D
12-15  C +22.5k / P +12.0k ｜ Activity HIGH ｜ 5D
12-16  C +24.3k / P +14.0k ｜ Activity HIGH ｜ 6D

📆 12-11 Forward Structure
存量OI: C 418.6k / P 476.9k，今日变化ΔOI: C +72.2k / P +36.1k，平值价格ATM: C $4.83 / P $4.37 ｜ ATM IV 31.1%，净 delta 敞口 -487k shares
Top ΔOI: C 745 +15,010 ｜ P 703 +8,028 ｜ C 730 +7,240
仓位参考: Max Pain 729 ｜ Put Wall 685（-2.6%，弱）（OI 31.8k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 31.1%｜历史 Rank 98%（近端代理）｜IV/RV 1.24×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 487,282 股

📆 12-14 Forward Structure
存量OI: C 96.9k / P 77.0k，今日变化ΔOI: C +24.7k / P +14.1k，平值价格ATM: C $7.04 / P $6.51 ｜ ATM IV 23.2%，净 delta 敞口 -707k shares
Top ΔOI: C 725 +3,848 ｜ P 730 +2,379 ｜ C 750 +2,363
仓位参考: Max Pain 725 ｜ Call Wall 723（+2.8%，弱）（OI 2.3k） ｜ Put Wall 700（-0.5%，弱）（OI 5.4k）
量化解读： 存量 Call 重｜ATM IV 23.2%｜历史 Rank 98%（近端代理）｜IV/RV 0.93×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 706,577 股

📆 12-15 Forward Structure
存量OI: C 66.5k / P 64.6k，今日变化ΔOI: C +22.5k / P +12.0k，平值价格ATM: C $8.47 / P $7.76 ｜ ATM IV 24.8%，净 delta 敞口 -442k shares
Top ΔOI: P 693 +4,695 ｜ C 744 +3,843 ｜ C 748 +2,315
仓位参考: Max Pain 725 ｜ Call Wall 723（+2.8%，弱）（OI 1.2k） ｜ Put Wall 693（-1.5%，弱）（OI 5.0k）
量化解读： 存量两侧均衡｜ATM IV 24.8%｜历史 Rank 98%（近端代理）｜IV/RV 0.99×（近似）｜净 delta 敞口 负 442,392 股

📆 12-16 Forward Structure
存量OI: C 80.5k / P 54.9k，今日变化ΔOI: C +24.3k / P +14.0k，平值价格ATM: C $9.64 / P $8.92 ｜ ATM IV 25.2%，净 delta 敞口 -506k shares
Top ΔOI: C 750 +3,510 ｜ C 735 +3,454 ｜ P 680 +2,821
仓位参考: Max Pain 725 ｜ Put Wall 685（-2.6%，弱）（OI 5.0k）
量化解读： 存量 Call 重｜ATM IV 25.2%｜历史 Rank 98%（近端代理）｜IV/RV 1.01×（近似）｜净 delta 敞口 负 506,317 股

📅 事件差分（观察，非因果）: 12-11（1D）ATM IV 31.1% vs 12-14 23.2%（差 +7.9pp）——覆盖 Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location near_put_concentration | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 1（? put_buy_confirmation）
验证状态: N=118 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=118）
环境: Vol STRESS（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-10/SPY_evening.json