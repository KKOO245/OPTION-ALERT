# 期权晚报 2026-12-30（快照 18:03 ET）

📊 市场环境

SPY $729.61 ｜ QQQ $669.63
VIX 16.82 ↑8.2%（5D -3.0%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 44.4（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-30 23:02） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-31 72P ΔOI -2,207（距现价 -2.8%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## GDX---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
GDX: 今开 75.42 → 收盘 74.08（-1.8%） ｜ 今日高 75.89 ｜ 低 74.02 ｜ 昨收 75.25 → 收盘 74.08（-1.6%）
Target 等待验证: 3D 收盘涨跌 <= -0.02（3D） — PENDING（评估日 ≈ 2027-01-04，窗口结束前不做对错判定）

Options: P/C成交量 0.66 | OI比 0.91 | ATM IV 32.3% | Skew -10.3pp | Term 1.23 | ExpMove ±2.2%（近端） | Rank 21%
量化视角： IV 历史低位（Rank 21%，期权偏便宜）｜期限结构正常偏陡（Term 1.23）｜Put 保护异常便宜（Skew -10.3pp，Put IV < Call IV）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.66×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.91×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-31（1D）±2.2% ｜ 01-04（5D）±2.9% ｜ 01-06（7D）±3.9% ｜ 01-08（9D）±5.2%
   ⇒ IV–VIX Spread: +15.4pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -40,218,575 | GEX Change vs 上次快照 -31,678,564 | Flip: Primary Flip: 75.53（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 89%（带内） ｜ IV 有效性: VALID 450 / LOW 194 / INVALID 606
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 75.53（全链重定价，覆盖 89%）
Put Wall 74（弱结构｜现价高于该位 0.1%）
最近结构参考: Put Wall 74（现价高于该位 0.1%）
量化视角： 负 Gamma（4022万，无历史分位）｜负 Gamma 加深（3168万）｜现价位于 Flip 下方 1.92%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 74（Put Wall，弱结构）；上方 75（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 76（全链重定价，覆盖 89%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 83.0C — Vol 120 | 最新价 $0.50 | OI 7744→11756 (ΔOI +4012张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4012张（+51.8% vs前日OI），连续性待观察（方向未知）
01-29 76.5C — Vol 2,763 | 最新价 $3.05 | OI 12→2012 (ΔOI +2000张) | ΔOI/Volume 72.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2000张（+16666.7% vs前日OI），连续性待观察（方向未知）
量化视角： 2 个事件合计 ΔOI ≈ 6,012 张（Put 0 / Call 6,012），跨 2 个期限——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-31  C -3.2k / P -1.5k ｜ Activity HIGH ｜ 1D
01-04  C +32 / P +0.2k ｜ Activity HIGH ｜ 5D
01-06  C +44 / P +56 ｜ Activity HIGH ｜ 7D
01-08  C +2.4k / P +3.1k ｜ Activity HIGH ｜ 9D

📆 12-31 Forward Structure
存量OI: C 75.1k / P 28.7k，今日变化ΔOI: C -3.2k / P -1.5k，平值价格ATM: C $1.01 / P $0.66 ｜ ATM IV 43.9%，净 delta 敞口 8k shares
Top ΔOI: C 80 -3,471 ｜ P 72 -2,207 ｜ P 71 +245
仓位参考: Max Pain 77 ｜ Call Wall 78（+5.3%，弱）（OI 16.0k） ｜ Put Wall 75（+1.2%，弱）（OI 3.8k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 43.9%｜历史 Rank 21%（近端代理）｜IV/RV 1.30×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 8,336 股

📆 01-04 Forward Structure
存量OI: C 0.4k / P 0.8k，今日变化ΔOI: C +32 / P +0.2k，平值价格ATM: C $1.17 / P $0.95 ｜ ATM IV 31.7%，净 delta 敞口 -11k shares
Top ΔOI: P 75 +119 ｜ P 73 +29 ｜ P 70 +25
仓位参考: Max Pain 77 ｜ Put Wall 70（-5.5%，弱）（OI 0.2k）
量化解读： 存量 Put 重｜ATM IV 31.7%｜历史 Rank 21%（近端代理）｜IV/RV 0.94×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 11,174 股

📆 01-06 Forward Structure
存量OI: C 0.5k / P 0.1k，今日变化ΔOI: C +44 / P +56，平值价格ATM: C $1.65 / P $1.26 ｜ ATM IV 35.8%，净 delta 敞口 -2k shares
Top ΔOI: C 79 +31 ｜ P 74 +18 ｜ P 76 +16
仓位参考: Max Pain 76 ｜ Call Wall 76（+2.6%，弱）（OI 25） ｜ Put Wall 70（-5.5%，弱）（OI 22）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 35.8%｜历史 Rank 21%（近端代理）｜IV/RV 1.06×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 1,792 股

📆 01-08 Forward Structure
存量OI: C 10.3k / P 14.8k，今日变化ΔOI: C +2.4k / P +3.1k，平值价格ATM: C $2.10 / P $1.78 ｜ ATM IV 42.9%，净 delta 敞口 -33k shares
Top ΔOI: P 71 +2,236 ｜ C 78 +2,224 ｜ P 72 +306
仓位参考: Max Pain 78 ｜ Call Wall 78（+5.3%）（OI 2.5k） ｜ Put Wall 77（+3.9%，弱）（OI 2.6k）
量化解读： 存量 Put 重｜ATM IV 42.9%｜历史 Rank 21%（近端代理）｜IV/RV 1.27×（近似）｜净 delta 敞口 负 33,223 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location near_put_concentration | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 3 ｜ ? 1（? put_buy_confirmation）
验证状态: N=141 ｜ OOS Lift N/A ｜ CI 下界 N/A
历史验证卡（独立Episode）: 命中率 41.1%（95% CI 27.2%-55.0%） ｜ 同标的×月基率 39.1% ｜ 超额 +2.1pp
证据等级: 观察级：与基率不可区分（不可作为信号）
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，未达验证资格（N=141）：regimes=0 < 2；OOS Lift N/A < +5pp；95% CI 下界 N/A 未 > 0；OOS 不可计算（规则冻结后数据不足）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-30/GDX_evening.json