# 期权晨报 2026-12-03（快照 10:20 ET）

📊 市场环境

SPY $735.64 ｜ QQQ $669.31
VIX 19.52 ↑6.2%（5D -27.2%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 46.6（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据来源：全部更新自 2026-12-03

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周四 12-03 10:00　【高】ISM 非制造业 PMI　预测 54.5 ｜ 实际 55.8 ｜ 前值 54.5　✅ 今日已公布
- 周五 12-04 08:30　【高】Non Farm Payrolls　预测 90 ｜ 实际 待公布 ｜ 前值 165
- 周五 12-04 08:30　【高】失业率　预测 4.1 ｜ 实际 待公布 ｜ 前值 4.1
- 周五 12-04 10:00　【高】密歇根消费者信心 Consumer Sentiment Prel　预测 53 ｜ 实际 待公布 ｜ 前值 51

🔍 重点速览
🔴 **Gamma Regime 切换**: POSITIVE → NEGATIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）
🟡 **事件差分**: 12-04 ATM IV 27.5% vs 12-07 14.3%（差 +13.2pp）
   ⇒ 覆盖事件的期限隐含波动相对相邻期限偏高（观察，非因果）
🟡 **近现价集中开仓**: 12-04 750C ΔOI +18,266（距现价 +2.0%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SPY

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SPY  昨收 738.86 → 今开 733.10（-0.8%） | 较昨收变动（含盘初走势） ｜ 今日高 736.45 ｜ 低 732.98

Options: P/C成交量 0.82 | OI比 1.19 | ATM IV 24.3% | Skew 3.5pp | Term 0.77 | ExpMove ±0.0%（近端） | Rank 90%
量化视角： IV 历史高位（Rank 90%，期权偏贵）｜期限结构倒挂（Term 0.77，近月 IV 高于远月）｜保护溢价中性（Skew 3.5pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.82×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 1.19×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量接近均衡
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 51% ｜ P/C OI(近端) 7%
量化视角的组合解读： Gamma 处于历史中位（GEX 分位 51%）｜近端持仓极端 Call 重（P/C OI 分位 7%，历史极低区）——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-04（1D）±0.0% ｜ 12-07（4D）±1.2% ｜ 12-08（5D）±1.4% ｜ 12-09（6D）±1.7%
   ⇒ IV–VIX Spread: +4.7pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -229,385,701 | GEX Change vs 上次快照 -454,629,666 | Flip: Primary Flip: 736.88（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 97%（带内） ｜ IV 有效性: VALID 2734 / LOW 406 / INVALID 2460
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 736.88（全链重定价，覆盖 97%）
最近结构参考: Flip 737（现价低于该位 0.2%）
量化视角： 负 Gamma（2.29亿，历史分位 51%，中性区）｜由正转负（4.55亿）｜现价位于 Flip 下方 0.25%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 738（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 737（全链重定价，覆盖 97%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 775.0C — Vol 102,426 | 最新价 $0.92 | OI 158704→237695 (ΔOI +78991张) | ΔOI/Volume 77.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增78991张（+49.8% vs前日OI），连续性待观察（方向未知）
12-31 778.0C — Vol 21,550 | 最新价 $0.72 | OI 1824→22003 (ΔOI +20179张) | ΔOI/Volume 93.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增20179张（+1106.3% vs前日OI），连续性待观察（方向未知）
12-31 779.0C — Vol 20,282 | 最新价 $0.66 | OI 907→20665 (ΔOI +19758张) | ΔOI/Volume 97.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增19758张（+2178.4% vs前日OI），连续性待观察（方向未知）
12-18 704.0P — Vol 23,360 | 最新价 $2.17 | OI 8840→27832 (ΔOI +18992张) | ΔOI/Volume 81.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增18992张（+214.8% vs前日OI），连续性待观察（方向未知）
12-04 750.0C — Vol 60,427 | 最新价 $0.22 | OI 23238→41504 (ΔOI +18266张) | ΔOI/Volume 30.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增18266张（+78.6% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 156,186 张（Put 18,992 / Call 137,194），跨 3 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $4M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 144.8k / P 172.9k，今日成交量: C 675.5k / P 553.5k，平值价格ATM: C $2.29 / P $1.58 ｜ ATM IV 24.3%，预期波动 ±0.5%，Max Pain 738
Top ΔOI: C 750 +7,942 ｜ C 745 +6,898 ｜ P 736 +6,552

