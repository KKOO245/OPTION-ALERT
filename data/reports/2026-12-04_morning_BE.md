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

📌 周末待办（详情见今晚晚报）：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull
• 数据归档：明天（周六）10:30 自动运行，请保持电脑开机；若未自动运行，手动执行：D:\git\python\python.exe C:\Users\Kody\Documents\Codex\2026-08-17\xian\work\OPTION-ALERT\scripts\archive_eod.py


## BE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
BE  昨收 227.18 → 今开 214.97（-5.4%） | 较昨收变动（含盘初走势） ｜ 今日高 217.75 ｜ 低 210.95

Options: P/C成交量 0.69 | OI比 0.90 | ATM IV 144.4% | Skew 6.1pp | Term 0.61 | ExpMove ±10.8%（近端） | Rank 89%
量化视角： IV 历史高位（Rank 89%，期权偏贵）｜期限结构倒挂（Term 0.61，近月 IV 高于远月）｜保护溢价显著（Skew 6.1pp，Put 明显贵于 Call）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.69×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.90×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-11（7D）±10.8% ｜ 12-18（14D）±14.9% ｜ 12-24（20D）±17.4% ｜ 12-31（27D）±17.1%
   ⇒ IV–VIX Spread: +123.3pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 4,522,199 | GEX Change vs 上次快照 -4,113,583 | Flip: Primary Flip: 204.11（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 97%（带内） ｜ IV 有效性: VALID 580 / LOW 167 / INVALID 275
结构观察区: Primary Flip 204.11（全链重定价，覆盖 97%）
最近结构参考: Flip 204（现价高于该位 4.6%）
量化视角： 正 Gamma（452万，无历史分位）｜正 Gamma 减弱（411万）｜现价位于 Flip 上方 4.61%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 200（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 204（全链重定价，覆盖 97%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-04 250.0C — Vol 7,140 | 最新价 $0.33 | OI 3677→5194 (ΔOI +1517张) | ΔOI/Volume 21.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1517张（+41.3% vs前日OI），连续性待观察（方向未知）
12-04 235.0C — Vol 6,354 | 最新价 $2.30 | OI 723→2080 (ΔOI +1357张) | ΔOI/Volume 21.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1357张（+187.7% vs前日OI），连续性待观察（方向未知）
12-11 250.0C — Vol 4,238 | 最新价 $4.85 | OI 847→1798 (ΔOI +951张) | ΔOI/Volume 22.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增951张（+112.3% vs前日OI），连续性待观察（方向未知）
12-04 240.0C — Vol 8,591 | 最新价 $1.26 | OI 2701→3577 (ΔOI +876张) | ΔOI/Volume 10.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增876张（+32.4% vs前日OI），连续性待观察（方向未知）
12-11 230.0C — Vol 2,028 | 最新价 $11.47 | OI 936→1780 (ΔOI +844张) | ΔOI/Volume 41.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增844张（+90.2% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 5,545 张（Put 0 / Call 5,545），跨 2 个期限——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 55.9k / P 50.4k，今日成交量: C 9.5k / P 6.6k，平值价格ATM: C $3.80 / P $2.89 ｜ ATM IV 144.4%，预期波动 ±3.1%，Max Pain 200
Top ΔOI: C 250 +1,517 ｜ C 235 +1,357 ｜ C 240 +876

📆 Forward Expiration Structure

12-11  C +3.0k / P +1.5k ｜ Activity HIGH ｜ 7D
12-18  C +1.2k / P +0.6k ｜ Activity HIGH ｜ 14D
12-24  C +0.1k / P +0.3k ｜ Activity MEDIUM △ ｜ 20D
12-31  C +0.5k / P +0.4k ｜ Activity HIGH ｜ 27D

📆 12-11 Forward Structure
存量OI: C 19.1k / P 15.2k，今日变化ΔOI: C +3.0k / P +1.5k，平值价格ATM: C $12.30 / P $10.70 ｜ ATM IV 99.1%，净 delta 敞口 3k shares
Top ΔOI: C 250 +951 ｜ C 230 +844 ｜ C 235 +315
仓位参考: Max Pain 200 ｜ Call Wall 230（+7.7%，弱）（OI 1.8k） ｜ Put Wall 225（+5.4%，弱）（OI 0.8k）
量化解读： 存量 Call 重｜ATM IV 99.1%｜历史 Rank 89%（近端代理）｜IV/RV 0.72×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 3,184 股

📆 12-18 Forward Structure
存量OI: C 75.6k / P 89.2k，今日变化ΔOI: C +1.2k / P +0.6k，平值价格ATM: C $17.35 / P $14.54 ｜ ATM IV 96.1%，净 delta 敞口 -19k shares
Top ΔOI: P 210 +622 ｜ C 227 +333
仓位参考: Max Pain 200 ｜ Call Wall 200（-6.3%，弱）（OI 5.5k） ｜ Put Wall 200（-6.3%，弱）（OI 7.1k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 96.1%｜历史 Rank 89%（近端代理）｜IV/RV 0.69×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 19,032 股

12-24（MEDIUM △）Top ΔOI: 200P +135 ｜ 225P +48
12-24（MEDIUM △）仓位参考: Max Pain 180 ｜ Call Wall 200（-6.3%，弱）（OI 0.4k） ｜ Put Wall 200（-6.3%，弱）（OI 0.3k）

📆 12-31 Forward Structure
存量OI: C 9.5k / P 4.2k，今日变化ΔOI: C +0.5k / P +0.4k，平值价格ATM: C $22.30 / P $14.20 ｜ ATM IV 88.2%，净 delta 敞口 -8k shares
Top ΔOI: C 255 +301 ｜ P 250 +123
仓位参考: Max Pain 190 ｜ Call Wall 220（+3.0%，弱）（OI 0.7k） ｜ Put Wall 200（-6.3%，弱）（OI 0.3k）
量化解读： 存量 Call 重｜ATM IV 88.2%｜历史 Rank 89%（近端代理）｜IV/RV 0.64×（近似）｜净 delta 敞口 负 7,811 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime DOWN | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-04/BE_morning.json