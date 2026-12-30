# 期权晚报 2026-12-30（快照 18:03 ET）

📊 市场环境

SPY $729.61 ｜ QQQ $669.63
VIX 16.82 ↑8.2%（5D -3.0%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 44.4（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-30 23:02） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🔴 **Gamma Regime 切换**: POSITIVE → NEGATIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）
🟡 **近现价集中开仓**: 12-31 695P ΔOI -6,714（距现价 +3.8%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## QQQ---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
QQQ: 今开 676.36 → 收盘 669.63（-1.0%） ｜ 今日高 677.92 ｜ 低 665.42 ｜ 昨收 674.72 → 收盘 669.63（-0.8%）
Target 等待验证: 3D 收盘涨跌 <= -0.02（3D） — PENDING（评估日 ≈ 2027-01-04，窗口结束前不做对错判定）

Options: P/C成交量 1.03 | OI比 1.38 | ATM IV 19.3% | Skew 3.5pp | Term 1.01 | ExpMove ±0.1%（近端） | Rank 51%
量化视角： IV 中性（Rank 51%）｜期限结构正常（Term 1.01）｜保护溢价中性（Skew 3.5pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 1.03×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 1.38×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Put-dominant
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 48% ｜ P/C OI(近端) 27%
量化视角的组合解读： Gamma 处于历史中位（GEX 分位 48%）｜近端持仓结构中性（P/C OI 分位 27%）——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-31（1D）±0.1% ｜ 01-04（5D）±1.4% ｜ 01-05（6D）±1.7% ｜ 01-06（7D）±1.9%
   ⇒ IV–VIX Spread: +2.5pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -49,845,410 | GEX Change vs 上次快照 -446,885,887 | Flip: Primary Flip: 670.63（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 93%（带内） ｜ IV 有效性: VALID 2438 / LOW 604 / INVALID 3088
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 670.63（全链重定价，覆盖 93%）
最近结构参考: Flip 671（现价低于该位 0.1%）
量化视角： 负 Gamma（4985万，历史分位 48%，中性区）｜由正转负（4.47亿）｜现价位于 Flip 下方 0.15%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 675（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 671（全链重定价，覆盖 93%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 585.0P — Vol 181 | 最新价 $0.02 | OI 4333→26228 (ΔOI +21895张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增21895张（+505.3% vs前日OI），连续性待观察（方向未知）
01-08 650.0P — Vol 787 | 最新价 $1.66 | OI 3547→15689 (ΔOI +12142张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增12142张（+342.3% vs前日OI），连续性待观察（方向未知）
01-15 692.0C — Vol 2,356 | 最新价 $3.51 | OI 232→11659 (ΔOI +11427张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增11427张（+4925.4% vs前日OI），连续性待观察（方向未知）
01-06 689.0C — Vol 165 | 最新价 $1.15 | OI 87→7574 (ΔOI +7487张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7487张（+8605.8% vs前日OI），连续性待观察（方向未知）
量化视角： 4 个事件合计 ΔOI ≈ 52,951 张（Put 34,037 / Call 18,914），跨 4 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $2M，买/卖方向不可观测）｜远端彩票/名义（1 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-31  C +2.9k / P +7.7k ｜ Activity MEDIUM △ ｜ 1D
01-04  C +11.0k / P +7.6k ｜ Activity HIGH ｜ 5D
01-05  C +3.6k / P +8.8k ｜ Activity HIGH ｜ 6D
01-06  C +2.3k / P +3.4k ｜ Activity HIGH ｜ 7D

📆 12-31 Forward Structure
存量OI: C 552.6k / P 660.6k，今日变化ΔOI: C +2.9k / P +7.7k，平值价格ATM: C $0.00 / P $0.51 ｜ ATM IV 11.4%，净 delta 敞口 461k shares
Top ΔOI: P 695 -6,714 ｜ P 670 +3,155 ｜ C 700 -2,723
仓位参考: Max Pain 667 ｜ Call Wall 680（+1.5%，弱）（OI 23.1k）
量化解读： 存量 Put 重｜ATM IV 11.4%｜历史 Rank 51%（近端代理）｜IV/RV 0.39×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 461,149 股

📆 01-04 Forward Structure
存量OI: C 55.1k / P 76.6k，今日变化ΔOI: C +11.0k / P +7.6k，平值价格ATM: C $4.56 / P $4.69 ｜ ATM IV 14.7%，净 delta 敞口 -130k shares
Top ΔOI: C 680 +2,402 ｜ C 688 +1,475 ｜ C 700 +1,308
仓位参考: Max Pain 675 ｜ Call Wall 688（+2.7%，弱）（OI 8.7k） ｜ Put Wall 660（-1.4%，弱）（OI 3.0k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 14.7%｜历史 Rank 51%（近端代理）｜IV/RV 0.51×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 129,651 股

📆 01-05 Forward Structure
存量OI: C 16.6k / P 23.9k，今日变化ΔOI: C +3.6k / P +8.8k，平值价格ATM: C $5.54 / P $5.58 ｜ ATM IV 16.2%，净 delta 敞口 -201k shares
Top ΔOI: P 670 +1,062 ｜ P 678 +804 ｜ C 682 +637
仓位参考: Max Pain 673 ｜ Call Wall 674（+0.7%，弱）（OI 1.7k） ｜ Put Wall 660（-1.4%）（OI 2.2k）
量化解读： 存量 Put 重｜ATM IV 16.2%｜历史 Rank 51%（近端代理）｜IV/RV 0.56×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 200,597 股

📆 01-06 Forward Structure
存量OI: C 24.2k / P 13.2k，今日变化ΔOI: C +2.3k / P +3.4k，平值价格ATM: C $6.50 / P $6.43 ｜ ATM IV 17.1%，净 delta 敞口 -36k shares
Top ΔOI: P 655 +499 ｜ P 665 +339 ｜ P 625 +324
仓位参考: Max Pain 675 ｜ Call Wall 689（+2.9%，弱）（OI 7.5k） ｜ Put Wall 660（-1.4%，弱）（OI 1.5k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 17.1%｜历史 Rank 51%（近端代理）｜IV/RV 0.59×（近似）｜净 delta 敞口 负 36,264 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 1（? put_buy_confirmation）
验证状态: N=141 ｜ OOS Lift N/A ｜ CI 下界 N/A
历史验证卡（独立Episode）: 命中率 41.1%（95% CI 27.2%-55.0%） ｜ 同标的×月基率 39.1% ｜ 超额 +2.1pp
证据等级: 观察级：与基率不可区分（不可作为信号）
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，未达验证资格（N=141）：regimes=0 < 2；OOS Lift N/A < +5pp；95% CI 下界 N/A 未 > 0；OOS 不可计算（规则冻结后数据不足）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-30/QQQ_evening.json