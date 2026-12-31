# 期权晨报 2026-12-31（快照 10:20 ET）

📊 市场环境

SPY $725.20 ｜ QQQ $661.96
VIX 17.55 ↑4.3%（5D +11.9%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 41.7（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-31 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 01-04 670C ΔOI +4,181（距现价 +0.5%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## QQQ---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
QQQ  昨收 669.63 → 今开 668.35（-0.2%） | 较昨收变动（含盘初走势） ｜ 今日高 669.53 ｜ 低 664.10

Options: P/C成交量 1.09 | OI比 1.14 | ATM IV 30.7% | Skew 3.5pp | Term 0.67 | ExpMove ±1.3%（近端） | Rank 86%
量化视角： IV 历史高位（Rank 86%，期权偏贵）｜期限结构倒挂（Term 0.67，近月 IV 高于远月）｜保护溢价中性（Skew 3.5pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 1.09×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 1.14×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量接近均衡
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 49% ｜ P/C OI(近端) 12%
量化视角的组合解读： Gamma 处于历史中位（GEX 分位 49%）｜近端持仓结构中性（P/C OI 分位 12%）——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 01-04（4D）±1.3% ｜ 01-05（5D）±1.6% ｜ 01-06（6D）±1.9% ｜ 01-07（7D）±2.1%
   ⇒ IV–VIX Spread: +13.2pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -36,221,395 | GEX Change vs 上次快照 -18,385,573 | Flip: Primary Flip: 667.09（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 90%（带内） ｜ IV 有效性: VALID 2548 / LOW 506 / INVALID 2996
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 667.09（全链重定价，覆盖 90%）
最近结构参考: Flip 667（现价低于该位 0.1%）
量化视角： 负 Gamma（3622万，历史分位 49%，中性区）｜负 Gamma 加深（1839万）｜现价位于 Flip 下方 0.09%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 666（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 667（全链重定价，覆盖 90%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-29 695.0C — Vol 39,312 | 最新价 $5.04 | OI 6133→39672 (ΔOI +33539张) | ΔOI/Volume 85.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增33539张（+546.9% vs前日OI），连续性待观察（方向未知）
01-29 655.0P — Vol 25,631 | 最新价 $9.54 | OI 2952→28293 (ΔOI +25341张) | ΔOI/Volume 98.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增25341张（+858.4% vs前日OI），连续性待观察（方向未知）
12-31 675.0C — Vol 54,058 | 最新价 $0.88 | OI 13840→19425 (ΔOI +5585张) | ΔOI/Volume 10.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5585张（+40.4% vs前日OI），连续性待观察（方向未知）
01-11 700.0C — Vol 6,442 | 最新价 $0.42 | OI 770→6263 (ΔOI +5493张) | ΔOI/Volume 85.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5493张（+713.4% vs前日OI），连续性待观察（方向未知）
01-12 680.0C — Vol 9,961 | 最新价 $4.73 | OI 163→5506 (ΔOI +5343张) | ΔOI/Volume 53.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5343张（+3277.9% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 75,301 张（Put 25,341 / Call 49,960），跨 4 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $24M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 605.3k / P 691.1k，今日成交量: C 380.2k / P 415.4k，平值价格ATM: C $2.37 / P $2.05 ｜ ATM IV 30.7%，预期波动 ±0.7%，Max Pain 666
Top ΔOI: P 680 -10,475 ｜ C 675 +5,585 ｜ P 668 +4,350

📆 Forward Expiration Structure

01-04  C +17.2k / P +20.4k ｜ Activity HIGH ｜ 4D
01-05  C +6.8k / P +7.2k ｜ Activity HIGH ｜ 5D
01-06  C +6.6k / P +8.4k ｜ Activity HIGH ｜ 6D
01-07  C +4.6k / P +3.7k ｜ Activity HIGH ｜ 7D

📆 01-04 Forward Structure
存量OI: C 72.4k / P 97.1k，今日变化ΔOI: C +17.2k / P +20.4k，平值价格ATM: C $4.49 / P $4.12 ｜ ATM IV 15.0%，净 delta 敞口 -123k shares
Top ΔOI: C 670 +4,181 ｜ P 650 +2,884 ｜ P 660 +2,745
仓位参考: Max Pain 670 ｜ Call Wall 670（+0.5%，弱）（OI 5.5k） ｜ Put Wall 660（-1.0%，弱）（OI 5.8k）
量化解读： 存量 Put 重｜ATM IV 15.0%｜历史 Rank 86%（近端代理）｜IV/RV 0.51×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 123,168 股

📆 01-05 Forward Structure
存量OI: C 23.4k / P 31.2k，今日变化ΔOI: C +6.8k / P +7.2k，平值价格ATM: C $5.57 / P $5.30 ｜ ATM IV 17.0%，净 delta 敞口 5k shares
Top ΔOI: P 600 +2,390 ｜ C 685 +1,227 ｜ P 645 +724
仓位参考: Max Pain 672 ｜ Call Wall 674（+1.1%，弱）（OI 2.4k） ｜ Put Wall 660（-1.0%，弱）（OI 2.5k）
量化解读： 存量 Put 重｜ATM IV 17.0%｜历史 Rank 86%（近端代理）｜IV/RV 0.58×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 5,115 股

📆 01-06 Forward Structure
存量OI: C 30.8k / P 21.6k，今日变化ΔOI: C +6.6k / P +8.4k，平值价格ATM: C $6.57 / P $6.13 ｜ ATM IV 18.1%，净 delta 敞口 -13k shares
Top ΔOI: P 600 +2,036 ｜ C 677 +1,164 ｜ P 653 +730
仓位参考: Max Pain 673 ｜ Put Wall 660（-1.0%，弱）（OI 1.7k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 18.1%｜历史 Rank 86%（近端代理）｜IV/RV 0.62×（近似）｜净 delta 敞口 负 13,354 股

📆 01-07 Forward Structure
存量OI: C 17.6k / P 9.4k，今日变化ΔOI: C +4.6k / P +3.7k，平值价格ATM: C $7.35 / P $6.59 ｜ ATM IV 18.9%，净 delta 敞口 -40k shares
Top ΔOI: C 699 +680 ｜ P 660 +543 ｜ C 710 +515
仓位参考: Max Pain 675 ｜ Put Wall 670（+0.5%，弱）（OI 0.7k）
量化解读： 存量 Call 重｜ATM IV 18.9%｜历史 Rank 86%（近端代理）｜IV/RV 0.65×（近似）｜净 delta 敞口 负 40,404 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 1（? put_buy_confirmation）
验证状态: N=141 ｜ OOS Lift N/A ｜ CI 下界 N/A
历史验证卡（独立Episode）: 命中率 41.1%（95% CI 27.2%-55.0%） ｜ 同标的×月基率 39.3% ｜ 超额 +1.9pp
证据等级: 观察级：与基率不可区分（不可作为信号）
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，未达验证资格（N=141）：regimes=0 < 2；OOS Lift N/A < +5pp；95% CI 下界 N/A 未 > 0；OOS 不可计算（规则冻结后数据不足）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-31/QQQ_morning.json