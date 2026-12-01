# 期权晨报 2026-12-01（快照 12:03 ET）

📊 市场环境

SPY $739.09 ｜ QQQ $670.01
VIX 19.90 ↓9.4%（5D -24.5%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 35.0（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据来源：全部更新自 2026-12-01

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周二 12-01 10:00　【高】ISM 制造业 PMI　预测 55 ｜ 实际 55.4 ｜ 前值 55.5　✅ 今日已公布
- 周二 12-01 10:00　【高】职位空缺(JOLTS) Job Openings　预测 7.45 ｜ 实际 7.739 ｜ 前值 7.525　✅ 今日已公布
- 周四 12-03 10:00　【高】ISM 非制造业 PMI　预测 54.5 ｜ 实际 待公布 ｜ 前值 54.5
- 周五 12-04 08:30　【高】Non Farm Payrolls　预测 90 ｜ 实际 待公布 ｜ 前值 165
- 周五 12-04 08:30　【高】失业率　预测 4.1 ｜ 实际 待公布 ｜ 前值 4.1
- 周五 12-04 10:00　【高】密歇根消费者信心 Consumer Sentiment Prel　预测 53 ｜ 实际 待公布 ｜ 前值 51

🔍 重点速览
🔴 **事件差分**: 12-04（3D）ATM IV 123.6% vs 12-11 107.7%（差 +15.9pp），覆盖 ISM 制造业 PMI、职位空缺(JOLTS) Job Openings 等
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-11 85C ΔOI -1,801（距现价 -4.5%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SNDK

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SNDK  昨收 89.83 → 今开 89.56（-0.3%） | 较昨收变动（含盘初走势） ｜ 今日高 90.36 ｜ 低 85.26

Options: P/C成交量 0.59 | OI比 0.53 | ATM IV 123.6% | Skew 3.4pp | Term 0.75 | ExpMove ±9.3%（近端） | Rank 78%
量化视角： IV 历史高位（Rank 78%，期权偏贵）｜期限结构倒挂（Term 0.75，近月 IV 高于远月）｜保护溢价中性（Skew 3.4pp）｜存量 Call 偏重（OI比 0.53）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.59×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.53×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-04（3D）±9.3% ｜ 12-11（10D）±14.2% ｜ 12-18（17D）±18.1% ｜ 12-24（23D）±20.8%
   ⇒ IV–VIX Spread: +103.7pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -5,399,106 | GEX Change vs 上次快照 -1,006,286 | Flip: Primary Flip: 91.24（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 1053 / LOW 737 / INVALID 680
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 91.24（全链重定价，覆盖 100%）
最近结构参考: Flip 91（现价低于该位 2.4%）
量化视角： 负 Gamma（540万，无历史分位）｜负 Gamma 加深（101万）｜现价位于 Flip 下方 2.43%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 90（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 91（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 120.0C — Vol 11,076 | 最新价 $0.62 | OI 772→8157 (ΔOI +7385张) | ΔOI/Volume 66.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7385张（+956.6% vs前日OI），连续性待观察（方向未知）
12-04 75.0C — Vol 8,170 | 最新价 $15.52 | OI 2358→8024 (ΔOI +5666张) | ΔOI/Volume 69.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5666张（+240.3% vs前日OI），连续性待观察（方向未知）
12-04 110.0P — Vol 5,598 | 最新价 $20.39 | OI 271→5659 (ΔOI +5388张) | ΔOI/Volume 96.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5388张（+1988.2% vs前日OI），连续性待观察（方向未知）
12-04 100.0C — Vol 24,257 | 最新价 $1.52 | OI 9407→13199 (ΔOI +3792张) | ΔOI/Volume 15.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3792张（+40.3% vs前日OI），连续性待观察（方向未知）
12-04 120.0C — Vol 5,387 | 最新价 $0.15 | OI 1108→4464 (ΔOI +3356张) | ΔOI/Volume 62.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3356张（+302.9% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 25,587 张（Put 5,388 / Call 20,199），跨 2 个期限｜有实质成本保护 1 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-04  C +30.2k / P +24.4k ｜ Activity HIGH ｜ 3D
12-11  C +11.3k / P +5.7k ｜ Activity HIGH ｜ 10D
12-18  C +5.4k / P -0.8k ｜ Activity HIGH ｜ 17D
12-24  C +1.8k / P +1.3k ｜ Activity HIGH ｜ 23D

📆 12-04 Forward Structure
存量OI: C 206.2k / P 109.5k，今日变化ΔOI: C +30.2k / P +24.4k，平值价格ATM: C $4.20 / P $4.07 ｜ ATM IV 123.6%，净 delta 敞口 -126k shares
Top ΔOI: C 75 +5,666 ｜ P 110 +5,388 ｜ C 100 +3,792
仓位参考: Max Pain 90 ｜ Call Wall 90（+1.1%，弱）（OI 7.8k） ｜ Put Wall 90（+1.1%，弱）（OI 4.7k）
量化解读： 存量 Call 重｜ATM IV 123.6%｜历史 Rank 78%（近端代理）｜IV/RV 0.15×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 125,690 股

📆 12-11 Forward Structure
存量OI: C 82.3k / P 51.2k，今日变化ΔOI: C +11.3k / P +5.7k，平值价格ATM: C $6.30 / P $6.35 ｜ ATM IV 107.7%，净 delta 敞口 -139k shares
Top ΔOI: C 120 +7,385 ｜ P 73 +2,090 ｜ C 85 -1,801
仓位参考: Max Pain 96
量化解读： 存量 Call 重｜ATM IV 107.7%｜历史 Rank 78%（近端代理）｜IV/RV 0.13×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 139,141 股

📆 12-18 Forward Structure
存量OI: C 590.7k / P 502.2k，今日变化ΔOI: C +5.4k / P -0.8k，平值价格ATM: C $8.20 / P $7.90 ｜ ATM IV 103.9%，净 delta 敞口 350k shares
Top ΔOI: C 110 +2,470 ｜ P 93 -1,728 ｜ P 70 +1,697
仓位参考: Max Pain 104 ｜ Call Wall 90（+1.1%，弱）（OI 5.7k） ｜ Put Wall 87.5（-1.7%，弱）（OI 24.6k）
量化解读： 存量两侧均衡｜ATM IV 103.9%｜历史 Rank 78%（近端代理）｜IV/RV 0.13×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 349,541 股

📆 12-24 Forward Structure
存量OI: C 34.6k / P 29.0k，今日变化ΔOI: C +1.8k / P +1.3k，平值价格ATM: C $8.80 / P $9.69 ｜ ATM IV 97.3%，净 delta 敞口 7k shares
Top ΔOI: P 77 +869 ｜ C 103 +364
仓位参考: Max Pain 106 ｜ Put Wall 87.5（-1.7%，弱）（OI 1.8k）
量化解读： 存量 Call 重｜ATM IV 97.3%｜历史 Rank 78%（近端代理）｜IV/RV 0.12×（近似）｜净 delta 敞口 正 6,604 股

📅 事件差分（观察，非因果）: 12-04（3D）ATM IV 123.6% vs 12-11 107.7%（差 +15.9pp）——覆盖 ISM 制造业 PMI、职位空缺(JOLTS) Job Openings 等
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 1（? put_buy_confirmation）
验证状态: N=111 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=111）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-01/SNDK_morning.json