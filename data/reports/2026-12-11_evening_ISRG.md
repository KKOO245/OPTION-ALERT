# 期权晚报 2026-12-11（快照 21:00 ET）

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
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 2.47 | OI比 0.65 | ATM IV 42.7% | Skew 9.0pp | Term 0.97 | ExpMove N/A | Rank 72%
量化视角： IV 中性（Rank 72%）｜期限结构正常（Term 0.97）｜保护溢价显著（Skew 9.0pp，Put 明显贵于 Call）｜⚠️ 重点观察：存量 Call 重（OI比 0.65）+ 当日成交偏 Put（P/C量 2.47）——结构背离，买/卖方向不可观测——观察点，非方向信号
   ⇒ Put/Call Volume: 2.47×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 0.65×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-31（20D）±4.3% ｜ 01-08（28D）±10.2%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) nan | GEX Change vs 上次快照 nan | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 待盘点 ｜ IV 有效性: VALID 245 / LOW 201 / INVALID 66
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: NO_CROSS
量化视角： 正 Gamma（nan万，无历史分位）｜GEX 变化（nan万）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 412（MaxPain，仅结算参考）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 410.0C — Vol 24 | 最新价 $4.70 | OI 195→252 (ΔOI +57张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增57张（+29.2% vs前日OI），值得跟踪（方向未知）
12-18 420.0C — Vol 30 | 最新价 $1.80 | OI 544→555 (ΔOI +11张) | ΔOI/Volume 36.7% | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增11张（+2.0% vs前日OI），值得跟踪（方向未知）
12-18 390.0P — Vol 120 | 最新价 $3.40 | OI 209→220 (ΔOI +11张) | ΔOI/Volume 9.2% | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增11张（+5.3% vs前日OI），值得跟踪（方向未知）
12-18 370.0P — Vol 11 | 最新价 $1.70 | OI 326→336 (ΔOI +10张) | ΔOI/Volume 90.9% | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增10张（+3.1% vs前日OI），值得跟踪（方向未知）
01-08 455.0C — Vol 11 | 最新价 $1.55 | OI 2→10 (ΔOI +8张) | ΔOI/Volume 72.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8张（+400.0% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 97 张（Put 21 / Call 76），跨 2 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $0M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-18  C +60 / P -35 ｜ Activity LOW ｜ 7D（新行权价 C nan / P nan）
12-24  C -2 / P +5 ｜ Activity LOW ｜ 13D（新行权价 C nan / P nan）
12-31  C +0 / P +1 ｜ Activity LOW ｜ 20D（新行权价 C nan / P nan）
01-08  C +8 / P +0 ｜ Activity LOW ｜ 28D（新行权价 C nan / P nan）

📆 12-18 Forward Structure
存量OI: C nan / P nan，今日变化ΔOI: C +60 / P -35（新行权价 C nan / P nan），ATM IV 42.6%，净 delta 敞口 7k shares
Top ΔOI: C 410 +57 ｜ P 470 -56 ｜ C 440 -13
仓位参考: Max Pain 412 ｜ Call Wall 400（-0.7%，弱）（OI 1.5k） ｜ Put Wall 420（+4.3%，弱）（OI 0.6k）
量化解读： ATM IV 42.6%｜历史 Rank 72%（近端代理）｜IV/RV 1.23×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 7,432 股

12-24（Activity LOW）仓位参考: Max Pain 430 ｜ Call Wall 365（-9.4%，弱）（OI nan） ｜ Put Wall 400（-0.7%，弱）（OI 42）

12-31（Activity LOW）仓位参考: Max Pain 425 ｜ Call Wall 440（+9.3%，弱）（OI 35） ｜ Put Wall 400（-0.7%）（OI 0.3k）

01-08（Activity LOW）仓位参考: Max Pain 410 ｜ Call Wall 410（+1.8%，弱）（OI 50） ｜ Put Wall 400（-0.7%，弱）（OI 6）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-11/ISRG_evening.json