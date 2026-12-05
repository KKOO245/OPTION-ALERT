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
🟡 **近现价集中开仓**: 12-18 100C ΔOI +891（距现价 -0.7%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）

📌 周末待办（详情见今晚晚报）：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull
• 数据归档：明天（周六）10:30 自动运行，请保持电脑开机；若未自动运行，手动执行：D:\git\python\python.exe C:\Users\Kody\Documents\Codex\2026-08-17\xian\work\OPTION-ALERT\scripts\archive_eod.py


## NBIS

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
NBIS  昨收 114.85 → 今开 106.81（-7.0%） | 较昨收变动（含盘初走势） ｜ 今日高 107.30 ｜ 低 99.67

Options: P/C成交量 1.23 | OI比 0.74 | ATM IV 186.9% | Skew 16.0pp | Term 0.59 | ExpMove ±13.8%（近端） | Rank 98%
量化视角： IV 历史高位（Rank 98%，期权偏贵）｜期限结构倒挂（Term 0.59，近月 IV 高于远月）｜保护溢价显著（Skew 16.0pp，Put 明显贵于 Call）｜⚠️ 重点观察：存量 Call 重（OI比 0.74）+ 当日成交偏 Put（P/C量 1.23）——结构背离，买/卖方向不可观测——观察点，非方向信号
   ⇒ Put/Call Volume: 1.23×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 0.74×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-11（7D）±13.8% ｜ 12-18（14D）±18.9% ｜ 12-24（20D）±21.0% ｜ 12-31（27D）±23.1%
   ⇒ IV–VIX Spread: +165.7pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) 5,747,044 | GEX Change vs 上次快照 -12,263,368 | Flip: Primary Flip: 95.83（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 95%（带内） ｜ IV 有效性: VALID 499 / LOW 125 / INVALID 234
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 95.83（全链重定价，覆盖 95%）
最近结构参考: Flip 96（现价高于该位 5.1%）
量化视角： 正 Gamma（575万，无历史分位）｜正 Gamma 减弱（1226万）｜现价位于 Flip 上方 5.07%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 100（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 96（全链重定价，覆盖 95%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-04 100.0P — Vol 8,062 | 最新价 $0.12 | OI 2259→3899 (ΔOI +1640张) | ΔOI/Volume 20.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1640张（+72.6% vs前日OI），连续性待观察（方向未知）
12-04 110.0P — Vol 6,129 | 最新价 $1.47 | OI 274→1629 (ΔOI +1355张) | ΔOI/Volume 22.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1355张（+494.5% vs前日OI），连续性待观察（方向未知）
12-04 95.0P — Vol 3,161 | 最新价 $0.05 | OI 2929→4273 (ΔOI +1344张) | ΔOI/Volume 42.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1344张（+45.9% vs前日OI），连续性待观察（方向未知）
12-04 105.0P — Vol 5,590 | 最新价 $0.47 | OI 1198→2385 (ΔOI +1187张) | ΔOI/Volume 21.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1187张（+99.1% vs前日OI），连续性待观察（方向未知）
12-04 115.0C — Vol 10,874 | 最新价 $3.40 | OI 4112→5258 (ΔOI +1146张) | ΔOI/Volume 10.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1146张（+27.9% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 6,672 张（Put 5,526 / Call 1,146），跨 1 个期限｜近端保护（2 档，距现价 ≤5%，权利金合计约 $0M，买/卖方向不可观测）｜彩票/名义 1 档（价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 75.9k / P 56.4k，今日成交量: C 17.8k / P 21.9k，平值价格ATM: C $1.69 / P $2.44 ｜ ATM IV 186.9%，预期波动 ±4.1%，Max Pain 100
Top ΔOI: P 100 +1,640 ｜ C 100 -1,566 ｜ P 110 +1,355

📆 Forward Expiration Structure

12-11  C +2.8k / P +3.3k ｜ Activity HIGH ｜ 7D
12-18  C +2.5k / P +2.2k ｜ Activity HIGH ｜ 14D
12-24  C +0.5k / P +0.2k ｜ Activity MEDIUM △ ｜ 20D
12-31  C +1.6k / P +0.2k ｜ Activity MEDIUM △ ｜ 27D

📆 12-11 Forward Structure
存量OI: C 26.7k / P 25.3k，今日变化ΔOI: C +2.8k / P +3.3k，平值价格ATM: C $6.68 / P $7.25 ｜ ATM IV 122.3%，净 delta 敞口 -186k shares
Top ΔOI: C 115 -1,253
仓位参考: Max Pain 105 ｜ Call Wall 110（+9.3%，弱）（OI 1.5k） ｜ Put Wall 100（-0.7%，弱）（OI 2.0k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 122.3%｜历史 Rank 98%（近端代理）｜IV/RV 0.78×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 185,986 股

📆 12-18 Forward Structure
存量OI: C 163.1k / P 120.3k，今日变化ΔOI: C +2.5k / P +2.2k，平值价格ATM: C $10.00 / P $8.98 ｜ ATM IV 119.9%，净 delta 敞口 71k shares
Top ΔOI: C 100 +891 ｜ P 70 +867 ｜ C 125 +854
仓位参考: Max Pain 125 ｜ Call Wall 100（-0.7%，弱）（OI 4.9k） ｜ Put Wall 100（-0.7%，弱）（OI 3.7k）
量化解读： 存量 Call 重｜ATM IV 119.9%｜历史 Rank 98%（近端代理）｜IV/RV 0.76×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 71,241 股

12-24（MEDIUM △）Top ΔOI: 120C +170 ｜ 105P +159
12-24（MEDIUM △）仓位参考: Max Pain 110 ｜ Call Wall 110（+9.3%，弱）（OI 0.6k） ｜ Put Wall 100（-0.7%，弱）（OI 0.5k）

12-31（MEDIUM △）Top ΔOI: 145C +296
12-31（MEDIUM △）仓位参考: Max Pain 105 ｜ Call Wall 110（+9.3%，弱）（OI 1.0k） ｜ Put Wall 100（-0.7%，弱）（OI 0.3k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime DOWN | Location above_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-04/NBIS_morning.json