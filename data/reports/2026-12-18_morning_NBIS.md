# 期权晨报 2026-12-18（快照 10:20 ET）

📊 市场环境

SPY $719.76 ｜ QQQ $669.43
VIX 19.45 ↓4.6%（5D -16.3%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 40.0（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-18 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-24 100P ΔOI +1,267（距现价 -3.3%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）

📌 周末待办（详情见今晚晚报）：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull
• 数据归档：明天（周六）10:30 自动运行，请保持电脑开机；若未自动运行，手动执行：D:\git\python\python.exe C:\Users\Kody\Documents\Codex\2026-08-17\xian\work\OPTION-ALERT\scripts\archive_eod.py


## NBIS---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
NBIS  昨收 102.34 → 今开 100.25（-2.0%） | 较昨收变动（含盘初走势） ｜ 今日高 106.78 ｜ 低 100.16

Options: P/C成交量 0.61 | OI比 0.52 | ATM IV 148.7% | Skew 2.2pp | Term 0.65 | ExpMove ±10.0%（近端） | Rank 88%
量化视角： IV 历史高位（Rank 88%，期权偏贵）｜期限结构倒挂（Term 0.65，近月 IV 高于远月）｜保护溢价中性（Skew 2.2pp）｜存量 Call 偏重（OI比 0.52）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.61×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.52×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-24（6D）±10.0% ｜ 12-31（13D）±14.4% ｜ 01-08（21D）±19.0% ｜ 01-15（28D）±20.6%
   ⇒ IV–VIX Spread: +129.2pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 20,366,207 | GEX Change vs 上次快照 2,819,347 | Flip: Primary Flip: 92.94（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 95%（带内） ｜ IV 有效性: VALID 472 / LOW 129 / INVALID 267
结构观察区: Primary Flip 92.94（全链重定价，覆盖 95%）
最近结构参考: Flip 93（现价高于该位 11.3%）
量化视角： 正 Gamma（2037万，无历史分位）｜正 Gamma 增强（+282万）｜现价位于 Flip 上方 11.29%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 96（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 93（全链重定价，覆盖 95%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 103.0C — Vol 6,040 | 最新价 $2.63 | OI 936→4589 (ΔOI +3653张) | ΔOI/Volume 60.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3653张（+390.3% vs前日OI），连续性待观察（方向未知）
12-24 100.0P — Vol 7,606 | 最新价 $4.66 | OI 469→1736 (ΔOI +1267张) | ΔOI/Volume 16.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1267张（+270.1% vs前日OI），连续性待观察（方向未知）
01-15 110.0C — Vol 3,398 | 最新价 $8.65 | OI 3852→4992 (ΔOI +1140张) | ΔOI/Volume 33.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1140张（+29.6% vs前日OI），连续性待观察（方向未知）
01-15 75.0P — Vol 2,646 | 最新价 $2.28 | OI 13371→14446 (ΔOI +1075张) | ΔOI/Volume 40.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1075张（+8.0% vs前日OI），连续性待观察（方向未知）
12-18 108.0C — Vol 2,441 | 最新价 $0.98 | OI 599→1573 (ΔOI +974张) | ΔOI/Volume 39.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增974张（+162.6% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 8,109 张（Put 2,342 / Call 5,767），跨 3 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $1M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 207.1k / P 108.0k，今日成交量: C 12.3k / P 7.5k，平值价格ATM: C $1.92 / P $1.43 ｜ ATM IV 148.7%，预期波动 ±3.2%，Max Pain 96
Top ΔOI: C 103 +3,653 ｜ C 100 -1,160 ｜ C 108 +974

📆 Forward Expiration Structure

12-24  C +2.9k / P +2.8k ｜ Activity HIGH ｜ 6D
12-31  C +1.7k / P +0.8k ｜ Activity MEDIUM △ ｜ 13D
01-08  C +1.8k / P -0.4k ｜ Activity HIGH ｜ 21D
01-15  C +1.3k / P +0.7k ｜ Activity HIGH ｜ 28D

📆 12-24 Forward Structure
存量OI: C 30.2k / P 17.0k，今日变化ΔOI: C +2.9k / P +2.8k，平值价格ATM: C $5.35 / P $5.00 ｜ ATM IV 92.1%，净 delta 敞口 -50k shares
Top ΔOI: P 100 +1,267 ｜ C 105 +535 ｜ C 106 +523
仓位参考: Max Pain 96 ｜ Call Wall 110（+6.4%）（OI 4.4k） ｜ Put Wall 100（-3.3%，弱）（OI 1.7k）
量化解读： 存量 Call 重｜ATM IV 92.1%｜历史 Rank 88%（近端代理）｜IV/RV 0.79×（近似）｜净 delta 敞口 负 50,352 股

12-31（MEDIUM △）Top ΔOI: 105C +257
12-31（MEDIUM △）仓位参考: Max Pain 96 ｜ Call Wall 105（+1.5%，弱）（OI 2.0k） ｜ Put Wall 100（-3.3%，弱）（OI 0.4k）

📆 01-08 Forward Structure
存量OI: C 7.1k / P 4.0k，今日变化ΔOI: C +1.8k / P -0.4k，平值价格ATM: C $10.00 / P $9.65 ｜ ATM IV 95.7%，净 delta 敞口 44k shares
Top ΔOI: C 150 +545 ｜ P 90 -380
仓位参考: Max Pain 95 ｜ Call Wall 105（+1.5%，弱）（OI 1.7k） ｜ Put Wall 95（-8.2%，弱）（OI 0.2k）
量化解读： 存量 Call 重｜ATM IV 95.7%｜历史 Rank 88%（近端代理）｜IV/RV 0.82×（近似）｜净 delta 敞口 正 43,970 股

📆 01-15 Forward Structure
存量OI: C 264.9k / P 240.5k，今日变化ΔOI: C +1.3k / P +0.7k，平值价格ATM: C $10.69 / P $10.60 ｜ ATM IV 96.7%，净 delta 敞口 -75k shares
Top ΔOI: C 90 -1,377 ｜ C 110 +1,140 ｜ P 75 +1,075
仓位参考: Max Pain 105 ｜ Call Wall 100（-3.3%，弱）（OI 8.7k） ｜ Put Wall 100（-3.3%，弱）（OI 9.2k）
量化解读： 存量两侧均衡｜ATM IV 96.7%｜历史 Rank 88%（近端代理）｜IV/RV 0.83×（近似）｜净 delta 敞口 负 75,186 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-18/NBIS_morning.json