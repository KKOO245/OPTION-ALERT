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
🟡 **近现价集中开仓**: 12-31 180P ΔOI +98（距现价 +2.3%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）

📌 周末待办：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull


## BE---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
BE: 今开 180.00 → 收盘 175.94（-2.3%） ｜ 今日高 181.33 ｜ 低 170.91 ｜ 昨收 180.31 → 收盘 175.94（-2.4%）
Target 等待验证: 3D 收盘涨跌 <= -0.02（3D） — PENDING（评估日 ≈ 2026-12-16，窗口结束前不做对错判定）

Options: P/C成交量 0.74 | OI比 0.64 | ATM IV 128.8% | Skew 15.3pp | Term 0.70 | ExpMove ±11.1%（近端） | Rank 82%
量化视角： IV 历史高位（Rank 82%，期权偏贵）｜期限结构倒挂（Term 0.70，近月 IV 高于远月）｜保护溢价显著（Skew 15.3pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.64）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.74×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.64×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-18（7D）±11.1% ｜ 12-24（13D）±14.0% ｜ 12-31（20D）±16.8% ｜ 01-08（28D）±20.1%
   ⇒ IV–VIX Spread: +105.6pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -8,689,675 | GEX Change vs 上次快照 -1,183,691 | Flip: Primary Flip: 193.34（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 90%（带内） ｜ IV 有效性: VALID 506 / LOW 145 / INVALID 397
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 193.34（全链重定价，覆盖 90%）
最近结构参考: Flip 193（现价低于该位 9.0%）
量化视角： 负 Gamma（869万，无历史分位）｜负 Gamma 加深（118万）｜现价位于 Flip 下方 9.00%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 185（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 193（全链重定价，覆盖 90%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 155.0P — Vol 24 | 最新价 $6.20 | OI 342→1752 (ΔOI +1410张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1410张（+412.3% vs前日OI），连续性待观察（方向未知）
12-18 230.0C — Vol 1,434 | 最新价 $0.70 | OI 5074→5752 (ΔOI +678张) | ΔOI/Volume 47.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增678张（+13.4% vs前日OI），连续性待观察（方向未知）
01-15 450.0C — Vol 7 | 最新价 $0.03 | OI 444→942 (ΔOI +498张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增498张（+112.2% vs前日OI），值得跟踪（方向未知）
量化视角： 3 个事件合计 ΔOI ≈ 2,586 张（Put 1,410 / Call 1,176），跨 3 个期限｜有实质成本保护 1 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-18  C +2.8k / P -1.1k ｜ Activity MEDIUM △ ｜ 7D
12-24  C +1.3k / P +1.2k ｜ Activity HIGH ｜ 13D
12-31  C +97 / P +0.6k ｜ Activity HIGH ｜ 20D
01-08  C +0.2k / P +0.2k ｜ Activity HIGH ｜ 28D

📆 12-18 Forward Structure
存量OI: C 85.2k / P 85.8k，今日变化ΔOI: C +2.8k / P -1.1k，平值价格ATM: C $10.25 / P $9.25 ｜ ATM IV 100.2%，净 delta 敞口 271k shares
Top ΔOI: P 270 -1,290 ｜ P 280 -1,164
仓位参考: Max Pain 200 ｜ Call Wall 180（+2.3%，弱）（OI 2.4k） ｜ Put Wall 175（-0.5%，弱）（OI 4.4k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 100.2%｜历史 Rank 82%（近端代理）｜IV/RV 0.74×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 270,910 股

📆 12-24 Forward Structure
存量OI: C 9.1k / P 9.8k，今日变化ΔOI: C +1.3k / P +1.2k，平值价格ATM: C $12.63 / P $11.98 ｜ ATM IV 94.8%，净 delta 敞口 -5k shares
Top ΔOI: P 165 +430 ｜ C 220 +384
仓位参考: Max Pain 185 ｜ Call Wall 185（+5.1%，弱）（OI 0.5k） ｜ Put Wall 180（+2.3%，弱）（OI 0.9k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 94.8%｜历史 Rank 82%（近端代理）｜IV/RV 0.70×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 5,078 股

📆 12-31 Forward Structure
存量OI: C 10.6k / P 8.5k，今日变化ΔOI: C +97 / P +0.6k，平值价格ATM: C $15.27 / P $14.25 ｜ ATM IV 90.5%，净 delta 敞口 -14k shares
Top ΔOI: P 170 +367 ｜ C 210 +124 ｜ P 180 +98
仓位参考: Max Pain 190 ｜ Call Wall 190（+8.0%，弱）（OI 0.4k） ｜ Put Wall 175（-0.5%，弱）（OI 0.8k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 90.5%｜历史 Rank 82%（近端代理）｜IV/RV 0.66×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 14,324 股

📆 01-08 Forward Structure
存量OI: C 2.7k / P 2.1k，今日变化ΔOI: C +0.2k / P +0.2k，平值价格ATM: C $18.06 / P $17.37 ｜ ATM IV 90.4%，净 delta 敞口 9k shares
Top ΔOI: C 120 +83 ｜ C 185 +73
仓位参考: Max Pain 200 ｜ Call Wall 185（+5.1%，弱）（OI 0.1k） ｜ Put Wall 190（+8.0%，弱）（OI 0.2k）
量化解读： 存量 Call 重｜ATM IV 90.4%｜历史 Rank 82%（近端代理）｜IV/RV 0.66×（近似）｜净 delta 敞口 正 8,719 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 1（? put_buy_confirmation）
验证状态: N=118 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=118）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-11/BE_evening.json