# 期权晨报 2026-12-11（快照 11:06 ET）

📊 市场环境

SPY $706.85 ｜ QQQ $640.57
VIX 24.00 ↓8.5%（5D +10.8%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 24.5（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-11-23 15:15） —— 已自动降级 ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览: 今日无重点项（机械检查 highlight_v1）

📌 周末待办（详情见今晚晚报）：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull


## ISRG---YAHOO

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
ISRG  昨收 395.64 → 今开 397.03（+0.4%） | 较昨收变动（含盘初走势） ｜ 今日高 405.71 ｜ 低 396.99

Options: P/C成交量 1.63 | OI比 0.61 | ATM IV 38.7% | Skew 8.7pp | Term 1.01 | ExpMove ±4.2%（近端） | Rank 49%
量化视角： IV 中性（Rank 49%）｜期限结构正常（Term 1.01）｜保护溢价显著（Skew 8.7pp，Put 明显贵于 Call）｜⚠️ 重点观察：存量 Call 重（OI比 0.61）+ 当日成交偏 Put（P/C量 1.63）——结构背离，买/卖方向不可观测——观察点，非方向信号
   ⇒ Put/Call Volume: 1.63×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 0.61×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-18（7D）±4.2% ｜ 12-31（20D）±4.3% ｜ 01-08（28D）±10.2%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) nan | GEX Change vs 上次快照 nan | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 待盘点 ｜ IV 有效性: VALID 327 / LOW 209 / INVALID 68
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: NO_CROSS
量化视角： 正 Gamma（nan万，无历史分位）｜GEX 变化（nan万）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 420（MaxPain，仅结算参考）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 410.0C — Vol 75 | 最新价 $3.84 | OI 195→252 (ΔOI +57张) | ΔOI/Volume 76.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增57张（+29.2% vs前日OI），连续性待观察（方向未知）
12-18 420.0C — Vol 23 | 最新价 $1.84 | OI 544→555 (ΔOI +11张) | ΔOI/Volume 47.8% | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增11张（+2.0% vs前日OI），值得跟踪（方向未知）
12-18 390.0P — Vol 29 | 最新价 $6.63 | OI 209→220 (ΔOI +11张) | ΔOI/Volume 37.9% | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增11张（+5.3% vs前日OI），值得跟踪（方向未知）
12-18 370.0P — Vol 11 | 最新价 $1.70 | OI 326→336 (ΔOI +10张) | ΔOI/Volume 90.9% | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增10张（+3.1% vs前日OI），值得跟踪（方向未知）
01-08 455.0C — Vol 11 | 最新价 $1.55 | OI 2→10 (ΔOI +8张) | ΔOI/Volume 72.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8张（+400.0% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 97 张（Put 21 / Call 76），跨 2 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $0M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 1.7k / P 1.0k，今日成交量: C 0.3k / P 0.5k，平值价格ATM: C $1.90 / P $2.90 ｜ ATM IV 38.7%，预期波动 ±1.2%，Max Pain 420
Top ΔOI: P 417 -53 ｜ P 455 -9 ｜ P 425 -5

📆 Forward Expiration Structure

12-18  C +60 / P -35 ｜ Activity LOW ｜ 7D（新行权价 C nan / P nan）
12-24  C -2 / P +5 ｜ Activity LOW ｜ 13D（新行权价 C nan / P nan）
12-31  C +0 / P +1 ｜ Activity LOW ｜ 20D（新行权价 C nan / P nan）
01-08  C +8 / P +0 ｜ Activity LOW ｜ 28D（新行权价 C nan / P nan）

📆 12-18 Forward Structure
存量OI: C nan / P nan，今日变化ΔOI: C +60 / P -35（新行权价 C nan / P nan），平值价格ATM: C $5.42 / P $11.69 ｜ ATM IV 46.4%，净 delta 敞口 8k shares
Top ΔOI: C 410 +57 ｜ P 470 -56 ｜ C 440 -13
仓位参考: Max Pain 412 ｜ Call Wall 400（-1.0%，弱）（OI 1.5k） ｜ Put Wall 420（+3.9%，弱）（OI 0.6k）
量化解读： ATM IV 46.4%｜历史 Rank 49%（近端代理）｜IV/RV 1.33×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 7,658 股

12-24（Activity LOW）仓位参考: Max Pain 430 ｜ Call Wall 365（-9.7%，弱）（OI nan） ｜ Put Wall 400（-1.0%，弱）（OI 42）

12-31（Activity LOW）仓位参考: Max Pain 425 ｜ Call Wall 440（+8.9%，弱）（OI 35） ｜ Put Wall 400（-1.0%）（OI 0.3k）

01-08（Activity LOW）仓位参考: Max Pain 410 ｜ Call Wall 410（+1.5%，弱）（OI 50） ｜ Put Wall 400（-1.0%，弱）（OI 6）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-11/ISRG_morning.json