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

🔍 重点速览: 今日无重点项（机械检查 highlight_v1）

📌 周末待办：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull


## SNDK---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SNDK: 今开 86.59 → 收盘 85.59（-1.2%） ｜ 今日高 87.56 ｜ 低 82.62 ｜ 昨收 85.43 → 收盘 85.59（+0.2%）
Target 等待验证: 3D 收盘涨跌 <= -0.02（3D） — PENDING（评估日 ≈ 2026-12-16，窗口结束前不做对错判定）

Options: P/C成交量 0.81 | OI比 0.79 | ATM IV 117.0% | Skew 7.8pp | Term 0.87 | ExpMove ±12.9%（近端） | Rank 69%
量化视角： IV 中性（Rank 69%）｜期限结构倒挂（Term 0.87，近月 IV 高于远月）｜保护溢价显著（Skew 7.8pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.79）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.81×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.79×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-18（7D）±12.9% ｜ 12-24（13D）±16.3% ｜ 12-31（20D）±19.2% ｜ 01-08（28D）±21.6%
   ⇒ IV–VIX Spread: +93.7pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -12,311,733 | GEX Change vs 上次快照 2,502,764 | Flip: Primary Flip: 90.01（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 794 / LOW 658 / INVALID 596
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 90.01（全链重定价，覆盖 100%）
最近结构参考: Flip 90（现价低于该位 4.9%）
量化视角： 负 Gamma（1231万，无历史分位）｜负 Gamma 缓解（+250万）｜现价位于 Flip 下方 4.91%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 99（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 90（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 100.0C — Vol 9,525 | 最新价 $1.25 | OI 14038→15588 (ΔOI +1550张) | ΔOI/Volume 16.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1550张（+11.0% vs前日OI），连续性待观察（方向未知）
12-18 80.0P — Vol 9,178 | 最新价 $3.10 | OI 8175→9443 (ΔOI +1268张) | ΔOI/Volume 13.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1268张（+15.5% vs前日OI），连续性待观察（方向未知）
12-18 90.0C — Vol 12,044 | 最新价 $3.69 | OI 7186→8417 (ΔOI +1231张) | ΔOI/Volume 10.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1231张（+17.1% vs前日OI），连续性待观察（方向未知）
01-15 75.0P — Vol 4,484 | 最新价 $5.70 | OI 12616→13692 (ΔOI +1076张) | ΔOI/Volume 24.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1076张（+8.5% vs前日OI），连续性待观察（方向未知）
12-18 70.0P — Vol 3,419 | 最新价 $0.82 | OI 8260→9242 (ΔOI +982张) | ΔOI/Volume 28.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增982张（+11.9% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 6,107 张（Put 3,326 / Call 2,781），跨 2 个期限｜有实质成本保护 2 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-18  C +7.5k / P -11.0k ｜ Activity MEDIUM △ ｜ 7D
12-24  C +1.0k / P +1.7k ｜ Activity HIGH ｜ 13D
12-31  C +1.0k / P +1.2k ｜ Activity HIGH ｜ 20D
01-08  C +1.1k / P +0.3k ｜ Activity HIGH ｜ 28D

📆 12-18 Forward Structure
存量OI: C 617.0k / P 487.0k，今日变化ΔOI: C +7.5k / P -11.0k，平值价格ATM: C $5.85 / P $5.16 ｜ ATM IV 117.0%，净 delta 敞口 1.8M shares
Top ΔOI: P 136 -2,814 ｜ P 140 -2,446 ｜ P 146 -2,286
仓位参考: Max Pain 99 ｜ Call Wall 90（+5.2%，弱）（OI 8.4k） ｜ Put Wall 87.5（+2.2%，弱）（OI 18.6k）
量化解读： 存量 Call 重｜ATM IV 117.0%｜历史 Rank 69%（近端代理）｜IV/RV 0.14×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 1,802,286 股

📆 12-24 Forward Structure
存量OI: C 48.5k / P 36.8k，今日变化ΔOI: C +1.0k / P +1.7k，平值价格ATM: C $7.27 / P $6.70 ｜ ATM IV 107.5%，净 delta 敞口 6k shares
Top ΔOI: P 65 +737 ｜ C 90 +232 ｜ C 95 +219
仓位参考: Max Pain 100 ｜ Put Wall 87.5（+2.2%，弱）（OI 1.7k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 107.5%｜历史 Rank 69%（近端代理）｜IV/RV 0.13×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 6,294 股

📆 12-31 Forward Structure
存量OI: C 54.2k / P 32.2k，今日变化ΔOI: C +1.0k / P +1.2k，平值价格ATM: C $8.83 / P $7.65 ｜ ATM IV 103.6%，净 delta 敞口 16k shares
Top ΔOI: P 85 +444 ｜ C 100 +345 ｜ C 102 -328
仓位参考: Max Pain 94 ｜ Put Wall 85（-0.7%，弱）（OI 1.8k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 103.6%｜历史 Rank 69%（近端代理）｜IV/RV 0.13×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 16,472 股

📆 01-08 Forward Structure
存量OI: C 11.8k / P 6.7k，今日变化ΔOI: C +1.1k / P +0.3k，平值价格ATM: C $9.80 / P $8.70 ｜ ATM IV 101.3%，净 delta 敞口 28k shares
Top ΔOI: C 100 +857 ｜ C 90 +99
仓位参考: Max Pain 95 ｜ Call Wall 90（+5.2%，弱）（OI 0.8k） ｜ Put Wall 90（+5.2%，弱）（OI 1.0k）
量化解读： 存量 Call 重｜ATM IV 101.3%｜历史 Rank 69%（近端代理）｜IV/RV 0.13×（近似）｜净 delta 敞口 正 27,525 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 1（? put_buy_confirmation）
验证状态: N=118 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=118）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-11/SNDK_evening.json