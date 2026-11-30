# 期权晚报 2026-11-30（快照 16:40 ET）

📊 市场环境

SPY $732.92 ｜ QQQ $658.15
VIX 21.96 ↓7.8%（5D -17.5%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 29.1（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据来源：全部更新自 2026-11-30

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周二 12-01 10:00　【高】ISM 制造业 PMI　预测 55 ｜ 实际 待公布 ｜ 前值 55.5
- 周二 12-01 10:00　【高】职位空缺(JOLTS) Job Openings　预测 7.45 ｜ 实际 待公布 ｜ 前值 7.523
- 周四 12-03 10:00　【高】ISM 非制造业 PMI　预测 54.5 ｜ 实际 待公布 ｜ 前值 54.5
- 周五 12-04 08:30　【高】Non Farm Payrolls　预测 90 ｜ 实际 待公布 ｜ 前值 165
- 周五 12-04 08:30　【高】失业率　预测 4.1 ｜ 实际 待公布 ｜ 前值 4.1
- 周五 12-04 10:00　【高】密歇根消费者信心 Consumer Sentiment Prel　预测 53 ｜ 实际 待公布 ｜ 前值 51

🔍 重点速览
🔴 **事件差分**: 12-04（4D）ATM IV 130.2% vs 12-11 114.5%（差 +15.7pp），覆盖 ISM 制造业 PMI、职位空缺(JOLTS) Job Openings 等
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-04 90C ΔOI +5,009（距现价 +0.2%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SNDK

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SNDK: 今开 90.80 → 收盘 89.83（-1.1%） ｜ 今日高 94.51 ｜ 低 87.17 ｜ 昨收 85.36 → 收盘 89.83（+5.2%）
Target 等待验证: 3D 收盘涨跌 <= -0.02（3D） — PENDING（评估日 ≈ 2026-12-03，窗口结束前不做对错判定）

Options: P/C成交量 0.54 | OI比 0.48 | ATM IV 130.2% | Skew 6.5pp | Term 0.75 | ExpMove ±11.0%（近端） | Rank 83%
量化视角： IV 历史高位（Rank 83%，期权偏贵）｜期限结构倒挂（Term 0.75，近月 IV 高于远月）｜保护溢价显著（Skew 6.5pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.48）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.54×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.48×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-04（4D）±11.0% ｜ 12-11（11D）±15.4% ｜ 12-18（18D）±19.4% ｜ 12-24（24D）±21.1%
   ⇒ IV–VIX Spread: +108.3pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -3,491,164 | GEX Change vs 上次快照 -3,620,975 | Flip: Primary Flip: 91.76（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 1075 / LOW 683 / INVALID 712
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 91.76（全链重定价，覆盖 100%）
最近结构参考: Flip 92（现价低于该位 2.1%）
量化视角： 负 Gamma（349万，无历史分位）｜由正转负（362万）｜现价位于 Flip 下方 2.11%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 88（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 92（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-04 90.0C — Vol 15,413 | 最新价 $4.90 | OI 2387→7396 (ΔOI +5009张) | ΔOI/Volume 32.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5009张（+209.8% vs前日OI），连续性待观察（方向未知）
12-04 100.0C — Vol 24,257 | 最新价 $1.52 | OI 6496→9407 (ΔOI +2911张) | ΔOI/Volume 12.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2911张（+44.8% vs前日OI），连续性待观察（方向未知）
12-04 95.0C — Vol 12,080 | 最新价 $2.80 | OI 2744→5195 (ΔOI +2451张) | ΔOI/Volume 20.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2451张（+89.3% vs前日OI），连续性待观察（方向未知）
12-04 68.0P — Vol 610 | 最新价 $0.20 | OI 227→2285 (ΔOI +2058张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2058张（+906.6% vs前日OI），连续性待观察（方向未知）
12-18 80.0C — Vol 974 | 最新价 $14.53 | OI 3597→5627 (ΔOI +2030张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2030张（+56.4% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 14,459 张（Put 2,058 / Call 12,401），跨 2 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-04  C +28.3k / P +13.7k ｜ Activity HIGH ｜ 4D
12-11  C +4.0k / P +1.8k ｜ Activity HIGH ｜ 11D
12-18  C +10.8k / P -0.1k ｜ Activity HIGH ｜ 18D
12-24  C +1.0k / P +0.2k ｜ Activity MEDIUM △ ｜ 24D

📆 12-04 Forward Structure
存量OI: C 176.0k / P 85.1k，今日变化ΔOI: C +28.3k / P +13.7k，平值价格ATM: C $4.90 / P $5.00 ｜ ATM IV 130.2%，净 delta 敞口 916k shares
Top ΔOI: C 90 +5,009 ｜ C 100 +2,911 ｜ C 95 +2,451
仓位参考: Max Pain 88 ｜ Call Wall 90（+0.2%，弱）（OI 7.4k） ｜ Put Wall 87.5（-2.6%，弱）（OI 3.7k）
量化解读： 存量 Call 重｜ATM IV 130.2%｜历史 Rank 83%（近端代理）｜IV/RV 0.16×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 915,934 股

📆 12-11 Forward Structure
存量OI: C 71.0k / P 45.6k，今日变化ΔOI: C +4.0k / P +1.8k，平值价格ATM: C $7.00 / P $6.85 ｜ ATM IV 114.5%，净 delta 敞口 111k shares
Top ΔOI: C 85 +1,226 ｜ C 110 +997 ｜ P 73 +646
仓位参考: Max Pain 95 ｜ Call Wall 85（-5.4%，弱）（OI 2.9k）
量化解读： 存量 Call 重｜ATM IV 114.5%｜历史 Rank 83%（近端代理）｜IV/RV 0.14×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 110,833 股

📆 12-18 Forward Structure
存量OI: C 585.3k / P 503.0k，今日变化ΔOI: C +10.8k / P -0.1k，平值价格ATM: C $8.70 / P $8.69 ｜ ATM IV 109.5%，净 delta 敞口 697k shares
Top ΔOI: C 80 +2,030 ｜ P 175 -1,936 ｜ C 125 +1,483
仓位参考: Max Pain 105 ｜ Call Wall 90（+0.2%，弱）（OI 5.5k） ｜ Put Wall 87.5（-2.6%，弱）（OI 24.4k）
量化解读： 存量两侧均衡｜ATM IV 109.5%｜历史 Rank 83%（近端代理）｜IV/RV 0.14×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 697,372 股

12-24（MEDIUM △）Top ΔOI: 100C +148 ｜ 85C +145
12-24（MEDIUM △）仓位参考: Max Pain 108 ｜ Put Wall 87.5（-2.6%，弱）（OI 1.8k）

📅 事件差分（观察，非因果）: 12-04（4D）ATM IV 130.2% vs 12-11 114.5%（差 +15.7pp）——覆盖 ISM 制造业 PMI、职位空缺(JOLTS) Job Openings 等
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 1（? put_buy_confirmation）
验证状态: N=111 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=111）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-11-30/SNDK_evening.json