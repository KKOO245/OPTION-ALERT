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

📌 周末待办（详情见今晚晚报）：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull
• 数据归档：明天（周六）10:30 自动运行，请保持电脑开机；若未自动运行，手动执行：D:\git\python\python.exe C:\Users\Kody\Documents\Codex\2026-08-17\xian\work\OPTION-ALERT\scripts\archive_eod.py


## PLTR

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
PLTR  昨收 181.77 → 今开 179.83（-1.1%） | 较昨收变动（含盘初走势） ｜ 今日高 184.40 ｜ 低 177.14

Options: P/C成交量 0.80 | OI比 0.72 | ATM IV 82.3% | Skew 5.3pp | Term 0.61 | ExpMove ±6.1%（近端） | Rank 88%
量化视角： IV 历史高位（Rank 88%，期权偏贵）｜期限结构倒挂（Term 0.61，近月 IV 高于远月）｜保护溢价中性（Skew 5.3pp）｜存量 Call 偏重（OI比 0.72）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.80×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.72×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-11（7D）±6.1% ｜ 12-18（14D）±8.8% ｜ 12-24（20D）±9.5% ｜ 12-31（27D）±11.3%
   ⇒ IV–VIX Spread: +61.1pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 68,577,044 | GEX Change vs 上次快照 -4,645,154 | Flip: Primary Flip: 162.89（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 97%（带内） ｜ IV 有效性: VALID 444 / LOW 195 / INVALID 275
结构观察区: Primary Flip 162.89（全链重定价，覆盖 97%）
Call Wall 190（弱结构｜现价低于该位 5.3%）
最近结构参考: Call Wall 190（现价低于该位 5.3%）
量化视角： 正 Gamma（6858万，无历史分位）｜正 Gamma 减弱（465万）｜现价位于 Flip 上方 10.44%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 170（MaxPain，仅结算参考）；上方 190（Call Wall，弱结构）。
• Gamma 区域：切换参考 163（全链重定价，覆盖 97%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 190.0C — Vol 7,073 | 最新价 $2.36 | OI 5792→10944 (ΔOI +5152张) | ΔOI/Volume 72.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5152张（+89.0% vs前日OI），连续性待观察（方向未知）
12-11 195.0C — Vol 6,214 | 最新价 $1.23 | OI 4059→8940 (ΔOI +4881张) | ΔOI/Volume 78.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4881张（+120.2% vs前日OI），连续性待观察（方向未知）
12-18 100.0P — Vol 2,646 | 最新价 $0.04 | OI 12043→14656 (ΔOI +2613张) | ΔOI/Volume 98.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2613张（+21.7% vs前日OI），连续性待观察（方向未知）
12-11 105.0P — Vol 1,708 | 最新价 $0.03 | OI 80→1781 (ΔOI +1701张) | ΔOI/Volume 99.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1701张（+2126.2% vs前日OI），连续性待观察（方向未知）
12-04 197.5C — Vol 1,473 | 最新价 $0.03 | OI 0→1145 (ΔOI +1145张) | ΔOI/Volume 77.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1145张（前日OI缺失），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 15,492 张（Put 4,314 / Call 11,178），跨 3 个期限｜远端彩票/名义（2 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 118.0k / P 85.1k，今日成交量: C 16.3k / P 13.0k，平值价格ATM: C $1.21 / P $2.05 ｜ ATM IV 82.3%，预期波动 ±1.8%，Max Pain 170
Top ΔOI: P 155 -1,421 ｜ C 197 +1,145 ｜ C 177 -1,088

📆 Forward Expiration Structure

12-11  C +13.3k / P +7.2k ｜ Activity HIGH ｜ 7D
12-18  C +0.8k / P +2.6k ｜ Activity HIGH ｜ 14D
12-24  C +0.2k / P +0.2k ｜ Activity LOW ｜ 20D
12-31  C +0.4k / P +0.5k ｜ Activity MEDIUM △ ｜ 27D

📆 12-11 Forward Structure
存量OI: C 48.3k / P 37.1k，今日变化ΔOI: C +13.3k / P +7.2k，平值价格ATM: C $5.22 / P $5.80 ｜ ATM IV 55.1%，净 delta 敞口 137k shares
Top ΔOI: C 190 +5,152 ｜ C 195 +4,881
仓位参考: Max Pain 172 ｜ Call Wall 190（+5.6%，弱）（OI 10.9k） ｜ Put Wall 170（-5.5%，弱）（OI 4.1k）
量化解读： 存量 Call 重｜ATM IV 55.1%｜历史 Rank 88%（近端代理）｜IV/RV 0.90×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 137,264 股

📆 12-18 Forward Structure
存量OI: C 272.7k / P 269.1k，今日变化ΔOI: C +0.8k / P +2.6k，平值价格ATM: C $8.40 / P $7.53 ｜ ATM IV 54.1%，净 delta 敞口 -1k shares
Top ΔOI: C 187 +428
仓位参考: Max Pain 140 ｜ Call Wall 185（+2.8%，弱）（OI 16.8k） ｜ Put Wall 170（-5.5%，弱）（OI 6.2k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 54.1%｜历史 Rank 88%（近端代理）｜IV/RV 0.88×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 1,251 股

12-24（Activity LOW）仓位参考: Max Pain 165 ｜ Call Wall 190（+5.6%，弱）（OI 1.4k） ｜ Put Wall 165（-8.3%，弱）（OI 0.4k）

12-31（MEDIUM △）Top ΔOI: 170P +112
12-31（MEDIUM △）仓位参考: Max Pain 170 ｜ Call Wall 180（+0.1%，弱）（OI 1.2k） ｜ Put Wall 170（-5.5%，弱）（OI 1.2k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime DOWN | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-04/PLTR_morning.json