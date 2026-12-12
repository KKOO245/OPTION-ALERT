# 期权晚报 2026-12-11（快照 21:00 ET）

📊 市场环境

SPY $705.29 ｜ QQQ $640.57
VIX 23.25 ↓11.4%（5D +7.3%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 24.5（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-12 01:04） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🔵 **期限 OI 集中**: 01-08 90P ΔOI +861 占该期限总 OI 16.5%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）

📌 周末待办：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull


## NBIS---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
NBIS: 今开 91.01 → 收盘 84.29（-7.4%） ｜ 今日高 91.11 ｜ 低 82.78 ｜ 昨收 90.23 → 收盘 84.29（-6.6%）
Target 等待验证: 3D 收盘涨跌 <= -0.02（3D） — PENDING（评估日 ≈ 2026-12-16，窗口结束前不做对错判定）

Options: P/C成交量 0.77 | OI比 0.63 | ATM IV 128.1% | Skew 14.4pp | Term 0.86 | ExpMove ±14.5%（近端） | Rank 74%
量化视角： IV 中性（Rank 74%）｜期限结构倒挂（Term 0.86，近月 IV 高于远月）｜保护溢价显著（Skew 14.4pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.63）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.77×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.63×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-18（7D）±14.5% ｜ 12-24（13D）±18.3% ｜ 12-31（20D）±20.5% ｜ 01-08（28D）±25.3%
   ⇒ IV–VIX Spread: +104.9pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -9,632,118 | GEX Change vs 上次快照 548,615 | Flip: Primary Flip: 96.70（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 461 / LOW 93 / INVALID 166
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 96.70（全链重定价，覆盖 100%）
最近结构参考: Flip 97（现价低于该位 12.8%）
量化视角： 负 Gamma（963万，无历史分位）｜负 Gamma 缓解（+55万）｜现价位于 Flip 下方 12.83%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 107（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 97（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 95.0C — Vol 2,596 | 最新价 $2.25 | OI 1871→4223 (ΔOI +2352张) | ΔOI/Volume 90.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2352张（+125.7% vs前日OI），连续性待观察（方向未知）
01-15 100.0C — Vol 2,499 | 最新价 $6.30 | OI 6211→7293 (ΔOI +1082张) | ΔOI/Volume 43.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1082张（+17.4% vs前日OI），连续性待观察（方向未知）
01-08 90.0P — Vol 110 | 最新价 $13.60 | OI 212→1073 (ΔOI +861张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增861张（+406.1% vs前日OI），连续性待观察（方向未知）
12-18 160.0C — Vol 60 | 最新价 $0.03 | OI 3419→4249 (ΔOI +830张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增830张（+24.3% vs前日OI），连续性待观察（方向未知）
12-18 130.0C — Vol 378 | 最新价 $0.10 | OI 3948→4754 (ΔOI +806张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增806张（+20.4% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 5,931 张（Put 861 / Call 5,070），跨 3 个期限｜有实质成本保护 1 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-18  C +7.4k / P -7.1k ｜ Activity HIGH ｜ 7D
12-24  C +1.3k / P +1.1k ｜ Activity HIGH ｜ 13D
12-31  C +0.8k / P +0.6k ｜ Activity HIGH ｜ 20D
01-08  C +0.3k / P +1.0k ｜ Activity HIGH ｜ 28D

📆 12-18 Forward Structure
存量OI: C 181.6k / P 113.8k，今日变化ΔOI: C +7.4k / P -7.1k，平值价格ATM: C $6.15 / P $6.05 ｜ ATM IV 128.1%，净 delta 敞口 1.0M shares
Top ΔOI: P 160 -2,524 ｜ C 95 +2,352 ｜ P 170 -2,241
仓位参考: Max Pain 107 ｜ Put Wall 80（-5.1%，弱）（OI 8.5k）
量化解读： 存量 Call 重｜ATM IV 128.1%｜历史 Rank 74%（近端代理）｜IV/RV 0.90×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 1,012,034 股

📆 12-24 Forward Structure
存量OI: C 14.3k / P 9.7k，今日变化ΔOI: C +1.3k / P +1.1k，平值价格ATM: C $7.83 / P $7.60 ｜ ATM IV 118.6%，净 delta 敞口 -772 shares
Top ΔOI: P 85 +448 ｜ C 105 +412 ｜ P 72 +200
仓位参考: Max Pain 105 ｜ Call Wall 90（+6.8%，弱）（OI 0.4k） ｜ Put Wall 87（+3.2%，弱）（OI 1.1k）
量化解读： 存量 Call 重｜ATM IV 118.6%｜历史 Rank 74%（近端代理）｜IV/RV 0.83×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 772 股

📆 12-31 Forward Structure
存量OI: C 14.1k / P 8.0k，今日变化ΔOI: C +0.8k / P +0.6k，平值价格ATM: C $8.85 / P $8.45 ｜ ATM IV 115.9%，净 delta 敞口 10k shares
Top ΔOI: P 60 +560 ｜ C 110 +273
仓位参考: Max Pain 100 ｜ Put Wall 85（+0.8%，弱）（OI 0.5k）
量化解读： 存量 Call 重｜ATM IV 115.9%｜历史 Rank 74%（近端代理）｜IV/RV 0.81×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 10,125 股

📆 01-08 Forward Structure
存量OI: C 2.4k / P 2.8k，今日变化ΔOI: C +0.3k / P +1.0k，平值价格ATM: C $10.75 / P $10.61 ｜ ATM IV 110.3%，净 delta 敞口 -40k shares
Top ΔOI: P 90 +861
仓位参考: Max Pain 100 ｜ Call Wall 90（+6.8%，弱）（OI 0.1k） ｜ Put Wall 90（+6.8%）（OI 1.1k）
量化解读： 存量两侧均衡｜ATM IV 110.3%｜历史 Rank 74%（近端代理）｜IV/RV 0.77×（近似）｜净 delta 敞口 负 40,349 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 1（? put_buy_confirmation）
验证状态: N=118 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=118）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-11/NBIS_evening.json