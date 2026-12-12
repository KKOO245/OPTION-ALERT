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
🔴 **Gamma Regime 切换**: POSITIVE → NEGATIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）
🟡 **近现价集中开仓**: 12-31 100P ΔOI -961（距现价 +2.5%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-31 75P ΔOI -8,961 占该期限总 OI 54.0%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）

📌 周末待办：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull


## COIN---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
COIN: 今开 99.55 → 收盘 97.53（-2.0%） ｜ 今日高 100.42 ｜ 低 97.05 ｜ 昨收 100.59 → 收盘 97.53（-3.0%）
Target 等待验证: 3D 收盘涨跌 <= -0.02（3D） — PENDING（评估日 ≈ 2026-12-16，窗口结束前不做对错判定）

Options: P/C成交量 0.55 | OI比 0.44 | ATM IV 82.4% | Skew 4.4pp | Term 0.93 | ExpMove ±9.2%（近端） | Rank 64%
量化视角： IV 中性（Rank 64%）｜期限结构正常（Term 0.93）｜保护溢价中性（Skew 4.4pp）｜存量 Call 偏重（OI比 0.44）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.55×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.44×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-18（7D）±9.2% ｜ 12-24（13D）±12.4% ｜ 12-31（20D）±14.0% ｜ 01-08（28D）±17.2%
   ⇒ IV–VIX Spread: +59.1pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -3,906,326 | GEX Change vs 上次快照 -15,127,018 | Flip: Primary Flip: 103.34（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 320 / LOW 220 / INVALID 328
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 103.34（全链重定价，覆盖 100%）
最近结构参考: Flip 103（现价低于该位 5.6%）
量化视角： 负 Gamma（391万，无历史分位）｜由正转负（1513万）｜现价位于 Flip 下方 5.62%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 110（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 103（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 107.0C — Vol 245 | 最新价 $1.25 | OI 920→4636 (ΔOI +3716张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3716张（+403.9% vs前日OI），连续性待观察（方向未知）
12-18 103.0C — Vol 847 | 最新价 $2.28 | OI 365→3687 (ΔOI +3322张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3322张（+910.1% vs前日OI），连续性待观察（方向未知）
12-18 99.0P — Vol 140 | 最新价 $4.90 | OI 208→1232 (ΔOI +1024张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1024张（+492.3% vs前日OI），连续性待观察（方向未知）
12-18 103.0P — Vol 29 | 最新价 $7.57 | OI 141→1144 (ΔOI +1003张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1003张（+711.4% vs前日OI），连续性待观察（方向未知）
12-18 90.0P — Vol 666 | 最新价 $1.65 | OI 2375→3350 (ΔOI +975张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增975张（+41.0% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 10,040 张（Put 3,002 / Call 7,038），跨 1 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $1M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-18  C +7.7k / P +1.2k ｜ Activity HIGH ｜ 7D
12-24  C +0.3k / P +0.3k ｜ Activity MEDIUM △ ｜ 13D
12-31  C +0.3k / P -9.0k ｜ Activity HIGH ｜ 20D
01-08  C +0.1k / P +0.2k ｜ Activity MEDIUM △ ｜ 28D

📆 12-18 Forward Structure
存量OI: C 153.5k / P 68.1k，今日变化ΔOI: C +7.7k / P +1.2k，平值价格ATM: C $4.35 / P $4.62 ｜ ATM IV 82.4%，净 delta 敞口 500k shares
Top ΔOI: C 107 +3,716 ｜ C 103 +3,322 ｜ P 140 -2,792
仓位参考: Max Pain 110 ｜ Call Wall 107（+9.7%，弱）（OI 4.6k） ｜ Put Wall 90（-7.7%，弱）（OI 3.4k）
量化解读： 存量 Call 重｜ATM IV 82.4%｜历史 Rank 64%（近端代理）｜IV/RV 1.01×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 500,125 股

12-24（MEDIUM △）仓位参考: Max Pain 104 ｜ Call Wall 105（+7.7%，弱）（OI 0.7k） ｜ Put Wall 90（-7.7%，弱）（OI 1.1k）

📆 12-31 Forward Structure
存量OI: C 7.6k / P 9.0k，今日变化ΔOI: C +0.3k / P -9.0k，平值价格ATM: C $6.10 / P $7.53 ｜ ATM IV 77.9%，净 delta 敞口 120k shares
Top ΔOI: P 75 -8,961 ｜ P 100 -961
仓位参考: Max Pain 105 ｜ Call Wall 95（-2.6%，弱）（OI 0.5k） ｜ Put Wall 100（+2.5%，弱）（OI 1.0k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 77.9%｜历史 Rank 64%（近端代理）｜IV/RV 0.95×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 120,482 股

01-08（MEDIUM △）Top ΔOI: 90P +54
01-08（MEDIUM △）仓位参考: Max Pain 95 ｜ Call Wall 95（-2.6%）（OI 1.2k） ｜ Put Wall 90（-7.7%，弱）（OI 0.4k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 1（? put_buy_confirmation）
验证状态: N=118 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=118）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-11/COIN_evening.json