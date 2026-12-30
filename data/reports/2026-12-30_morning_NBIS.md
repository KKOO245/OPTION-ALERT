# 期权晨报 2026-12-30（快照 10:20 ET）

📊 市场环境

SPY $736.03 ｜ QQQ $672.80
VIX 15.56 ↑0.1%（5D -10.3%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 50.9（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-30 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览: 今日无重点项（机械检查 highlight_v1）


## NBIS---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
NBIS  昨收 91.11 → 今开 91.47（+0.4%） | 较昨收变动（含盘初走势） ｜ 今日高 92.55 ｜ 低 89.33

Options: P/C成交量 0.63 | OI比 0.66 | ATM IV 90.5% | Skew -1.8pp | Term 0.97 | ExpMove ±4.3%（近端） | Rank 26%
量化视角： IV 中性（Rank 26%）｜期限结构正常（Term 0.97）｜Put 保护异常便宜（Skew -1.8pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.66）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.63×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.66×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-31（1D）±4.3% ｜ 01-08（9D）±10.9% ｜ 01-15（16D）±14.2% ｜ 01-22（23D）±18.2%
   ⇒ IV–VIX Spread: +74.9pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -226,035 | GEX Change vs 上次快照 2,806,113 | Flip: Primary Flip: 91.29（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 389 / LOW 118 / INVALID 167
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 91.29（全链重定价，覆盖 99%）
Call Wall 100（弱结构｜现价低于该位 8.8%）
最近结构参考: Flip 91（现价低于该位 0.1%）
量化视角： 负 Gamma（23万，无历史分位）｜负 Gamma 缓解（+281万）｜现价位于 Flip 下方 0.10%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 95（MaxPain，仅结算参考） / 100（Call Wall，弱结构）。
• Gamma 区域：切换参考 91（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 95.0C — Vol 2,150 | 最新价 $5.30 | OI 5002→5968 (ΔOI +966张) | ΔOI/Volume 44.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增966张（+19.3% vs前日OI），连续性待观察（方向未知）
12-31 100.0C — Vol 4,565 | 最新价 $0.23 | OI 8024→8963 (ΔOI +939张) | ΔOI/Volume 20.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增939张（+11.7% vs前日OI），连续性待观察（方向未知）
01-29 75.0P — Vol 864 | 最新价 $2.90 | OI 421→1026 (ΔOI +605张) | ΔOI/Volume 70.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增605张（+143.7% vs前日OI），连续性待观察（方向未知）
01-22 105.0C — Vol 644 | 最新价 $3.45 | OI 94→661 (ΔOI +567张) | ΔOI/Volume 88.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增567张（+603.2% vs前日OI），连续性待观察（方向未知）
01-08 99.0C — Vol 663 | 最新价 $2.21 | OI 33→588 (ΔOI +555张) | ΔOI/Volume 83.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增555张（+1681.8% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 3,632 张（Put 605 / Call 3,027），跨 5 个期限｜有实质成本保护 1 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-31  C +3.7k / P +1.0k ｜ Activity HIGH ｜ 1D
01-08  C +0.7k / P +1.1k ｜ Activity HIGH ｜ 9D
01-15  C +0.6k / P -4.5k ｜ Activity HIGH ｜ 16D
01-22  C +0.5k / P +70 ｜ Activity MEDIUM △ ｜ 23D

📆 12-31 Forward Structure
存量OI: C 56.8k / P 37.3k，今日变化ΔOI: C +3.7k / P +1.0k，平值价格ATM: C $2.07 / P $1.84 ｜ ATM IV 90.5%，净 delta 敞口 45k shares
Top ΔOI: C 100 +939 ｜ P 95 +500 ｜ C 96 +452
仓位参考: Max Pain 95 ｜ Call Wall 100（+9.6%）（OI 9.0k） ｜ Put Wall 95（+4.2%，弱）（OI 6.9k）
量化解读： 存量 Call 重｜ATM IV 90.5%｜历史 Rank 26%（近端代理）｜IV/RV 0.95×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 45,356 股

📆 01-08 Forward Structure
存量OI: C 22.3k / P 9.6k，今日变化ΔOI: C +0.7k / P +1.1k，平值价格ATM: C $5.29 / P $4.64 ｜ ATM IV 86.4%，净 delta 敞口 -4k shares
Top ΔOI: C 105 -1,109 ｜ C 99 +555
仓位参考: Max Pain 95 ｜ Call Wall 100（+9.6%，弱）（OI 1.2k） ｜ Put Wall 90（-1.3%，弱）（OI 1.1k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 86.4%｜历史 Rank 26%（近端代理）｜IV/RV 0.90×（近似）｜净 delta 敞口 负 4,218 股

📆 01-15 Forward Structure
存量OI: C 282.8k / P 231.6k，今日变化ΔOI: C +0.6k / P -4.5k，平值价格ATM: C $6.85 / P $6.12 ｜ ATM IV 88.1%，净 delta 敞口 597k shares
Top ΔOI: P 150 -2,302 ｜ P 200 -1,610 ｜ P 155 -1,300
仓位参考: Max Pain 100 ｜ Call Wall 100（+9.6%，弱）（OI 11.0k） ｜ Put Wall 100（+9.6%，弱）（OI 10.3k）
量化解读： 存量 Call 重｜ATM IV 88.1%｜历史 Rank 26%（近端代理）｜IV/RV 0.92×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 597,037 股

01-22（MEDIUM △）Top ΔOI: 105C +567 ｜ 95P +100
01-22（MEDIUM △）仓位参考: Max Pain 100 ｜ Call Wall 100（+9.6%，弱）（OI 0.3k） ｜ Put Wall 90（-1.3%，弱）（OI 0.6k）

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

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-30/NBIS_morning.json