📆 Forward Expiration Structure

12-04  C +77.9k / P +52.8k ｜ Activity HIGH ｜ 1D
12-07  C +10.4k / P +22.0k ｜ Activity HIGH ｜ 4D
12-08  C +7.2k / P +24.7k ｜ Activity HIGH ｜ 5D
12-09  C +51.9k / P +15.4k ｜ Activity HIGH ｜ 6D

📆 12-04 Forward Structure
存量OI: C 490.8k / P 485.5k，今日变化ΔOI: C +77.9k / P +52.8k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 27.5%，净 delta 敞口 -717k shares
Top ΔOI: C 750 +18,266 ｜ C 752 +15,302 ｜ C 745 +8,582
仓位参考: Max Pain 730 ｜ Call Wall 750（+2.0%）（OI 41.5k） ｜ Put Wall 720（-2.1%，弱）（OI 22.8k）
量化解读： 存量两侧均衡｜ATM IV 27.5%｜历史 Rank 90%（近端代理）｜IV/RV 1.07×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 717,159 股

📆 12-07 Forward Structure
存量OI: C 82.0k / P 95.5k，今日变化ΔOI: C +10.4k / P +22.0k，平值价格ATM: C $5.11 / P $4.04 ｜ ATM IV 14.3%，净 delta 敞口 -546k shares
Top ΔOI: P 730 +3,669 ｜ P 735 +3,444 ｜ P 738 +2,886
仓位参考: Max Pain 735 ｜ Call Wall 750（+2.0%，弱）（OI 5.0k） ｜ Put Wall 735（-0.0%，弱）（OI 7.5k）
量化解读： 存量两侧均衡｜ATM IV 14.3%｜历史 Rank 90%（近端代理）｜IV/RV 0.56×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 545,663 股

📆 12-08 Forward Structure
存量OI: C 39.0k / P 61.3k，今日变化ΔOI: C +7.2k / P +24.7k，平值价格ATM: C $5.85 / P $4.71 ｜ ATM IV 14.8%，净 delta 敞口 -72k shares
仓位参考: Max Pain 731 ｜ Call Wall 757（+3.0%，弱）（OI 5.6k）
量化解读： 存量 Put 重｜ATM IV 14.8%｜历史 Rank 90%（近端代理）｜IV/RV 0.58×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 72,041 股

📆 12-09 Forward Structure
存量OI: C 87.3k / P 121.4k，今日变化ΔOI: C +51.9k / P +15.4k，平值价格ATM: C $6.82 / P $5.72 ｜ ATM IV 16.1%，净 delta 敞口 -94k shares
Top ΔOI: C 770 +13,776 ｜ C 765 +12,291 ｜ C 780 +8,882
仓位参考: Max Pain 737 ｜ Call Wall 747（+1.6%，弱）（OI 4.5k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 16.1%｜历史 Rank 90%（近端代理）｜IV/RV 0.63×（近似）｜净 delta 敞口 负 94,201 股

📅 事件差分（观察，非因果）: 12-04（1D）ATM IV 27.5% vs 12-07 14.3%（差 +13.2pp）——覆盖 ISM 非制造业 PMI、Non Farm Payrolls、失业率、密歇根消费者信心 Consumer Sentiment Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 1（? put_buy_confirmation）
验证状态: N=111 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=111）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-03/SPY_morning.json