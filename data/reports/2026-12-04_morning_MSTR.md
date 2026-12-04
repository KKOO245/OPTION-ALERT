# 期权晨报 2026-12-04（快照 10:20 ET）

📊 市场环境

SPY $727.91 ｜ QQQ $654.41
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
🔴 **Vol Regime 升档**: NORMAL → ELEVATED（vol_regime_v1）
   ⇒ 波动环境升档仅作环境标签，不判方向、不参与 Gate
🟡 **近现价集中开仓**: 12-11 68P ΔOI +8,058（距现价 +1.0%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-11 80C ΔOI +33,288 占该期限总 OI 13.6%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）

📌 周末待办（详情见今晚晚报）：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull
• 数据归档：明天（周六）10:30 自动运行，请保持电脑开机；若未自动运行，手动执行：D:\git\python\python.exe C:\Users\Kody\Documents\Codex\2026-08-17\xian\work\OPTION-ALERT\scripts\archive_eod.py


## MSTR

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
MSTR  昨收 70.96 → 今开 70.38（-0.8%） | 较昨收变动（含盘初走势） ｜ 今日高 70.86 ｜ 低 65.95

Options: P/C成交量 1.33 | OI比 0.76 | ATM IV 222.7% | Skew 38.2pp | Term 0.53 | ExpMove ±15.2%（近端） | Rank 100%
量化视角： IV 历史高位（Rank 100%，期权偏贵）｜期限结构倒挂（Term 0.53，近月 IV 高于远月）｜保护溢价显著（Skew 38.2pp，Put 明显贵于 Call）｜⚠️ 重点观察：存量 Call 重（OI比 0.76）+ 当日成交偏 Put（P/C量 1.33）——结构背离，买/卖方向不可观测——观察点，非方向信号
   ⇒ Put/Call Volume: 1.33×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 0.76×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-11（7D）±15.2% ｜ 12-18（14D）±20.3% ｜ 12-24（20D）±23.6% ｜ 12-31（27D）±24.3%
   ⇒ IV–VIX Spread: +201.6pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -10,771,478 | GEX Change vs 上次快照 26,160,988 | Flip: Primary Flip: 69.80（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 91%（带内） ｜ IV 有效性: VALID 383 / LOW 197 / INVALID 460
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 69.80（全链重定价，覆盖 91%）
最近结构参考: Flip 70（现价低于该位 3.5%）
量化视角： 负 Gamma（1077万，无历史分位）｜负 Gamma 缓解（+2616万）｜现价位于 Flip 下方 3.53%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 79（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 70（全链重定价，覆盖 91%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 80.0C — Vol 41,871 | 最新价 $2.02 | OI 667→33955 (ΔOI +33288张) | ΔOI/Volume 79.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增33288张（+4990.7% vs前日OI），连续性待观察（方向未知）
12-11 75.0C — Vol 33,939 | 最新价 $3.70 | OI 420→30379 (ΔOI +29959张) | ΔOI/Volume 88.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增29959张（+7133.1% vs前日OI），连续性待观察（方向未知）
12-11 68.0P — Vol 9,905 | 最新价 $4.10 | OI 602→8660 (ΔOI +8058张) | ΔOI/Volume 81.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8058张（+1338.5% vs前日OI），连续性待观察（方向未知）
12-11 61.0P — Vol 7,226 | 最新价 $2.27 | OI 37→6344 (ΔOI +6307张) | ΔOI/Volume 87.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6307张（+17046.0% vs前日OI），连续性待观察（方向未知）
12-11 76.0C — Vol 6,339 | 最新价 $3.50 | OI 67→5902 (ΔOI +5835张) | ΔOI/Volume 92.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5835张（+8709.0% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 83,447 张（Put 14,365 / Call 69,082），跨 1 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $5M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 240.9k / P 182.5k，今日成交量: C 24.7k / P 33.0k，平值价格ATM: C $1.52 / P $1.69 ｜ ATM IV 222.7%，预期波动 ±4.8%，Max Pain 79
Top ΔOI: C 85 -35,234 ｜ C 90 -29,352 ｜ C 83 -7,856

📆 Forward Expiration Structure

12-11  C +86.0k / P +38.6k ｜ Activity HIGH ｜ 7D
12-18  C +6.7k / P +1.0k ｜ Activity HIGH ｜ 14D
12-24  C +2.4k / P +5.6k ｜ Activity HIGH ｜ 20D
12-31  C +5.9k / P +4.7k ｜ Activity HIGH ｜ 27D

📆 12-11 Forward Structure
存量OI: C 123.0k / P 122.1k，今日变化ΔOI: C +86.0k / P +38.6k，平值价格ATM: C $5.20 / P $5.05 ｜ ATM IV 138.2%，净 delta 敞口 827k shares
Top ΔOI: C 80 +33,288 ｜ C 75 +29,959 ｜ P 68 +8,058
仓位参考: Max Pain 75 ｜ Put Wall 65（-3.5%，弱）（OI 12.2k）
量化解读： 存量两侧均衡｜ATM IV 138.2%｜历史 Rank 100%（近端代理）｜IV/RV 1.45×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 827,171 股

📆 12-18 Forward Structure
存量OI: C 283.9k / P 233.0k，今日变化ΔOI: C +6.7k / P +1.0k，平值价格ATM: C $6.95 / P $6.70 ｜ ATM IV 128.7%，净 delta 敞口 915k shares
Top ΔOI: P 45 -4,570 ｜ P 30 -4,238
仓位参考: Max Pain 90 ｜ Put Wall 70（+4.0%，弱）（OI 17.9k）
量化解读： 存量 Call 重｜ATM IV 128.7%｜历史 Rank 100%（近端代理）｜IV/RV 1.35×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 915,169 股

📆 12-24 Forward Structure
存量OI: C 12.1k / P 31.0k，今日变化ΔOI: C +2.4k / P +5.6k，平值价格ATM: C $9.47 / P $6.43 ｜ ATM IV 125.2%，净 delta 敞口 19k shares
Top ΔOI: P 60 +1,995 ｜ P 45 +1,011
仓位参考: Max Pain 95 ｜ Put Wall 65（-3.5%，弱）（OI 1.8k）
量化解读： 存量 Put 重｜ATM IV 125.2%｜历史 Rank 100%（近端代理）｜IV/RV 1.32×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 18,988 股

📆 12-31 Forward Structure
存量OI: C 16.0k / P 38.0k，今日变化ΔOI: C +5.9k / P +4.7k，平值价格ATM: C $9.65 / P $6.70 ｜ ATM IV 118.8%，净 delta 敞口 36k shares
Top ΔOI: P 50 +2,327 ｜ C 120 +2,295 ｜ P 45 +897
仓位参考: Max Pain 90
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 118.8%｜历史 Rank 100%（近端代理）｜IV/RV 1.25×（近似）｜净 delta 敞口 正 35,534 股

📅 事件差分（观察，非因果）: 12-11（7D）ATM IV 138.2% vs 12-18 128.7%（差 +9.5pp）——覆盖 Non Farm Payrolls、失业率、密歇根消费者信心 Consumer Sentiment Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 1（? put_buy_confirmation）
验证状态: N=111 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=111）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-04/MSTR_morning.json