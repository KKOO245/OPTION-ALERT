# 期权晚报 2026-12-18（快照 16:41 ET）

📊 市场环境

SPY $727.39 ｜ QQQ $677.90
VIX 17.39 ↓14.7%（5D -25.2%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 40.4（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-18 21:40） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-21 80C ΔOI -798（距现价 +3.8%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-21 81C ΔOI +1,871 占该期限总 OI 27.9%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）
🔵 **Flip 状态**: CONDITIONAL（Candidates: 79.2）｜ Primary: N/A
   ⇒ Top-3 近似 + 有效覆盖待盘点，Gamma 层不作方向/强度解读

📌 周末待办：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull
• 数据归档：明天（周六）10:30 自动运行，请保持电脑开机；若未自动运行，手动执行：D:\git\python\python.exe C:\Users\Kody\Documents\Codex\2026-08-17\xian\work\OPTION-ALERT\scripts\archive_eod.py


## GDX---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
GDX: 今开 75.24 → 收盘 77.07（+2.4%） ｜ 今日高 77.64 ｜ 低 74.94 ｜ 昨收 77.26 → 收盘 77.07（-0.2%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-25，窗口结束前不做对错判定）

Options: P/C成交量 0.92 | OI比 0.85 | ATM IV 61.9% | Skew 10.3pp | Term 0.68 | ExpMove ±1.9%（近端） | Rank 94%
量化视角： IV 历史高位（Rank 94%，期权偏贵）｜期限结构倒挂（Term 0.68，近月 IV 高于远月）｜保护溢价显著（Skew 10.3pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.85）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.92×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.85×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-21（3D）±1.9% ｜ 12-23（5D）±3.7% ｜ 12-24（6D）±3.9% ｜ 12-28（10D）±1.9%
   ⇒ IV–VIX Spread: +44.5pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -28,180,500 | GEX Change vs 上次快照 74,650,739 | Flip: Candidates 79.16 ｜ Primary: N/A（CONDITIONAL）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 74%（带内） ｜ IV 有效性: VALID 518 / LOW 225 / INVALID 573
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: ≈79（全链重定价，覆盖 74%，CONDITIONAL）
Put Wall 75（现价高于该位 2.8%）
最近结构参考: Flip 79（现价低于该位 2.6%）
量化视角： 负 Gamma（2818万，无历史分位）｜负 Gamma 缓解（+7465万）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 75（Put Wall）；上方 78（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 79（全链重定价，覆盖 74%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 100.0C — Vol 559 | 最新价 $0.10 | OI 41834→43923 (ΔOI +2089张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增2089张（+5.0% vs前日OI），值得跟踪（方向未知）
量化视角： 1 个事件合计 ΔOI ≈ 2,089 张（Put 0 / Call 2,089），跨 1 个期限——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-21  C +1.2k / P +0.4k ｜ Activity HIGH ｜ 3D
12-23  C +99 / P +67 ｜ Activity MEDIUM △ ｜ 5D
12-24  C +29.5k / P +2.0k ｜ Activity HIGH ｜ 6D
12-28  C +0.1k / P +26 ｜ Activity HIGH ｜ 10D

📆 12-21 Forward Structure
存量OI: C 4.6k / P 2.1k，今日变化ΔOI: C +1.2k / P +0.4k，平值价格ATM: C $0.45 / P $1.05 ｜ ATM IV 20.7%，净 delta 敞口 -3k shares
Top ΔOI: C 81 +1,871 ｜ C 80 -798 ｜ P 72 +195
仓位参考: Max Pain 80 ｜ Call Wall 81（+5.1%）（OI 2.1k） ｜ Put Wall 74（-4.0%，弱）（OI 0.5k）
量化解读： 存量 Call 重｜ATM IV 20.7%｜历史 Rank 94%（近端代理）｜IV/RV 0.47×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 2,600 股

12-23（MEDIUM △）Top ΔOI: 79C +49 ｜ 76P +23
12-23（MEDIUM △）仓位参考: Max Pain 79 ｜ Call Wall 81（+5.1%，弱）（OI 0.2k） ｜ Put Wall 80（+3.8%，弱）（OI 44）

📆 12-24 Forward Structure
存量OI: C 52.8k / P 10.4k，今日变化ΔOI: C +29.5k / P +2.0k，平值价格ATM: C $1.21 / P $1.83 ｜ ATM IV 35.9%，净 delta 敞口 579k shares
Top ΔOI: C 81 +10,082 ｜ C 78 +8,645 ｜ C 81 +5,058
仓位参考: Max Pain 78 ｜ Call Wall 78（+1.2%，弱）（OI 10.5k） ｜ Put Wall 80（+3.8%，弱）（OI 1.7k）
量化解读： 存量 Call 重｜ATM IV 35.9%｜历史 Rank 94%（近端代理）｜IV/RV 0.82×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 578,813 股

📆 12-28 Forward Structure
存量OI: C 0.2k / P 63，今日变化ΔOI: C +0.1k / P +26，平值价格ATM: C $1.45 / P $0.00 ｜ ATM IV 33.4%，净 delta 敞口 3k shares
Top ΔOI: C 78 +44 ｜ C 83 +23 ｜ C 76 +20
仓位参考: Max Pain 76 ｜ Call Wall 80（+3.8%）（OI 86） ｜ Put Wall 74（-4.0%）（OI 17）
量化解读： 存量 Call 重｜ATM IV 33.4%｜历史 Rank 94%（近端代理）｜IV/RV 0.76×（近似）｜净 delta 敞口 正 2,766 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-18/GDX_evening.json