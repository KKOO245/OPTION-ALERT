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
🔴 **Vol Regime 升档**: NORMAL → ELEVATED（vol_regime_v1）
   ⇒ 波动环境升档仅作环境标签，不判方向、不参与 Gate
🟡 **近现价集中开仓**: 12-11 105C ΔOI +2,362（距现价 +4.7%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）

📌 周末待办（详情见今晚晚报）：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull
• 数据归档：明天（周六）10:30 自动运行，请保持电脑开机；若未自动运行，手动执行：D:\git\python\python.exe C:\Users\Kody\Documents\Codex\2026-08-17\xian\work\OPTION-ALERT\scripts\archive_eod.py


## SNDK

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SNDK  昨收 101.12 → 今开 96.68（-4.4%） | 较昨收变动（含盘初走势） ｜ 今日高 102.79 ｜ 低 96.45

Options: P/C成交量 0.60 | OI比 0.59 | ATM IV 194.0% | Skew 22.2pp | Term 0.52 | ExpMove ±13.2%（近端） | Rank 98%
量化视角： IV 历史高位（Rank 98%，期权偏贵）｜期限结构倒挂（Term 0.52，近月 IV 高于远月）｜保护溢价显著（Skew 22.2pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.59）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.60×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.59×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-11（7D）±13.2% ｜ 12-18（14D）±17.3% ｜ 12-24（20D）±19.7% ｜ 12-31（27D）±23.9%
   ⇒ IV–VIX Spread: +172.8pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 33,863,118 | GEX Change vs 上次快照 -2,717,743 | Flip: Primary Flip: 90.45（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 96%（带内） ｜ IV 有效性: VALID 949 / LOW 641 / INVALID 884
结构观察区: Primary Flip 90.45（全链重定价，覆盖 96%）
Call Wall 110（弱结构｜现价低于该位 8.8%）
最近结构参考: Call Wall 110（现价低于该位 8.8%）
量化视角： 正 Gamma（3386万，无历史分位）｜正 Gamma 减弱（272万）｜现价位于 Flip 上方 10.93%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 92（MaxPain，仅结算参考）；上方 110（Call Wall，弱结构）。
• Gamma 区域：切换参考 90（全链重定价，覆盖 96%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-04 110.0C — Vol 18,721 | 最新价 $0.60 | OI 3999→11548 (ΔOI +7549张) | ΔOI/Volume 40.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7549张（+188.8% vs前日OI），连续性待观察（方向未知）
12-11 110.0C — Vol 28,948 | 最新价 $3.50 | OI 7571→14658 (ΔOI +7087张) | ΔOI/Volume 24.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7087张（+93.6% vs前日OI），连续性待观察（方向未知）
12-04 100.0P — Vol 19,368 | 最新价 $2.40 | OI 1738→7140 (ΔOI +5402张) | ΔOI/Volume 27.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5402张（+310.8% vs前日OI），连续性待观察（方向未知）
12-04 105.0C — Vol 19,524 | 最新价 $1.60 | OI 4991→8415 (ΔOI +3424张) | ΔOI/Volume 17.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3424张（+68.6% vs前日OI），连续性待观察（方向未知）
12-04 102.5C — Vol 15,937 | 最新价 $2.41 | OI 2836→5806 (ΔOI +2970张) | ΔOI/Volume 18.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2970张（+104.7% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 26,432 张（Put 5,402 / Call 21,030），跨 2 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $1M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 242.7k / P 144.0k，今日成交量: C 65.9k / P 39.8k，平值价格ATM: C $1.20 / P $3.25 ｜ ATM IV 194.0%，预期波动 ±4.4%，Max Pain 92
Top ΔOI: C 100 -8,772 ｜ C 110 +7,549 ｜ P 100 +5,402

📆 Forward Expiration Structure

12-11  C +11.0k / P +8.2k ｜ Activity HIGH ｜ 7D
12-18  C +5.2k / P +0.4k ｜ Activity HIGH ｜ 14D
12-24  C +2.2k / P +0.3k ｜ Activity MEDIUM △ ｜ 20D
12-31  C +1.2k / P +1.0k ｜ Activity MEDIUM △ ｜ 27D

📆 12-11 Forward Structure
存量OI: C 118.0k / P 69.0k，今日变化ΔOI: C +11.0k / P +8.2k，平值价格ATM: C $5.61 / P $7.60 ｜ ATM IV 119.2%，净 delta 敞口 -90k shares
Top ΔOI: C 110 +7,087 ｜ C 105 +2,362 ｜ C 90 -1,830
仓位参考: Max Pain 95 ｜ Call Wall 110（+9.6%）（OI 14.7k） ｜ Put Wall 100（-0.3%，弱）（OI 2.4k）
量化解读： 存量 Call 重｜ATM IV 119.2%｜历史 Rank 98%（近端代理）｜IV/RV 0.15×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 89,774 股

📆 12-18 Forward Structure
存量OI: C 602.1k / P 502.9k，今日变化ΔOI: C +5.2k / P +0.4k，平值价格ATM: C $8.29 / P $9.10 ｜ ATM IV 114.3%，净 delta 敞口 184k shares
Top ΔOI: C 110 -2,935 ｜ C 100 +1,825
仓位参考: Max Pain 102 ｜ Call Wall 100（-0.3%，弱）（OI 12.7k） ｜ Put Wall 100（-0.3%，弱）（OI 8.8k）
量化解读： 存量 Call 重｜ATM IV 114.3%｜历史 Rank 98%（近端代理）｜IV/RV 0.14×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 183,911 股

12-24（MEDIUM △）Top ΔOI: 140C +880
12-24（MEDIUM △）仓位参考: Max Pain 103 ｜ Put Wall 100（-0.3%，弱）（OI 0.6k）

12-31（MEDIUM △）Top ΔOI: 90P +761 ｜ 135C +516
12-31（MEDIUM △）仓位参考: Max Pain 95

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-04/SNDK_morning.json