# 期权晚报 2026-12-30（快照 18:03 ET）

📊 市场环境

SPY $729.61 ｜ QQQ $669.63
VIX 16.82 ↑8.2%（5D -3.0%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 44.4（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-11-23 15:15） —— 已自动降级 ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览: 今日无重点项（机械检查 highlight_v1）


## ISRG---YAHOO

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
ISRG: 今开 433.78 → 收盘 429.76（-0.9%） ｜ 今日高 435.84 ｜ 低 426.04 ｜ 昨收 432.49 → 收盘 429.76（-0.6%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2027-01-06，窗口结束前不做对错判定）

Options: P/C成交量 0.95 | OI比 0.93 | ATM IV 54.0% | Skew 8.0pp | Term 0.98 | ExpMove ±1.3%（近端） | Rank 88%
量化视角： IV 历史高位（Rank 88%，期权偏贵）｜期限结构正常（Term 0.98）｜保护溢价显著（Skew 8.0pp，Put 明显贵于 Call）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.95×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.93×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-31（1D）±1.3% ｜ 01-08（9D）±3.4% ｜ 01-15（16D）±6.8% ｜ 01-22（23D）±10.0%
   ⇒ IV–VIX Spread: +37.1pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) nan | GEX Change vs 上次快照 nan | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 待盘点 ｜ IV 有效性: VALID 270 / LOW 169 / INVALID 31
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: NO_CROSS
量化视角： 正 Gamma（nan万，无历史分位）｜GEX 变化（nan万）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 425（MaxPain，仅结算参考）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-29 425.0P — Vol 13 | 最新价 $15.69 | OI 118→155 (ΔOI +37张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增37张（+31.4% vs前日OI），值得跟踪（方向未知）
12-31 430.0P — Vol 8 | 最新价 $2.71 | OI 19→45 (ΔOI +26张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增26张（+136.8% vs前日OI），值得跟踪（方向未知）
01-22 460.0C — Vol 1 | 最新价 $10.35 | OI 111→123 (ΔOI +12张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: LOW | 完整度: HIGH
   ⇒ 净增12张（量数据缺失），以日内换手为主
01-15 437.5P — Vol 8 | 最新价 $13.80 | OI 17→24 (ΔOI +7张) | ΔOI/Volume 87.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7张（+41.2% vs前日OI），连续性待观察（方向未知）
01-29 470.0C — Vol 4 | 最新价 $7.93 | OI 7→12 (ΔOI +5张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增5张（+71.4% vs前日OI），值得跟踪（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 87 张（Put 70 / Call 17），跨 4 个期限｜近端保护（3 档，距现价 ≤5%，权利金合计约 $0M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-31  C +2 / P +24 ｜ Activity LOW ｜ 1D
01-08  C +32 / P +74 ｜ Activity HIGH ｜ 9D
01-15  C +42 / P +8 ｜ Activity LOW ｜ 16D
01-22  C +63 / P +3 ｜ Activity MEDIUM △ ｜ 23D

📆 12-31 Forward Structure
存量OI: C 1.5k / P 1.4k，今日变化ΔOI: C +2 / P +24，平值价格ATM: C $1.50 / P $4.27 ｜ ATM IV 54.0%，净 delta 敞口 668 shares
Top ΔOI: P 420 +24 ｜ P 460 -10
仓位参考: Max Pain 425 ｜ Call Wall 450（+4.7%，弱）（OI 0.2k） ｜ Put Wall 400（-6.9%）（OI 0.3k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 54.0%｜历史 Rank 88%（近端代理）｜IV/RV 2.08×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 668 股

📆 01-08 Forward Structure
存量OI: C 1.0k / P 0.4k，今日变化ΔOI: C +32 / P +74，平值价格ATM: C $7.00 / P $7.80 ｜ ATM IV 37.2%，净 delta 敞口 -1k shares
Top ΔOI: P 410 +51 ｜ C 445 +16 ｜ P 437 +10
仓位参考: Max Pain 420 ｜ Call Wall 445（+3.5%，弱）（OI 0.1k） ｜ Put Wall 410（-4.6%）（OI 60）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 37.2%｜历史 Rank 88%（近端代理）｜IV/RV 1.43×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 1,487 股

01-15（Activity LOW）仓位参考: Max Pain 430 ｜ Call Wall 430（+0.1%，弱）（OI 0.7k） ｜ Put Wall 395（-8.1%，弱）（OI 2.0k）

01-22（MEDIUM △）Top ΔOI: 440C +24 ｜ 430C +21
01-22（MEDIUM △）仓位参考: Max Pain 440 ｜ Call Wall 440（+2.4%，弱）（OI 0.2k） ｜ Put Wall 440（+2.4%，弱）（OI 0.5k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime DOWN | Location ? | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 0
验证状态: N=135 ｜ OOS Lift N/A ｜ CI 下界 N/A
历史验证卡（独立Episode）: 命中率 31.1%（95% CI 22.1%-40.1%） ｜ 同标的×月基率 23.4% ｜ 超额 +7.7pp
证据等级: 观察级：与基率不可区分（不可作为信号）
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，未达验证资格（N=135）：regimes=0 < 2；OOS Lift N/A < +5pp；95% CI 下界 N/A 未 > 0；OOS 不可计算（规则冻结后数据不足）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-30/ISRG_evening.json