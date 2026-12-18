# 期权晨报 2026-12-18（快照 10:20 ET）

📊 市场环境

SPY $727.25 ｜ QQQ $677.90
VIX 19.45 ↓4.6%（5D -16.3%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 40.4（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-18 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-21 150P ΔOI +1,237（距现价 +0.4%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-28 175C ΔOI +1,383 占该期限总 OI 14.3%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）

📌 周末待办（详情见今晚晚报）：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull
• 数据归档：明天（周六）10:30 自动运行，请保持电脑开机；若未自动运行，手动执行：D:\git\python\python.exe C:\Users\Kody\Documents\Codex\2026-08-17\xian\work\OPTION-ALERT\scripts\archive_eod.py


## SPCX---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SPCX  昨收 152.41 → 今开 151.46（-0.6%） | 较昨收变动（含盘初走势） ｜ 今日高 153.30 ｜ 低 148.49

Options: P/C成交量 0.64 | OI比 1.00 | ATM IV 94.2% | Skew 4.6pp | Term 0.62 | ExpMove ±3.2%（近端） | Rank 94%
量化视角： IV 历史高位（Rank 94%，期权偏贵）｜期限结构倒挂（Term 0.62，近月 IV 高于远月）｜保护溢价中性（Skew 4.6pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.64×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 1.00×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-21（3D）±3.2% ｜ 12-23（5D）±4.6% ｜ 12-24（6D）±0.0% ｜ 12-28（10D）±5.2%
   ⇒ IV–VIX Spread: +74.8pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 132,888,050 | GEX Change vs 上次快照 -86,961,018 | Flip: Primary Flip: 143.14（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 98%（带内） ｜ IV 有效性: VALID 710 / LOW 229 / INVALID 1459
结构观察区: Primary Flip 143.14（全链重定价，覆盖 98%）
Put Wall 140（弱结构｜现价高于该位 6.7%） | Call Wall 155（弱结构｜现价低于该位 3.6%）
最近结构参考: Call Wall 155（现价低于该位 3.6%）
量化视角： 正 Gamma（1.33亿，无历史分位）｜正 Gamma 减弱（8696万）｜现价位于 Flip 上方 4.36%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 140（Put Wall，弱结构） / 145（MaxPain，仅结算参考）；上方 155（Call Wall，弱结构）。
• Gamma 区域：切换参考 143（全链重定价，覆盖 98%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 148.0P — Vol 54,606 | 最新价 $0.67 | OI 2999→45499 (ΔOI +42500张) | ΔOI/Volume 77.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增42500张（+1417.1% vs前日OI），连续性待观察（方向未知）
01-15 175.0C — Vol 26,134 | 最新价 $1.45 | OI 16026→35810 (ΔOI +19784张) | ΔOI/Volume 75.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增19784张（+123.5% vs前日OI），连续性待观察（方向未知）
01-15 85.0P — Vol 11,815 | 最新价 $0.07 | OI 5621→16224 (ΔOI +10603张) | ΔOI/Volume 89.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增10603张（+188.6% vs前日OI），连续性待观察（方向未知）
12-18 160.0C — Vol 37,596 | 最新价 $0.21 | OI 58342→66055 (ΔOI +7713张) | ΔOI/Volume 20.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7713张（+13.2% vs前日OI），连续性待观察（方向未知）
01-15 165.0C — Vol 9,137 | 最新价 $3.31 | OI 19151→25304 (ΔOI +6153张) | ΔOI/Volume 67.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6153张（+32.1% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 86,753 张（Put 53,103 / Call 33,650），跨 2 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 730.7k / P 728.9k，今日成交量: C 86.6k / P 55.1k，平值价格ATM: C $0.60 / P $0.40 ｜ ATM IV 94.2%，预期波动 ±0.7%，Max Pain 145
Top ΔOI: P 148 +42,500 ｜ C 160 +7,713 ｜ C 152 +4,295

📆 Forward Expiration Structure

12-21  C +4.7k / P +7.0k ｜ Activity HIGH ｜ 3D
12-23  C +2.2k / P +1.6k ｜ Activity HIGH ｜ 5D
12-24  C +4.8k / P +6.2k ｜ Activity HIGH ｜ 6D
12-28  C +2.5k / P +0.3k ｜ Activity HIGH ｜ 10D

📆 12-21 Forward Structure
存量OI: C 49.4k / P 18.1k，今日变化ΔOI: C +4.7k / P +7.0k，平值价格ATM: C $2.75 / P $2.00 ｜ ATM IV 42.9%，净 delta 敞口 -61k shares
Top ΔOI: C 157 +2,215 ｜ P 150 +1,237
仓位参考: Max Pain 140 ｜ Call Wall 155（+3.8%）（OI 21.2k） ｜ Put Wall 150（+0.4%，弱）（OI 1.5k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 42.9%｜历史 Rank 94%（近端代理）｜IV/RV 1.13×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 61,149 股

📆 12-23 Forward Structure
存量OI: C 8.8k / P 14.3k，今日变化ΔOI: C +2.2k / P +1.6k，平值价格ATM: C $3.65 / P $3.20 ｜ ATM IV 46.4%，净 delta 敞口 31k shares
Top ΔOI: C 152 +527 ｜ P 138 +367 ｜ C 155 +366
仓位参考: Max Pain 148 ｜ Call Wall 155（+3.8%，弱）（OI 1.4k） ｜ Put Wall 145（-2.9%）（OI 4.9k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 46.4%｜历史 Rank 94%（近端代理）｜IV/RV 1.22×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 31,246 股

📆 12-24 Forward Structure
存量OI: C 85.0k / P 52.0k，今日变化ΔOI: C +4.8k / P +6.2k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 54.7%，净 delta 敞口 -155k shares
Top ΔOI: P 145 +1,802 ｜ P 152 +1,526 ｜ C 160 +1,380
仓位参考: Max Pain 140 ｜ Call Wall 160（+7.1%，弱）（OI 13.3k） ｜ Put Wall 140（-6.3%）（OI 8.8k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 54.7%｜历史 Rank 94%（近端代理）｜IV/RV 1.44×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 155,456 股

📆 12-28 Forward Structure
存量OI: C 7.5k / P 2.2k，今日变化ΔOI: C +2.5k / P +0.3k，平值价格ATM: C $4.30 / P $3.40 ｜ ATM IV 39.4%，净 delta 敞口 19k shares
Top ΔOI: C 160 +527 ｜ C 150 +138
仓位参考: Max Pain 140 ｜ Call Wall 140（-6.3%）（OI 2.8k） ｜ Put Wall 147（-1.6%，弱）（OI 0.4k）
量化解读： 存量 Call 重｜ATM IV 39.4%｜历史 Rank 94%（近端代理）｜IV/RV 1.03×（近似）｜净 delta 敞口 正 18,778 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime DOWN | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-18/SPCX_morning.json