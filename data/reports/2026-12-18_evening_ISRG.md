# 期权晚报 2026-12-18（快照 16:41 ET）

📊 市场环境

SPY $727.39 ｜ QQQ $677.90
VIX 17.39 ↓14.7%（5D -25.2%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 40.4（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-11-23 15:15） —— 已自动降级 ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🔴 **Gamma Regime 切换**: NEGATIVE → POSITIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）
🟡 **近现价集中开仓**: 12-24 425C ΔOI +32（距现价 +1.8%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）

📌 周末待办：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull
• 数据归档：明天（周六）10:30 自动运行，请保持电脑开机；若未自动运行，手动执行：D:\git\python\python.exe C:\Users\Kody\Documents\Codex\2026-08-17\xian\work\OPTION-ALERT\scripts\archive_eod.py


## ISRG---YAHOO

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
ISRG: 今开 411.54 → 收盘 417.49（+1.4%） ｜ 今日高 421.66 ｜ 低 409.37 ｜ 昨收 410.22 → 收盘 417.49（+1.8%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-25，窗口结束前不做对错判定）

Options: P/C成交量 1.03 | OI比 0.63 | ATM IV 55.1% | Skew 48.3pp | Term 0.81 | ExpMove ±1.2% | Rank 88%
量化视角： IV 历史高位（Rank 88%，期权偏贵）｜期限结构倒挂（Term 0.81，近月 IV 高于远月）｜保护溢价显著（Skew 48.3pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.63）——观察点，非方向信号
   ⇒ Put/Call Volume: 1.03×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.63×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-31（13D）±6.0% ｜ 01-08（21D）±6.6% ｜ 01-15（28D）±8.0%
   ⇒ IV–VIX Spread: +37.7pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) nan | GEX Change vs 上次快照 nan | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 待盘点 ｜ IV 有效性: VALID 240 / LOW 262 / INVALID 65
结构观察区: NO_CROSS
量化视角： 正 Gamma（nan万，无历史分位）｜GEX 变化（nan万）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 410（MaxPain，仅结算参考）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-08 330.0P — Vol 44 | 最新价 $0.50 | OI 0→11 (ΔOI +11张) | ΔOI/Volume 25.0% | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增11张（前日OI缺失），值得跟踪（方向未知）
12-24 470.0C — Vol 12 | 最新价 $0.18 | OI 22→30 (ΔOI +8张) | ΔOI/Volume 66.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8张（+36.4% vs前日OI），连续性待观察（方向未知）
12-24 430.0C — Vol 10 | 最新价 $1.45 | OI 19→26 (ΔOI +7张) | ΔOI/Volume 70.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7张（+36.8% vs前日OI），连续性待观察（方向未知）
量化视角： 3 个事件合计 ΔOI ≈ 26 张（Put 11 / Call 15），跨 2 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +35 / P +62 ｜ Activity MEDIUM △ ｜ 6D
12-31  C +5 / P +2 ｜ Activity LOW ｜ 13D
01-08  C +18 / P +0 ｜ Activity LOW ｜ 21D
01-15  C +34 / P +68 ｜ Activity LOW ｜ 28D

📆 12-24 Forward Structure
存量OI: C 0.8k / P 0.6k，今日变化ΔOI: C +35 / P +62，ATM IV 46.4%，净 delta 敞口 995 shares
Top ΔOI: C 425 +32 ｜ P 405 +6
仓位参考: Max Pain 425 ｜ Call Wall 450（+7.8%，弱）（OI 67） ｜ Put Wall 400（-4.2%，弱）（OI 42）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 46.4%｜历史 Rank 88%（近端代理）｜IV/RV 1.78×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 995 股

12-31（Activity LOW）仓位参考: Max Pain 430 ｜ Call Wall 450（+7.8%，弱）（OI 66） ｜ Put Wall 400（-4.2%）（OI 0.3k）

01-08（Activity LOW）仓位参考: Max Pain 410 ｜ Call Wall 425（+1.8%，弱）（OI 57） ｜ Put Wall 400（-4.2%，弱）（OI 6）

01-15（Activity LOW）仓位参考: Max Pain 430 ｜ Call Wall 450（+7.8%，弱）（OI 0.6k） ｜ Put Wall 400（-4.2%，弱）（OI 0.7k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location ? | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-18/ISRG_evening.json