# 期权晨报 2026-12-18（快照 10:20 ET）

📊 市场环境

SPY $719.76 ｜ QQQ $669.48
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
🟡 **近现价集中开仓**: 12-24 200C ΔOI +11,368（距现价 -2.1%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-24 200C ΔOI +11,368 占该期限总 OI 12.6%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）

📌 周末待办（详情见今晚晚报）：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull
• 数据归档：明天（周六）10:30 自动运行，请保持电脑开机；若未自动运行，手动执行：D:\git\python\python.exe C:\Users\Kody\Documents\Codex\2026-08-17\xian\work\OPTION-ALERT\scripts\archive_eod.py


## PLTR---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
PLTR  昨收 194.80 → 今开 195.77（+0.5%） | 较昨收变动（含盘初走势） ｜ 今日高 205.24 ｜ 低 194.15

Options: P/C成交量 0.35 | OI比 0.99 | ATM IV 75.9% | Skew 3.6pp | Term 0.63 | ExpMove ±4.8%（近端） | Rank 83%
量化视角： IV 历史高位（Rank 83%，期权偏贵）｜期限结构倒挂（Term 0.63，近月 IV 高于远月）｜保护溢价中性（Skew 3.6pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.35×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.99×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-24（6D）±4.8% ｜ 12-31（13D）±6.8% ｜ 01-08（21D）±8.8% ｜ 01-15（28D）±10.7%
   ⇒ IV–VIX Spread: +56.4pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 109,616,937 | GEX Change vs 上次快照 -7,854,289 | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 96%（带内） ｜ IV 有效性: VALID 399 / LOW 151 / INVALID 204
结构观察区: NO_CROSS
Call Wall 200（现价高于该位 2.1%）
最近结构参考: Call Wall 200（现价高于该位 2.1%）
量化视角： 正 Gamma（1.10亿，无历史分位）｜正 Gamma 减弱（785万）｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 150（MaxPain，仅结算参考） / 200（Call Wall）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-24 200.0C — Vol 16,748 | 最新价 $2.95 | OI 4026→15394 (ΔOI +11368张) | ΔOI/Volume 67.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增11368张（+282.4% vs前日OI），连续性待观察（方向未知）
12-24 205.0C — Vol 13,070 | 最新价 $1.51 | OI 1513→11560 (ΔOI +10047张) | ΔOI/Volume 76.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增10047张（+664.0% vs前日OI），连续性待观察（方向未知）
01-15 20.0P — Vol 3,865 | 最新价 $0.01 | OI 12581→16440 (ΔOI +3859张) | ΔOI/Volume 99.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3859张（+30.7% vs前日OI），连续性待观察（方向未知）
12-18 170.0P — Vol 5,032 | 最新价 $0.03 | OI 10072→13207 (ΔOI +3135张) | ΔOI/Volume 62.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3135张（+31.1% vs前日OI），连续性待观察（方向未知）
01-15 105.0P — Vol 3,150 | 最新价 $0.08 | OI 16377→19251 (ΔOI +2874张) | ΔOI/Volume 91.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2874张（+17.6% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 31,283 张（Put 9,868 / Call 21,415），跨 3 个期限｜远端彩票/名义（3 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 312.1k / P 309.1k，今日成交量: C 68.3k / P 23.8k，平值价格ATM: C $1.25 / P $2.17 ｜ ATM IV 75.9%，预期波动 ±1.7%，Max Pain 150
Top ΔOI: C 185 -4,135 ｜ C 190 -3,496 ｜ P 170 +3,135

📆 Forward Expiration Structure

12-24  C +27.0k / P +6.5k ｜ Activity HIGH ｜ 6D
12-31  C +3.1k / P +1.3k ｜ Activity HIGH ｜ 13D
01-08  C +2.2k / P +99 ｜ Activity HIGH ｜ 21D
01-15  C +0.4k / P +8.2k ｜ Activity HIGH ｜ 28D

📆 12-24 Forward Structure
存量OI: C 62.4k / P 27.5k，今日变化ΔOI: C +27.0k / P +6.5k，平值价格ATM: C $4.63 / P $5.20 ｜ ATM IV 47.1%，净 delta 敞口 1.5M shares
Top ΔOI: C 200 +11,368 ｜ C 205 +10,047 ｜ P 180 +2,355
仓位参考: Max Pain 180 ｜ Call Wall 200（-2.1%，弱）（OI 15.4k） ｜ Put Wall 187.5（-8.2%，弱）（OI 1.4k）
量化解读： 存量 Call 重｜ATM IV 47.1%｜历史 Rank 83%（近端代理）｜IV/RV 0.92×（近似）｜净 delta 敞口 正 1,490,144 股

📆 12-31 Forward Structure
存量OI: C 22.2k / P 13.8k，今日变化ΔOI: C +3.1k / P +1.3k，平值价格ATM: C $6.70 / P $7.26 ｜ ATM IV 45.2%，净 delta 敞口 120k shares
Top ΔOI: C 205 +728 ｜ C 200 +582 ｜ C 210 +472
仓位参考: Max Pain 175 ｜ Call Wall 200（-2.1%，弱）（OI 3.3k） ｜ Put Wall 185（-9.4%，弱）（OI 0.6k）
量化解读： 存量 Call 重｜ATM IV 45.2%｜历史 Rank 83%（近端代理）｜IV/RV 0.88×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 120,158 股

📆 01-08 Forward Structure
存量OI: C 13.6k / P 4.6k，今日变化ΔOI: C +2.2k / P +99，平值价格ATM: C $8.82 / P $9.09 ｜ ATM IV 45.3%，净 delta 敞口 109k shares
Top ΔOI: C 195 +548 ｜ C 215 +374 ｜ C 220 +352
仓位参考: Max Pain 175 ｜ Call Wall 200（-2.1%，弱）（OI 1.3k） ｜ Put Wall 185（-9.4%，弱）（OI 0.2k）
量化解读： 存量 Call 重｜ATM IV 45.3%｜历史 Rank 83%（近端代理）｜IV/RV 0.89×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 109,417 股

📆 01-15 Forward Structure
存量OI: C 348.1k / P 415.5k，今日变化ΔOI: C +0.4k / P +8.2k，平值价格ATM: C $13.43 / P $8.45 ｜ ATM IV 48.1%，净 delta 敞口 -72k shares
仓位参考: Max Pain 135 ｜ Call Wall 200（-2.1%，弱）（OI 26.7k）
量化解读： 存量 Put 重｜ATM IV 48.1%｜历史 Rank 83%（近端代理）｜IV/RV 0.94×（近似）｜净 delta 敞口 负 72,268 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location ? | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-18/PLTR_morning.json