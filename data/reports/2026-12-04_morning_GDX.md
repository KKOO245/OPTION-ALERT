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
🟡 **近现价集中开仓**: 12-11 84C ΔOI +5,011（距现价 +2.9%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-07 88C ΔOI +902 占该期限总 OI 13.8%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）

📌 周末待办（详情见今晚晚报）：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull
• 数据归档：明天（周六）10:30 自动运行，请保持电脑开机；若未自动运行，手动执行：D:\git\python\python.exe C:\Users\Kody\Documents\Codex\2026-08-17\xian\work\OPTION-ALERT\scripts\archive_eod.py


## GDX

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
GDX  昨收 81.07 → 今开 81.54（+0.6%） | 较昨收变动（含盘初走势） ｜ 今日高 82.80 ｜ 低 81.50

Options: P/C成交量 0.55 | OI比 0.44 | ATM IV 73.0% | Skew -2.9pp | Term 0.61 | ExpMove ±2.8%（近端） | Rank 98%
量化视角： IV 历史高位（Rank 98%，期权偏贵）｜期限结构倒挂（Term 0.61，近月 IV 高于远月）｜Put 保护异常便宜（Skew -2.9pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.44）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.55×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.44×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-07（3D）±2.8% ｜ 12-09（5D）±4.6% ｜ 12-11（7D）±5.7% ｜ 12-14（10D）±6.4%
   ⇒ IV–VIX Spread: +51.8pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 39,321,358 | GEX Change vs 上次快照 -898,805 | Flip: Primary Flip: 78.28（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 97%（带内） ｜ IV 有效性: VALID 594 / LOW 197 / INVALID 441
结构观察区: Primary Flip 78.28（全链重定价，覆盖 97%）
最近结构参考: Flip 78（现价高于该位 4.3%）
量化视角： 正 Gamma（3932万，无历史分位）｜正 Gamma 减弱（90万）｜现价位于 Flip 上方 4.31%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 76（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 78（全链重定价，覆盖 97%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 84.0C — Vol 5,049 | 最新价 $1.32 | OI 131→5142 (ΔOI +5011张) | ΔOI/Volume 99.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5011张（+3825.2% vs前日OI），连续性待观察（方向未知）
12-11 87.0C — Vol 5,060 | 最新价 $0.70 | OI 816→5710 (ΔOI +4894张) | ΔOI/Volume 96.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4894张（+599.8% vs前日OI），连续性待观察（方向未知）
12-18 87.0C — Vol 3,160 | 最新价 $1.15 | OI 2633→5694 (ΔOI +3061张) | ΔOI/Volume 96.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3061张（+116.3% vs前日OI），连续性待观察（方向未知）
12-18 84.0C — Vol 10,873 | 最新价 $1.95 | OI 9278→11638 (ΔOI +2360张) | ΔOI/Volume 21.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2360张（+25.4% vs前日OI），连续性待观察（方向未知）
12-04 81.0C — Vol 3,034 | 最新价 $1.04 | OI 650→2992 (ΔOI +2342张) | ΔOI/Volume 77.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2342张（+360.3% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 17,668 张（Put 0 / Call 17,668），跨 3 个期限——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 86.1k / P 38.2k，今日成交量: C 2.7k / P 1.5k，平值价格ATM: C $0.78 / P $0.54 ｜ ATM IV 73.0%，预期波动 ±1.6%，Max Pain 76
Top ΔOI: C 81 +2,342 ｜ C 83 +1,834 ｜ P 80 +1,778

📆 Forward Expiration Structure

12-07  C +1.5k / P +94 ｜ Activity HIGH ｜ 3D
12-09  C +64 / P +53 ｜ Activity MEDIUM △ ｜ 5D
12-11  C +11.1k / P +2.3k ｜ Activity HIGH ｜ 7D
12-14  C +53 / P +95 ｜ Activity MEDIUM △ ｜ 10D

📆 12-07 Forward Structure
存量OI: C 4.6k / P 2.0k，今日变化ΔOI: C +1.5k / P +94，平值价格ATM: C $1.13 / P $1.12 ｜ ATM IV 34.8%，净 delta 敞口 6k shares
Top ΔOI: C 88 +902 ｜ C 85 +255 ｜ C 87 +255
仓位参考: Max Pain 77 ｜ Call Wall 81（-0.8%，弱）（OI 0.8k） ｜ Put Wall 78（-4.5%，弱）（OI 0.5k）
量化解读： 存量 Call 重｜ATM IV 34.8%｜历史 Rank 98%（近端代理）｜IV/RV 0.65×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 6,402 股

12-09（MEDIUM △）Top ΔOI: 84C +51 ｜ 79C -50
12-09（MEDIUM △）仓位参考: Max Pain 79 ｜ Call Wall 82（+0.4%，弱）（OI 0.2k） ｜ Put Wall 78（-4.5%）（OI 0.6k）

📆 12-11 Forward Structure
存量OI: C 29.8k / P 30.4k，今日变化ΔOI: C +11.1k / P +2.3k，平值价格ATM: C $2.32 / P $2.32 ｜ ATM IV 46.4%，净 delta 敞口 247k shares
Top ΔOI: C 84 +5,011 ｜ C 87 +4,894
仓位参考: Max Pain 80 ｜ Call Wall 84（+2.9%，弱）（OI 5.1k） ｜ Put Wall 77（-5.7%，弱）（OI 3.5k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 46.4%｜历史 Rank 98%（近端代理）｜IV/RV 0.86×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 247,154 股

12-14（MEDIUM △）Top ΔOI: 80P +52 ｜ 88P +30
12-14（MEDIUM △）仓位参考: Max Pain 79 ｜ Call Wall 78（-4.5%）（OI 93） ｜ Put Wall 77（-5.7%）（OI 0.2k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-04/GDX_morning.json