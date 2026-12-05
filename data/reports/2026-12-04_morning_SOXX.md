# 期权晨报 2026-12-04（快照 10:20 ET）

📊 市场环境

SPY $723.78 ｜ QQQ $654.41
VIX 21.16 ↑14.6%（5D -11.1%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 39.8（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据来源：全部更新自 2026-12-04

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周五 12-04 08:30　【高】Non Farm Payrolls　预测 90 ｜ 实际 -6 ｜ 前值 144　✅ 今日已公布
- 周五 12-04 08:30　【高】失业率　预测 4.1 ｜ 实际 4 ｜ 前值 4.1　✅ 今日已公布
- 周五 12-04 10:00　【高】密歇根消费者信心 Consumer Sentiment Prel　预测 53 ｜ 实际 55.7 ｜ 前值 51　✅ 今日已公布

🔍 重点速览
🔴 **Gamma Regime 切换**: POSITIVE → NEGATIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）
🔴 **Vol Regime 升档**: NORMAL → ELEVATED（vol_regime_v1）
   ⇒ 波动环境升档仅作环境标签，不判方向、不参与 Gate
🟡 **近现价集中开仓**: 12-31 135P ΔOI +7,916（距现价 -2.0%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）

📌 周末待办（详情见今晚晚报）：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull
• 数据归档：明天（周六）10:30 自动运行，请保持电脑开机；若未自动运行，手动执行：D:\git\python\python.exe C:\Users\Kody\Documents\Codex\2026-08-17\xian\work\OPTION-ALERT\scripts\archive_eod.py


## SOXX

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SOXX  昨收 147.30 → 今开 139.87（-5.0%） | 较昨收变动（含盘初走势） ｜ 今日高 140.09 ｜ 低 136.44

Options: P/C成交量 0.86 | OI比 2.05 | ATM IV 108.6% | Skew -7.8pp | Term 0.51 | ExpMove ±10.7%（近端） | Rank 100%
量化视角： IV 历史高位（Rank 100%，期权偏贵）｜期限结构倒挂（Term 0.51，近月 IV 高于远月）｜Put 保护异常便宜（Skew -7.8pp，Put IV < Call IV）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.86×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 2.05×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 12-11（7D）±10.7% ｜ 12-18（14D）±9.9% ｜ 12-24（20D）±12.9% ｜ 12-31（27D）±12.0%
   ⇒ IV–VIX Spread: +87.5pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -4,715,614 | GEX Change vs 上次快照 -31,847,232 | Flip: Primary Flip: 138.89（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 94%（带内） ｜ IV 有效性: VALID 550 / LOW 264 / INVALID 628
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 138.89（全链重定价，覆盖 94%）
Call Wall 145（弱结构｜现价低于该位 5.0%）
最近结构参考: Flip 139（现价低于该位 0.8%）
量化视角： 负 Gamma（472万，无历史分位）｜由正转负（3185万）｜现价位于 Flip 下方 0.79%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 140（MaxPain，仅结算参考） / 145（Call Wall，弱结构）。
• Gamma 区域：切换参考 139（全链重定价，覆盖 94%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 135.0P — Vol 9,514 | 最新价 $3.85 | OI 7571→15487 (ΔOI +7916张) | ΔOI/Volume 83.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7916张（+104.6% vs前日OI），连续性待观察（方向未知）
12-18 130.0P — Vol 3,886 | 最新价 $1.65 | OI 12136→14856 (ΔOI +2720张) | ΔOI/Volume 70.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2720张（+22.4% vs前日OI），连续性待观察（方向未知）
12-18 155.0C — Vol 4,999 | 最新价 $3.17 | OI 28402→30110 (ΔOI +1708张) | ΔOI/Volume 34.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1708张（+6.0% vs前日OI），连续性待观察（方向未知）
12-18 160.0C — Vol 1,611 | 最新价 $2.05 | OI 5889→7092 (ΔOI +1203张) | ΔOI/Volume 74.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1203张（+20.4% vs前日OI），连续性待观察（方向未知）
12-11 145.0P — Vol 1,415 | 最新价 $4.00 | OI 229→1148 (ΔOI +919张) | ΔOI/Volume 65.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增919张（+401.3% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 14,466 张（Put 11,555 / Call 2,911），跨 3 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $4M，买/卖方向不可观测）｜多期限 Put 集中加仓呈尾部对冲特征（买/卖方向不可观测）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 28.2k / P 57.9k，今日成交量: C 2.1k / P 1.8k，平值价格ATM: C $1.52 / P $1.90 ｜ ATM IV 108.6%，预期波动 ±2.5%，Max Pain 140
Top ΔOI: P 147 +673 ｜ C 150 +589 ｜ C 144 +499

