# 期权晨报 2026-12-11（快照 11:06 ET）

📊 市场环境

SPY $707.90 ｜ QQQ $640.57
VIX 24.00 ↓8.5%（5D +10.8%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 24.5（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-11 16:07） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-14 135P ΔOI +1,772（距现价 -4.8%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-21 139C ΔOI +9,013 占该期限总 OI 58.8%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）

📌 周末待办（详情见今晚晚报）：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull


## SPCX---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SPCX  昨收 139.22 → 今开 138.66（-0.4%） | 较昨收变动（含盘初走势） ｜ 今日高 142.45 ｜ 低 136.60

Options: P/C成交量 0.49 | OI比 0.81 | ATM IV 86.5% | Skew 8.9pp | Term 0.73 | ExpMove ±3.6%（近端） | Rank 93%
量化视角： IV 历史高位（Rank 93%，期权偏贵）｜期限结构倒挂（Term 0.73，近月 IV 高于远月）｜保护溢价显著（Skew 8.9pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.81）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.49×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.81×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-14（3D）±3.6% ｜ 12-16（5D）±5.5% ｜ 12-18（7D）±0.0% ｜ 12-21（10D）±7.7%
   ⇒ IV–VIX Spread: +62.5pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 151,163,672 | GEX Change vs 上次快照 8,299,138 | Flip: Primary Flip: 135.13（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 97%（带内） ｜ IV 有效性: VALID 717 / LOW 241 / INVALID 1512
结构观察区: Primary Flip 135.13（全链重定价，覆盖 97%）
Call Wall 150（弱结构｜现价低于该位 5.5%）
最近结构参考: Flip 135（现价高于该位 4.9%）
量化视角： 正 Gamma（1.51亿，无历史分位）｜正 Gamma 增强（+830万）｜现价位于 Flip 上方 4.89%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 135（MaxPain，仅结算参考）；上方 150（Call Wall，弱结构）。
• Gamma 区域：切换参考 135（全链重定价，覆盖 97%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 150.0C — Vol 33,397 | 最新价 $1.54 | OI 46230→68323 (ΔOI +22093张) | ΔOI/Volume 66.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增22093张（+47.8% vs前日OI），连续性待观察（方向未知）
12-24 152.5C — Vol 10,501 | 最新价 $1.89 | OI 282→10086 (ΔOI +9804张) | ΔOI/Volume 93.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9804张（+3476.6% vs前日OI），连续性待观察（方向未知）
12-21 139.0C — Vol 9,242 | 最新价 $5.87 | OI 17→9030 (ΔOI +9013张) | ΔOI/Volume 97.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9013张（+53017.7% vs前日OI），连续性待观察（方向未知）
12-24 140.0P — Vol 7,641 | 最新价 $6.77 | OI 782→6525 (ΔOI +5743张) | ΔOI/Volume 75.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5743张（+734.4% vs前日OI），连续性待观察（方向未知）
12-24 160.0C — Vol 5,260 | 最新价 $0.85 | OI 2071→6898 (ΔOI +4827张) | ΔOI/Volume 91.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4827张（+233.1% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 51,480 张（Put 5,743 / Call 45,737），跨 3 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $4M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 256.2k / P 208.0k，今日成交量: C 134.2k / P 66.0k，平值价格ATM: C $0.53 / P $0.47 ｜ ATM IV 86.5%，预期波动 ±0.7%，Max Pain 135
Top ΔOI: C 142 -19,551 ｜ C 145 -8,250 ｜ C 152 +4,808

📆 Forward Expiration Structure

12-14  C +6.2k / P +9.7k ｜ Activity HIGH ｜ 3D
12-16  C +1.8k / P +4.0k ｜ Activity HIGH ｜ 5D
12-18  C +32.4k / P +19.6k ｜ Activity HIGH ｜ 7D
12-21  C +11.9k / P +0.9k ｜ Activity HIGH ｜ 10D

📆 12-14 Forward Structure
存量OI: C 19.4k / P 26.0k，今日变化ΔOI: C +6.2k / P +9.7k，平值价格ATM: C $2.52 / P $2.53 ｜ ATM IV 47.7%，净 delta 敞口 -38k shares
Top ΔOI: P 135 +1,772 ｜ C 150 +1,238
仓位参考: Max Pain 137 ｜ Call Wall 150（+5.8%）（OI 3.1k） ｜ Put Wall 135（-4.8%，弱）（OI 2.2k）
量化解读： 存量 Put 重｜ATM IV 47.7%｜历史 Rank 93%（近端代理）｜IV/RV 0.99×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 38,199 股

📆 12-16 Forward Structure
存量OI: C 9.3k / P 9.0k，今日变化ΔOI: C +1.8k / P +4.0k，平值价格ATM: C $3.85 / P $3.89 ｜ ATM IV 56.2%，净 delta 敞口 -54k shares
Top ΔOI: P 138 +550 ｜ P 142 +483
仓位参考: Max Pain 139 ｜ Call Wall 150（+5.8%，弱）（OI 1.0k） ｜ Put Wall 135（-4.8%，弱）（OI 0.7k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 56.2%｜历史 Rank 93%（近端代理）｜IV/RV 1.17×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 54,435 股

📆 12-18 Forward Structure
存量OI: C 589.9k / P 545.5k，今日变化ΔOI: C +32.4k / P +19.6k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 79.5%，净 delta 敞口 622k shares
Top ΔOI: C 150 +22,093 ｜ C 140 +4,159 ｜ P 150 +3,344
仓位参考: Max Pain 140 ｜ Call Wall 150（+5.8%，弱）（OI 68.3k） ｜ Put Wall 134（-5.5%，弱）（OI 37.3k）
量化解读： 存量两侧均衡｜ATM IV 79.5%｜历史 Rank 93%（近端代理）｜IV/RV 1.66×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 621,864 股

📆 12-21 Forward Structure
存量OI: C 13.5k / P 1.9k，今日变化ΔOI: C +11.9k / P +0.9k，平值价格ATM: C $5.22 / P $5.65 ｜ ATM IV 55.2%，净 delta 敞口 639k shares
Top ΔOI: C 139 +9,013 ｜ C 146 +1,373 ｜ C 145 +688
仓位参考: Max Pain 138 ｜ Call Wall 139（-1.9%）（OI 9.0k） ｜ Put Wall 143（+0.9%，弱）（OI 0.2k）
量化解读： 存量 Call 重｜ATM IV 55.2%｜历史 Rank 93%（近端代理）｜IV/RV 1.15×（近似）｜净 delta 敞口 正 638,765 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-11/SPCX_morning.json