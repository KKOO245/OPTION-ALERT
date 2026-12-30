# 期权晚报 2026-12-30（快照 18:03 ET）

📊 市场环境

SPY $729.61 ｜ QQQ $669.63
VIX 16.82 ↑8.2%（5D -3.0%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 44.4（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-30 23:03） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 01-22 90C ΔOI +77（距现价 +2.0%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## NBIS---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
NBIS: 今开 91.47 → 收盘 88.20（-3.6%） ｜ 今日高 92.55 ｜ 低 87.20 ｜ 昨收 91.11 → 收盘 88.20（-3.2%）
Target 等待验证: 3D 收盘涨跌 <= -0.02（3D） — PENDING（评估日 ≈ 2027-01-04，窗口结束前不做对错判定）

Options: P/C成交量 1.15 | OI比 0.66 | ATM IV 83.5% | Skew -5.4pp | Term 1.09 | ExpMove ±3.7%（近端） | Rank 14%
量化视角： IV 历史低位（Rank 14%，期权偏便宜）｜期限结构正常（Term 1.09）｜Put 保护异常便宜（Skew -5.4pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.66）——观察点，非方向信号
   ⇒ Put/Call Volume: 1.15×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.66×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-31（1D）±3.7% ｜ 01-08（9D）±10.7% ｜ 01-15（16D）±14.9% ｜ 01-22（23D）±18.4%
   ⇒ IV–VIX Spread: +66.7pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -5,707,864 | GEX Change vs 上次快照 -5,481,829 | Flip: Primary Flip: 90.47（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 373 / LOW 126 / INVALID 175
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 90.47（全链重定价，覆盖 99%）
最近结构参考: Flip 90（现价低于该位 2.5%）
量化视角： 负 Gamma（571万，无历史分位）｜负 Gamma 加深（548万）｜现价位于 Flip 下方 2.51%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 95（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 90（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-08 105.0C — Vol 1,828 | 最新价 $1.10 | OI 2006→5917 (ΔOI +3911张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3911张（+195.0% vs前日OI），连续性待观察（方向未知）
12-31 100.0C — Vol 4,565 | 最新价 $0.23 | OI 6073→8024 (ΔOI +1951张) | ΔOI/Volume 42.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1951张（+32.1% vs前日OI），连续性待观察（方向未知）
12-31 92.0C — Vol 680 | 最新价 $1.91 | OI 135→1212 (ΔOI +1077张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1077张（+797.8% vs前日OI），连续性待观察（方向未知）
12-31 80.0P — Vol 76 | 最新价 $0.09 | OI 6039→6681 (ΔOI +642张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增642张（+10.6% vs前日OI），值得跟踪（方向未知）
01-15 120.0C — Vol 483 | 最新价 $0.73 | OI 5101→5743 (ΔOI +642张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增642张（+12.6% vs前日OI），值得跟踪（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 8,223 张（Put 642 / Call 7,581），跨 3 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-31  C +3.7k / P +1.0k ｜ Activity HIGH ｜ 1D
01-08  C +0.7k / P +1.1k ｜ Activity HIGH ｜ 9D
01-15  C +0.6k / P -4.5k ｜ Activity MEDIUM △ ｜ 16D
01-22  C +0.5k / P +70 ｜ Activity HIGH ｜ 23D

📆 12-31 Forward Structure
存量OI: C 56.8k / P 37.3k，今日变化ΔOI: C +3.7k / P +1.0k，平值价格ATM: C $1.74 / P $1.51 ｜ ATM IV 83.5%，净 delta 敞口 -21k shares
Top ΔOI: P 95 +500 ｜ C 96 +452
仓位参考: Max Pain 95 ｜ Call Wall 95（+7.7%，弱）（OI 2.9k） ｜ Put Wall 95（+7.7%，弱）（OI 6.9k）
量化解读： 存量 Call 重｜ATM IV 83.5%｜历史 Rank 14%（近端代理）｜IV/RV 0.87×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 21,242 股

📆 01-08 Forward Structure
存量OI: C 22.3k / P 9.6k，今日变化ΔOI: C +0.7k / P +1.1k，平值价格ATM: C $4.86 / P $4.55 ｜ ATM IV 85.7%，净 delta 敞口 -19k shares
Top ΔOI: C 105 -1,109 ｜ C 99 +555 ｜ P 80 +362
仓位参考: Max Pain 95 ｜ Put Wall 80（-9.3%，弱）（OI 1.7k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 85.7%｜历史 Rank 14%（近端代理）｜IV/RV 0.90×（近似）｜净 delta 敞口 负 18,636 股

01-15（MEDIUM △）Top ΔOI: 150P -2,302 ｜ 200P -1,610
01-15（MEDIUM △）仓位参考: Max Pain 100 ｜ Call Wall 80（-9.3%，弱）（OI 6.1k） ｜ Put Wall 80（-9.3%，弱）（OI 11.9k）

📆 01-22 Forward Structure
存量OI: C 3.8k / P 5.2k，今日变化ΔOI: C +0.5k / P +70，平值价格ATM: C $7.25 / P $9.00 ｜ ATM IV 88.5%，净 delta 敞口 12k shares
Top ΔOI: C 105 +567 ｜ P 95 +100 ｜ C 90 +77
仓位参考: Max Pain 100 ｜ Call Wall 90（+2.0%，弱）（OI 0.3k） ｜ Put Wall 80（-9.3%，弱）（OI 0.8k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 88.5%｜历史 Rank 14%（近端代理）｜IV/RV 0.93×（近似）｜净 delta 敞口 正 12,008 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 3 ｜ ? 1（? put_buy_confirmation）
验证状态: N=141 ｜ OOS Lift N/A ｜ CI 下界 N/A
历史验证卡（独立Episode）: 命中率 41.1%（95% CI 27.2%-55.0%） ｜ 同标的×月基率 39.1% ｜ 超额 +2.1pp
证据等级: 观察级：与基率不可区分（不可作为信号）
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，未达验证资格（N=141）：regimes=0 < 2；OOS Lift N/A < +5pp；95% CI 下界 N/A 未 > 0；OOS 不可计算（规则冻结后数据不足）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-30/NBIS_evening.json