# 期权晚报 2026-12-11（快照 16:40 ET）

📊 市场环境

SPY $705.29 ｜ QQQ $640.57
VIX 23.25 ↓11.4%（5D +7.3%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 24.5（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-11 21:40） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-16 81C ΔOI +51（距现价 +2.7%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-14 85C ΔOI +1,201 占该期限总 OI 24.7%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）

📌 周末待办：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull


## GDX---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
GDX: 今开 80.25 → 收盘 78.86（-1.7%） ｜ 今日高 80.32 ｜ 低 77.69 ｜ 昨收 78.49 → 收盘 78.86（+0.5%）
Target 等待验证: 3D 收盘涨跌 <= -0.02（3D） — PENDING（评估日 ≈ 2026-12-16，窗口结束前不做对错判定）

Options: P/C成交量 1.00 | OI比 0.52 | ATM IV 138.7% | Skew -27.5pp | Term 0.32 | ExpMove ±2.5%（近端） | Rank 100%
量化视角： IV 历史高位（Rank 100%，期权偏贵）｜期限结构倒挂（Term 0.32，近月 IV 高于远月）｜Put 保护异常便宜（Skew -27.5pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.52）——观察点，非方向信号
   ⇒ Put/Call Volume: 1.00×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.52×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-14（3D）±2.5% ｜ 12-16（5D）±4.1% ｜ 12-18（7D）±5.5% ｜ 12-21（10D）±6.6%
   ⇒ IV–VIX Spread: +115.4pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -37,345,918 | GEX Change vs 上次快照 1,762,416 | Flip: Primary Flip: 80.85（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 92%（带内） ｜ IV 有效性: VALID 575 / LOW 261 / INVALID 530
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 80.85（全链重定价，覆盖 92%）
Put Wall 75（现价高于该位 5.1%）
最近结构参考: Flip 81（现价低于该位 2.5%）
量化视角： 负 Gamma（3735万，无历史分位）｜负 Gamma 缓解（+176万）｜现价位于 Flip 下方 2.46%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 75（Put Wall）；上方 80（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 81（全链重定价，覆盖 92%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 85.0C — Vol 4,561 | 最新价 $0.55 | OI 25492→30831 (ΔOI +5339张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5339张（+20.9% vs前日OI），连续性待观察（方向未知）
12-18 88.0C — Vol 141 | 最新价 $0.22 | OI 3190→5588 (ΔOI +2398张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2398张（+75.2% vs前日OI），连续性待观察（方向未知）
12-18 78.0P — Vol 330 | 最新价 $2.00 | OI 5752→7806 (ΔOI +2054张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2054张（+35.7% vs前日OI），连续性待观察（方向未知）
12-18 95.0C — Vol 1,038 | 最新价 $0.05 | OI 28102→29918 (ΔOI +1816张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增1816张（+6.5% vs前日OI），值得跟踪（方向未知）
量化视角： 4 个事件合计 ΔOI ≈ 11,607 张（Put 2,054 / Call 9,553），跨 1 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $0M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-14  C +1.4k / P +0.5k ｜ Activity HIGH ｜ 3D
12-16  C +0.2k / P +0.2k ｜ Activity HIGH ｜ 5D
12-18  C +17.0k / P +2.5k ｜ Activity HIGH ｜ 7D
12-21  C +0.1k / P +0.5k ｜ Activity HIGH ｜ 10D

📆 12-14 Forward Structure
存量OI: C 3.0k / P 1.8k，今日变化ΔOI: C +1.4k / P +0.5k，平值价格ATM: C $0.99 / P $0.98 ｜ ATM IV 35.4%，净 delta 敞口 -20k shares
Top ΔOI: C 85 +1,201 ｜ P 81 +238 ｜ C 84 +158
仓位参考: Max Pain 81 ｜ Call Wall 83（+5.2%，弱）（OI 0.6k） ｜ Put Wall 78（-1.1%）（OI 0.6k）
量化解读： 存量 Call 重｜ATM IV 35.4%｜历史 Rank 100%（近端代理）｜IV/RV 0.61×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 20,481 股

📆 12-16 Forward Structure
存量OI: C 3.2k / P 0.4k，今日变化ΔOI: C +0.2k / P +0.2k，平值价格ATM: C $1.74 / P $1.48 ｜ ATM IV 42.7%，净 delta 敞口 -2k shares
Top ΔOI: C 82 +72 ｜ P 73 +66 ｜ C 81 +51
仓位参考: Max Pain 79 ｜ Put Wall 80（+1.4%，弱）（OI 73）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 42.7%｜历史 Rank 100%（近端代理）｜IV/RV 0.73×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 2,023 股

📆 12-18 Forward Structure
存量OI: C 407.5k / P 383.9k，今日变化ΔOI: C +17.0k / P +2.5k，平值价格ATM: C $2.24 / P $2.09 ｜ ATM IV 46.4%，净 delta 敞口 273k shares
Top ΔOI: C 81 +7,760 ｜ C 84 +7,733 ｜ P 75 +2,016
仓位参考: Max Pain 81 ｜ Call Wall 80（+1.4%，弱）（OI 14.5k） ｜ Put Wall 75（-4.9%，弱）（OI 61.4k）
量化解读： 存量两侧均衡｜ATM IV 46.4%｜历史 Rank 100%（近端代理）｜IV/RV 0.79×（近似）｜净 delta 敞口 正 272,870 股

📆 12-21 Forward Structure
存量OI: C 0.4k / P 0.5k，今日变化ΔOI: C +0.1k / P +0.5k，平值价格ATM: C $2.60 / P $2.58 ｜ ATM IV 46.7%，净 delta 敞口 -9k shares
Top ΔOI: P 74 +449 ｜ C 80 +10
仓位参考: Max Pain 80 ｜ Call Wall 82（+4.0%，弱）（OI 39） ｜ Put Wall 74（-6.2%）（OI 0.5k）
量化解读： 存量 Put 重｜ATM IV 46.7%｜历史 Rank 100%（近端代理）｜IV/RV 0.80×（近似）｜净 delta 敞口 负 9,483 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 1（? put_buy_confirmation）
验证状态: N=118 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=118）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-11/GDX_evening.json