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
🟡 **近现价集中开仓**: 12-07 40P ΔOI +637（距现价 -1.8%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）

📌 周末待办（详情见今晚晚报）：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull
• 数据归档：明天（周六）10:30 自动运行，请保持电脑开机；若未自动运行，手动执行：D:\git\python\python.exe C:\Users\Kody\Documents\Codex\2026-08-17\xian\work\OPTION-ALERT\scripts\archive_eod.py


## SLV

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SLV  昨收 41.53 → 今开 40.82（-1.7%） | 较昨收变动（含盘初走势） ｜ 今日高 41.13 ｜ 低 40.68

Options: P/C成交量 0.40 | OI比 0.30 | ATM IV 58.9% | Skew -1.2pp | Term 1.06 | ExpMove ±2.9%（近端） | Rank 89%
量化视角： IV 历史高位（Rank 89%，期权偏贵）｜期限结构正常（Term 1.06）｜Put 保护异常便宜（Skew -1.2pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.30）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.40×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.30×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-07（3D）±2.9% ｜ 12-09（5D）±4.4% ｜ 12-11（7D）±5.9% ｜ 12-14（10D）±6.7%
   ⇒ IV–VIX Spread: +37.7pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 63,797,032 | GEX Change vs 上次快照 -6,068,232 | Flip: Primary Flip: 38.48（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 93%（带内） ｜ IV 有效性: VALID 783 / LOW 259 / INVALID 714
结构观察区: Primary Flip 38.48（全链重定价，覆盖 93%）
最近结构参考: Flip 38（现价高于该位 5.9%）
量化视角： 正 Gamma（6380万，无历史分位）｜正 Gamma 减弱（607万）｜现价位于 Flip 上方 5.87%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 40（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 38（全链重定价，覆盖 93%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-04 43.0C — Vol 12,168 | 最新价 $0.14 | OI 4756→9544 (ΔOI +4788张) | ΔOI/Volume 39.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4788张（+100.7% vs前日OI），连续性待观察（方向未知）
12-18 57.0C — Vol 4,645 | 最新价 $0.05 | OI 12642→17240 (ΔOI +4598张) | ΔOI/Volume 99.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4598张（+36.4% vs前日OI），连续性待观察（方向未知）
12-18 42.5C — Vol 3,662 | 最新价 $1.36 | OI 906→3874 (ΔOI +2968张) | ΔOI/Volume 81.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2968张（+327.6% vs前日OI），连续性待观察（方向未知）
12-04 42.5C — Vol 13,081 | 最新价 $0.22 | OI 3206→5877 (ΔOI +2671张) | ΔOI/Volume 20.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2671张（+83.3% vs前日OI），连续性待观察（方向未知）
12-31 42.0C — Vol 2,288 | 最新价 $1.97 | OI 1276→3109 (ΔOI +1833张) | ΔOI/Volume 80.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1833张（+143.7% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 16,858 张（Put 0 / Call 16,858），跨 3 个期限——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 148.1k / P 44.8k，今日成交量: C 14.3k / P 5.7k，平值价格ATM: C $0.40 / P $0.16 ｜ ATM IV 58.9%，预期波动 ±1.4%，Max Pain 40
Top ΔOI: C 43 +4,788 ｜ C 42 +2,671 ｜ C 41 -2,156

📆 Forward Expiration Structure

12-07  C +2.5k / P +1.7k ｜ Activity HIGH ｜ 3D
12-09  C +2.7k / P +1.1k ｜ Activity HIGH ｜ 5D
12-11  C +1.3k / P +4.7k ｜ Activity HIGH ｜ 7D
12-14  C +1.0k / P +0.9k ｜ Activity HIGH ｜ 10D

📆 12-07 Forward Structure
存量OI: C 13.8k / P 9.5k，今日变化ΔOI: C +2.5k / P +1.7k，平值价格ATM: C $0.72 / P $0.45 ｜ ATM IV 38.1%，净 delta 敞口 -70k shares
Top ΔOI: C 43 +952 ｜ P 40 +637 ｜ C 43 +624
仓位参考: Max Pain 38 ｜ Call Wall 42（+3.1%，弱）（OI 2.1k） ｜ Put Wall 40（-1.8%，弱）（OI 0.8k）
量化解读： 存量 Call 重｜ATM IV 38.1%｜历史 Rank 89%（近端代理）｜IV/RV 0.71×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 70,323 股

📆 12-09 Forward Structure
存量OI: C 8.4k / P 6.0k，今日变化ΔOI: C +2.7k / P +1.1k，平值价格ATM: C $1.03 / P $0.77 ｜ ATM IV 48.8%，净 delta 敞口 -1k shares
Top ΔOI: C 44 +536 ｜ C 43 +525
仓位参考: Max Pain 39 ｜ Call Wall 43.5（+6.8%，弱）（OI 0.8k） ｜ Put Wall 39（-4.3%，弱）（OI 0.6k）
量化解读： 存量 Call 重｜ATM IV 48.8%｜历史 Rank 89%（近端代理）｜IV/RV 0.91×（近似）｜净 delta 敞口 负 1,070 股

📆 12-11 Forward Structure
存量OI: C 84.8k / P 41.7k，今日变化ΔOI: C +1.3k / P +4.7k，平值价格ATM: C $1.35 / P $1.06 ｜ ATM IV 53.3%，净 delta 敞口 -342k shares
Top ΔOI: C 40 -2,804 ｜ C 42 -2,482
仓位参考: Max Pain 40 ｜ Call Wall 42（+3.1%，弱）（OI 6.4k） ｜ Put Wall 40（-1.8%）（OI 10.8k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 53.3%｜历史 Rank 89%（近端代理）｜IV/RV 0.99×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 341,981 股

📆 12-14 Forward Structure
存量OI: C 3.3k / P 3.7k，今日变化ΔOI: C +1.0k / P +0.9k，平值价格ATM: C $1.63 / P $1.09 ｜ ATM IV 49.0%，净 delta 敞口 5k shares
Top ΔOI: C 43 +266 ｜ P 40 +236 ｜ C 42 +186
仓位参考: Max Pain 40 ｜ Call Wall 42（+3.1%，弱）（OI 0.4k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 49.0%｜历史 Rank 89%（近端代理）｜IV/RV 0.91×（近似）｜净 delta 敞口 正 5,061 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 3 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-04/SLV_morning.json