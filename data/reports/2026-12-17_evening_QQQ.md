# 期权晚报 2026-12-17（快照 16:40 ET）

📊 市场环境

SPY $719.14 ｜ QQQ $667.39
VIX 20.38 ↓14.3%（5D -22.3%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 32.0（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-17 21:39） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周四 12-17 08:30　【高】新屋开工　预测 1.254 ｜ 实际 1.191 ｜ 前值 1.282　✅ 今日已公布
- 周四 12-17 08:30　【高】建筑许可 Prel　预测 1.31 ｜ 实际 1.191 ｜ 前值 1.295　✅ 今日已公布

🔍 重点速览
🟡 **事件差分**: 12-18 ATM IV 32.2% vs 12-21 22.1%（差 +10.2pp）
   ⇒ 覆盖事件的期限隐含波动相对相邻期限偏高（观察，非因果）
🟡 **近现价集中开仓**: 12-18 680C ΔOI -6,311（距现价 +1.9%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## QQQ---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
QQQ: 今开 650.73 → 收盘 667.39（+2.6%） ｜ 今日高 667.68 ｜ 低 650.19 ｜ 昨收 638.94 → 收盘 667.39（+4.5%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-24，窗口结束前不做对错判定）

Options: P/C成交量 1.11 | OI比 1.11 | ATM IV 48.5% | Skew 4.9pp | Term 0.50 | ExpMove ±1.4%（近端） | Rank 97%
量化视角： IV 历史高位（Rank 97%，期权偏贵）｜期限结构倒挂（Term 0.50，近月 IV 高于远月）｜保护溢价中性（Skew 4.9pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 1.11×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 1.11×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量接近均衡
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 94% ｜ P/C OI(近端) 10%
量化视角的组合解读： Gamma 异常偏正（GEX 分位 94%）｜近端持仓结构中性（P/C OI 分位 10%）——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-18（1D）±1.4% ｜ 12-21（4D）±2.0% ｜ 12-22（5D）±2.4% ｜ 12-23（6D）±2.5%
   ⇒ IV–VIX Spread: +28.1pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 662,394,968 | GEX Change vs 上次快照 397,884,231 | Flip: Primary Flip: 654.79（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 95%（带内） ｜ IV 有效性: VALID 2898 / LOW 659 / INVALID 2727
结构观察区: Primary Flip 654.79（全链重定价，覆盖 95%）
最近结构参考: Flip 655（现价高于该位 1.9%）
量化视角： 正 Gamma（6.62亿，历史分位偏正区，比 94% 的交易日更正）｜正 Gamma 增强（+3.98亿）｜现价位于 Flip 上方 1.92%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 638（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 655（全链重定价，覆盖 95%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 650.0C — Vol 5,181 | 最新价 $28.21 | OI 15842→24845 (ΔOI +9003张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9003张（+56.8% vs前日OI），连续性待观察（方向未知）
01-15 620.0C — Vol 44 | 最新价 $52.50 | OI 4196→12364 (ΔOI +8168张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8168张（+194.7% vs前日OI），连续性待观察（方向未知）
12-21 500.0P — Vol 47 | 最新价 $0.01 | OI 6459→13813 (ΔOI +7354张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7354张（+113.9% vs前日OI），连续性待观察（方向未知）
12-18 609.0P — Vol 960 | 最新价 $0.07 | OI 1151→7769 (ΔOI +6618张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6618张（+575.0% vs前日OI），连续性待观察（方向未知）
量化视角： 4 个事件合计 ΔOI ≈ 31,143 张（Put 13,972 / Call 17,171），跨 3 个期限｜远端彩票/名义（1 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-18  C +16.7k / P +21.3k ｜ Activity MEDIUM △ ｜ 1D
12-21  C +14.0k / P +37.2k ｜ Activity HIGH ｜ 4D
12-22  C +16.5k / P +7.7k ｜ Activity HIGH ｜ 5D
12-23  C +4.4k / P +5.2k ｜ Activity HIGH ｜ 6D

📆 12-18 Forward Structure
存量OI: C 2123.8k / P 1760.6k，今日变化ΔOI: C +16.7k / P +21.3k，平值价格ATM: C $3.53 / P $5.66 ｜ ATM IV 32.2%，净 delta 敞口 1.2M shares
Top ΔOI: P 609 +6,618 ｜ C 680 -6,311 ｜ C 677 +4,888
仓位参考: Max Pain 650 ｜ Call Wall 680（+1.9%，弱）（OI 96.7k） ｜ Put Wall 650（-2.6%，弱）（OI 51.2k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 32.2%｜历史 Rank 97%（近端代理）｜IV/RV 1.19×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 1,204,975 股

📆 12-21 Forward Structure
存量OI: C 40.3k / P 107.5k，今日变化ΔOI: C +14.0k / P +37.2k，平值价格ATM: C $4.95 / P $8.30 ｜ ATM IV 22.1%，净 delta 敞口 929k shares
Top ΔOI: C 650 +5,941 ｜ P 612 +3,669
仓位参考: Max Pain 645 ｜ Call Wall 650（-2.6%）（OI 7.8k）
量化解读： 存量 Put 重｜ATM IV 22.1%｜历史 Rank 97%（近端代理）｜IV/RV 0.81×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 928,997 股

📆 12-22 Forward Structure
存量OI: C 33.7k / P 51.0k，今日变化ΔOI: C +16.5k / P +7.7k，平值价格ATM: C $6.42 / P $9.33 ｜ ATM IV 23.6%，净 delta 敞口 977k shares
Top ΔOI: C 650 +3,488 ｜ C 654 +2,840
仓位参考: Max Pain 638 ｜ Call Wall 650（-2.6%）（OI 5.1k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 23.6%｜历史 Rank 97%（近端代理）｜IV/RV 0.87×（近似）｜净 delta 敞口 正 976,576 股

📆 12-23 Forward Structure
存量OI: C 28.3k / P 22.7k，今日变化ΔOI: C +4.4k / P +5.2k，平值价格ATM: C $7.55 / P $9.37 ｜ ATM IV 24.1%，净 delta 敞口 202k shares
Top ΔOI: P 615 +890 ｜ C 662 +722 ｜ P 634 +335
仓位参考: Max Pain 640 ｜ Call Wall 680（+1.9%，弱）（OI 4.8k） ｜ Put Wall 650（-2.6%，弱）（OI 1.0k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 24.1%｜历史 Rank 97%（近端代理）｜IV/RV 0.89×（近似）｜净 delta 敞口 正 201,583 股

📅 事件差分（观察，非因果）: 12-18（1D）ATM IV 32.2% vs 12-21 22.1%（差 +10.2pp）——覆盖 新屋开工、建筑许可 Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-17/QQQ_evening.json