📆 Forward Expiration Structure

12-11  C +1.6k / P +1.9k ｜ Activity HIGH ｜ 7D
12-18  C +3.7k / P +2.7k ｜ Activity HIGH ｜ 14D
12-24  C +0.5k / P +45 ｜ Activity MEDIUM △ ｜ 20D
12-31  C +0.8k / P +8.3k ｜ Activity HIGH ｜ 27D

📆 12-11 Forward Structure
存量OI: C 15.2k / P 33.1k，今日变化ΔOI: C +1.6k / P +1.9k，平值价格ATM: C $10.50 / P $4.30 ｜ ATM IV 67.5%，净 delta 敞口 -99k shares
Top ΔOI: P 145 +919 ｜ C 148 +595
仓位参考: Max Pain 140 ｜ Call Wall 135（-2.0%）（OI 2.7k） ｜ Put Wall 134（-2.8%）（OI 10.1k）
量化解读： 存量 Put 重｜ATM IV 67.5%｜历史 Rank 100%（近端代理）｜IV/RV 0.81×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 99,272 股

📆 12-18 Forward Structure
存量OI: C 310.5k / P 202.7k，今日变化ΔOI: C +3.7k / P +2.7k，平值价格ATM: C $7.00 / P $6.60 ｜ ATM IV 61.6%，净 delta 敞口 -36k shares
Top ΔOI: P 130 +2,720 ｜ C 155 +1,708 ｜ C 160 +1,203
仓位参考: Max Pain 145 ｜ Call Wall 145（+5.2%，弱）（OI 58.8k） ｜ Put Wall 130（-5.7%，弱）（OI 14.9k）
量化解读： 存量 Call 重｜ATM IV 61.6%｜历史 Rank 100%（近端代理）｜IV/RV 0.74×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 36,386 股

12-24（MEDIUM △）Top ΔOI: 130P -120 ｜ 129P +77
12-24（MEDIUM △）仓位参考: Max Pain 131 ｜ Call Wall 131（-4.9%）（OI 10.0k）

📆 12-31 Forward Structure
存量OI: C 13.6k / P 20.5k，今日变化ΔOI: C +0.8k / P +8.3k，平值价格ATM: C $7.90 / P $8.60 ｜ ATM IV 55.5%，净 delta 敞口 -335k shares
Top ΔOI: P 135 +7,916 ｜ C 148 +244 ｜ P 146 +227
仓位参考: Max Pain 140 ｜ Call Wall 145（+5.2%，弱）（OI 3.2k） ｜ Put Wall 135（-2.0%）（OI 15.5k）
量化解读： 存量 Put 重｜ATM IV 55.5%｜历史 Rank 100%（近端代理）｜IV/RV 0.66×（近似）｜净 delta 敞口 负 335,335 股

📅 事件差分（观察，非因果）: 12-11（7D）ATM IV 67.5% vs 12-18 61.6%（差 +6.0pp）——覆盖 Non Farm Payrolls、失业率、密歇根消费者信心 Consumer Sentiment Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 1（? put_buy_confirmation）
验证状态: N=111 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=111）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-04/SOXX_morning.json