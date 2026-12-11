# 期权晚报 2026-12-11（快照 16:40 ET）

📊 市场环境

SPY $705.29 ｜ QQQ $640.57
VIX 23.25 ↓11.4%（5D +7.3%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 24.5（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-11-23 15:15） —— 已自动降级 ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-24 405P ΔOI +5（距现价 +0.6%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）

📌 周末待办：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull


## ISRG---YAHOO

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
ISRG: 今开 397.03 → 收盘 402.67（+1.4%） ｜ 今日高 407.02 ｜ 低 396.99 ｜ 昨收 395.64 → 收盘 402.67（+1.8%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-18，窗口结束前不做对错判定）

Options: P/C成交量 2.10 | OI比 0.61 | ATM IV 53.7% | Skew 9.1pp | Term 0.76 | ExpMove N/A | Rank 88%
量化视角： IV 历史高位（Rank 88%，期权偏贵）｜期限结构倒挂（Term 0.76，近月 IV 高于远月）｜保护溢价显著（Skew 9.1pp，Put 明显贵于 Call）｜⚠️ 重点观察：存量 Call 重（OI比 0.61）+ 当日成交偏 Put（P/C量 2.10）——结构背离，买/卖方向不可观测——观察点，非方向信号
   ⇒ Put/Call Volume: 2.10×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 0.61×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-31（20D）±4.3% ｜ 01-08（28D）±10.2%
   ⇒ IV–VIX Spread: +30.5pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) nan | GEX Change vs 上次快照 nan | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 待盘点 ｜ IV 有效性: VALID 272 / LOW 263 / INVALID 69
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: NO_CROSS
量化视角： 正 Gamma（nan万，无历史分位）｜GEX 变化（nan万）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 420（MaxPain，仅结算参考）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 425.0C — Vol 64 | 最新价 $1.20 | OI 119→191 (ΔOI +72张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增72张（+60.5% vs前日OI），值得跟踪（方向未知）
12-18 455.0C — Vol 3 | 最新价 $0.17 | OI 293→335 (ΔOI +42张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: LOW | 完整度: HIGH
   ⇒ 净增42张（量数据缺失），以日内换手为主
01-15 425.0C — Vol 6 | 最新价 $8.70 | OI 270→295 (ΔOI +25张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: LOW | 完整度: HIGH
   ⇒ 净增25张（量数据缺失），以日内换手为主
12-18 375.0P — Vol 11 | 最新价 $2.65 | OI 74→95 (ΔOI +21张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增21张（+28.4% vs前日OI），值得跟踪（方向未知）
量化视角： 4 个事件合计 ΔOI ≈ 160 张（Put 21 / Call 139），跨 2 个期限｜有实质成本保护 1 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-18  C +60 / P -35 ｜ Activity LOW ｜ 7D（新行权价 C nan / P nan）
12-24  C -2 / P +5 ｜ Activity LOW ｜ 13D（新行权价 C nan / P nan）
12-31  C +0 / P +1 ｜ Activity LOW ｜ 20D（新行权价 C nan / P nan）
01-08  C +8 / P +0 ｜ Activity LOW ｜ 28D（新行权价 C nan / P nan）

📆 12-18 Forward Structure
存量OI: C nan / P nan，今日变化ΔOI: C +60 / P -35（新行权价 C nan / P nan），ATM IV 39.9%，净 delta 敞口 8k shares
Top ΔOI: C 410 +57 ｜ P 470 -56 ｜ C 440 -13
仓位参考: Max Pain 412 ｜ Call Wall 400（-0.7%，弱）（OI 1.5k） ｜ Put Wall 420（+4.3%，弱）（OI 0.6k）
量化解读： ATM IV 39.9%｜历史 Rank 88%（近端代理）｜IV/RV 1.15×（近似）｜净 delta 敞口 正 7,531 股

12-24（Activity LOW）仓位参考: Max Pain 430 ｜ Call Wall 365（-9.4%，弱）（OI nan） ｜ Put Wall 400（-0.7%，弱）（OI 42）

12-31（Activity LOW）仓位参考: Max Pain 425 ｜ Call Wall 440（+9.3%，弱）（OI 35） ｜ Put Wall 400（-0.7%）（OI 0.3k）

01-08（Activity LOW）仓位参考: Max Pain 410 ｜ Call Wall 410（+1.8%，弱）（OI 50） ｜ Put Wall 400（-0.7%，弱）（OI 6）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location ? | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-11/ISRG_evening.json