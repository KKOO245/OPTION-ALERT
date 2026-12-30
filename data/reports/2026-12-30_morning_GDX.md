# 期权晨报 2026-12-30（快照 10:20 ET）

📊 市场环境

SPY $736.03 ｜ QQQ $673.07
VIX 15.56 ↑0.1%（5D -10.3%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 50.9（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-30 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-31 72P ΔOI -2,207（距现价 -4.8%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## GDX---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
GDX  昨收 75.25 → 今开 75.42（+0.2%） | 较昨收变动（含盘初走势） ｜ 今日高 75.89 ｜ 低 75.25

Options: P/C成交量 0.30 | OI比 0.91 | ATM IV 40.0% | Skew -0.4pp | Term 0.97 | ExpMove ±2.2%（近端） | Rank 53%
量化视角： IV 中性（Rank 53%）｜期限结构正常（Term 0.97）｜Put 保护异常便宜（Skew -0.4pp，Put IV < Call IV）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.30×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.91×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-31（1D）±2.2% ｜ 01-04（5D）±3.1% ｜ 01-06（7D）±4.4% ｜ 01-08（9D）±5.0%
   ⇒ IV–VIX Spread: +24.4pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -8,540,011 | GEX Change vs 上次快照 11,290,865 | Flip: Primary Flip: 75.88（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 97%（带内） ｜ IV 有效性: VALID 476 / LOW 197 / INVALID 577
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 75.88（全链重定价，覆盖 97%）
Put Wall 74（弱结构｜现价高于该位 2.2%） | Call Wall 80（现价低于该位 5.4%）
最近结构参考: Flip 76（现价低于该位 0.3%）
量化视角： 负 Gamma（854万，无历史分位）｜负 Gamma 缓解（+1129万）｜现价位于 Flip 下方 0.32%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 74（Put Wall，弱结构） / 75（MaxPain，仅结算参考）；上方 80（Call Wall）。
• Gamma 区域：切换参考 76（全链重定价，覆盖 97%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-29 76.5C — Vol 2,763 | 最新价 $3.05 | OI 2012→4547 (ΔOI +2535张) | ΔOI/Volume 91.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2535张（+126.0% vs前日OI），连续性待观察（方向未知）
01-08 71.0P — Vol 2,237 | 最新价 $0.48 | OI 18→2254 (ΔOI +2236张) | ΔOI/Volume 100.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2236张（+12422.2% vs前日OI），连续性待观察（方向未知）
01-08 78.0C — Vol 2,240 | 最新价 $0.98 | OI 259→2483 (ΔOI +2224张) | ΔOI/Volume 99.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2224张（+858.7% vs前日OI），连续性待观察（方向未知）
12-30 78.0C — Vol 756 | 最新价 $0.07 | OI 966→1682 (ΔOI +716张) | ΔOI/Volume 94.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增716张（+74.1% vs前日OI），连续性待观察（方向未知）
12-30 73.0P — Vol 852 | 最新价 $0.05 | OI 2331→3020 (ΔOI +689张) | ΔOI/Volume 80.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增689张（+29.6% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 8,400 张（Put 2,925 / Call 5,475），跨 3 个期限｜彩票/名义 1 档（价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 5.7k / P 5.2k，今日成交量: C 0.7k / P 1.1k，平值价格ATM: C $0.20 / P $0.51 ｜ ATM IV 40.0%，预期波动 ±0.9%，Max Pain 75
Top ΔOI: C 78 +716 ｜ P 73 +689 ｜ P 74 +137

📆 Forward Expiration Structure

12-31  C -3.2k / P -1.5k ｜ Activity MEDIUM △ ｜ 1D
01-04  C +32 / P +0.2k ｜ Activity MEDIUM △ ｜ 5D
01-06  C +44 / P +56 ｜ Activity MEDIUM △ ｜ 7D
01-08  C +2.4k / P +3.1k ｜ Activity HIGH ｜ 9D

📆 12-31 Forward Structure
存量OI: C 75.1k / P 28.7k，今日变化ΔOI: C -3.2k / P -1.5k，平值价格ATM: C $0.72 / P $0.97 ｜ ATM IV 44.8%，净 delta 敞口 5k shares
Top ΔOI: C 80 -3,471 ｜ P 72 -2,207 ｜ P 71 +245
仓位参考: Max Pain 77 ｜ Call Wall 80（+5.8%，弱）（OI 17.9k） ｜ Put Wall 75（-0.8%，弱）（OI 3.8k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 44.8%｜历史 Rank 53%（近端代理）｜IV/RV 1.33×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 5,183 股

01-04（MEDIUM △）Top ΔOI: 75P +119 ｜ 73P +29
01-04（MEDIUM △）仓位参考: Max Pain 77 ｜ Call Wall 80（+5.8%）（OI 0.2k） ｜ Put Wall 72（-4.8%，弱）（OI 0.2k）

01-06（MEDIUM △）Top ΔOI: 79C +31 ｜ 74P +18
01-06（MEDIUM △）仓位参考: Max Pain 76 ｜ Call Wall 79（+4.4%，弱）（OI 61） ｜ Put Wall 74（-2.2%，弱）（OI 18）

📆 01-08 Forward Structure
存量OI: C 10.3k / P 14.8k，今日变化ΔOI: C +2.4k / P +3.1k，平值价格ATM: C $1.98 / P $1.84 ｜ ATM IV 39.2%，净 delta 敞口 21k shares
Top ΔOI: P 71 +2,236 ｜ C 78 +2,224 ｜ P 72 +306
仓位参考: Max Pain 78 ｜ Call Wall 78（+3.1%）（OI 2.5k） ｜ Put Wall 77（+1.8%，弱）（OI 2.6k）
量化解读： 存量 Put 重｜ATM IV 39.2%｜历史 Rank 53%（近端代理）｜IV/RV 1.16×（近似）｜净 delta 敞口 正 20,640 股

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

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-30/GDX_morning.json