# 期权晨报 2026-12-30（快照 10:20 ET）

📊 市场环境

SPY $736.03 ｜ QQQ $672.80
VIX 15.56 ↑0.1%（5D -10.3%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 50.9（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-11-26 01:05） —— 已自动降级 ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览: 今日无重点项（机械检查 highlight_v1）


## XBI---YAHOO

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
XBI  昨收 154.72 → 今开 155.12（+0.3%） | 较昨收变动（含盘初走势） ｜ 今日高 155.70 ｜ 低 153.00

Options: P/C成交量 0.39 | OI比 1.64 | ATM IV 41.9% | Skew -13.6pp | Term 0.75 | ExpMove ±1.8%（近端） | Rank 86%
量化视角： IV 历史高位（Rank 86%，期权偏贵）｜期限结构倒挂（Term 0.75，近月 IV 高于远月）｜Put 保护异常便宜（Skew -13.6pp，Put IV < Call IV）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.39×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 1.64×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 12-31（1D）±1.8% ｜ 01-08（9D）±4.9% ｜ 01-15（16D）±4.9%
   ⇒ IV–VIX Spread: +26.3pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -18,075,305 | GEX Change vs 上次快照 -5,842,694 | Flip: Primary Flip: 158.24（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 94%（带内） ｜ IV 有效性: VALID 290 / LOW 147 / INVALID 37
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 158.24（全链重定价，覆盖 94%）
Put Wall 150（弱结构｜现价高于该位 2.6%）
最近结构参考: Put Wall 150（现价高于该位 2.6%）
量化视角： 负 Gamma（1808万，无历史分位）｜负 Gamma 加深（584万）｜现价位于 Flip 下方 2.76%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 150（Put Wall，弱结构）；上方 158（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 158（全链重定价，覆盖 94%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 140.0P — Vol 15 | 最新价 $0.28 | OI 4677→5678 (ΔOI +1001张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1001张（+21.4% vs前日OI），连续性待观察（方向未知）
12-31 152.0P — Vol 23 | 最新价 $0.45 | OI 142→301 (ΔOI +159张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增159张（+112.0% vs前日OI），值得跟踪（方向未知）
01-15 162.5C — Vol 21 | 最新价 $1.00 | OI 37→81 (ΔOI +44张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增44张（+118.9% vs前日OI），值得跟踪（方向未知）
01-15 164.0C — Vol 16 | 最新价 $0.83 | OI 9→51 (ΔOI +42张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增42张（+466.7% vs前日OI），值得跟踪（方向未知）
01-08 148.0P — Vol 15 | 最新价 $0.55 | OI 62→97 (ΔOI +35张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增35张（+56.5% vs前日OI），值得跟踪（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 1,281 张（Put 1,195 / Call 86），跨 3 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-31  C +21 / P +0.2k ｜ Activity MEDIUM △ ｜ 1D
01-08  C +11 / P +35 ｜ Activity LOW ｜ 9D
01-15  C +0.1k / P +0.9k ｜ Activity MEDIUM △ ｜ 16D
01-22  C +1 / P +4 ｜ Activity LOW ｜ 23D

📆 12-31 Forward Structure
存量OI: C 3.7k / P 6.1k，今日变化ΔOI: C +21 / P +0.2k，平值价格ATM: C $1.83 / P $0.86 ｜ ATM IV 41.9%，净 delta 敞口 -3k shares
Top ΔOI: P 152 +159 ｜ C 157 +12 ｜ C 157 +6
仓位参考: Max Pain 158 ｜ Call Wall 162（+5.3%，弱）（OI 0.5k） ｜ Put Wall 154（+0.1%，弱）（OI 1.0k）
量化解读： 存量 Put 重｜ATM IV 41.9%｜历史 Rank 86%（近端代理）｜IV/RV 1.90×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 2,964 股

01-08（Activity LOW）仓位参考: Max Pain 158 ｜ Call Wall 160（+4.0%）（OI 0.3k） ｜ Put Wall 152（-1.2%，弱）（OI 0.4k）

01-15（MEDIUM △）Top ΔOI: 140P +1,001 ｜ 151P -53
01-15（MEDIUM △）仓位参考: Max Pain 152 ｜ Put Wall 150（-2.5%，弱）（OI 7.8k）

01-22（Activity LOW）仓位参考: Max Pain 158 ｜ Call Wall 161（+4.6%，弱）（OI 88） ｜ Put Wall 151（-1.9%，弱）（OI 69）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 1（? put_buy_confirmation）
验证状态: N=141 ｜ OOS Lift N/A ｜ CI 下界 N/A
历史验证卡（独立Episode）: 命中率 41.1%（95% CI 27.2%-55.0%） ｜ 同标的×月基率 39.1% ｜ 超额 +2.1pp
证据等级: 观察级：与基率不可区分（不可作为信号）
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，未达验证资格（N=141）：regimes=0 < 2；OOS Lift N/A < +5pp；95% CI 下界 N/A 未 > 0；OOS 不可计算（规则冻结后数据不足）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-30/XBI_morning.json