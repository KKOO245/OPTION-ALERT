# 期权晨报 2026-12-17（快照 10:20 ET）

📊 市场环境

SPY $716.39 ｜ QQQ $662.86
VIX 21.35 ↓10.2%（5D -18.6%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 31.6（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-17 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周四 12-17 08:30　【高】新屋开工　预测 1.254 ｜ 实际 1.191 ｜ 前值 1.282　✅ 今日已公布
- 周四 12-17 08:30　【高】建筑许可 Prel　预测 1.31 ｜ 实际 1.191 ｜ 前值 1.295　✅ 今日已公布

🔍 重点速览
🔴 **事件差分**: 12-18（1D）ATM IV 85.0% vs 12-21 50.4%（差 +34.6pp），覆盖 新屋开工、建筑许可 Prel
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-18 145P ΔOI +20,467（距现价 -3.9%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SPCX---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SPCX  昨收 147.21 → 今开 148.55（+0.9%） | 较昨收变动（含盘初走势） ｜ 今日高 151.10 ｜ 低 145.71

Options: P/C成交量 0.41 | OI比 0.95 | ATM IV 85.0% | Skew 5.3pp | Term 0.64 | ExpMove ±0.0%（近端） | Rank 92%
量化视角： IV 历史高位（Rank 92%，期权偏贵）｜期限结构倒挂（Term 0.64，近月 IV 高于远月）｜保护溢价中性（Skew 5.3pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.41×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.95×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-18（1D）±0.0% ｜ 12-21（4D）±4.3% ｜ 12-23（6D）±5.6% ｜ 12-24（7D）±0.0%
   ⇒ IV–VIX Spread: +63.6pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 184,878,356 | GEX Change vs 上次快照 56,147,490 | Flip: Primary Flip: 142.31（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 98%（带内） ｜ IV 有效性: VALID 677 / LOW 183 / INVALID 1538
结构观察区: Primary Flip 142.31（全链重定价，覆盖 98%）
Call Wall 155（弱结构｜现价低于该位 2.7%）
最近结构参考: Call Wall 155（现价低于该位 2.7%）
量化视角： 正 Gamma（1.85亿，无历史分位）｜正 Gamma 增强（+5615万）｜现价位于 Flip 上方 6.00%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 145（MaxPain，仅结算参考）；上方 155（Call Wall，弱结构）。
• Gamma 区域：切换参考 142（全链重定价，覆盖 98%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 145.0P — Vol 36,483 | 最新价 $2.15 | OI 17106→37573 (ΔOI +20467张) | ΔOI/Volume 56.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增20467张（+119.7% vs前日OI），连续性待观察（方向未知）
01-15 135.0P — Vol 13,827 | 最新价 $3.70 | OI 14344→24332 (ΔOI +9988张) | ΔOI/Volume 72.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9988张（+69.6% vs前日OI），连续性待观察（方向未知）
12-18 157.5C — Vol 17,933 | 最新价 $0.32 | OI 14693→23408 (ΔOI +8715张) | ΔOI/Volume 48.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8715张（+59.3% vs前日OI），连续性待观察（方向未知）
12-18 90.0P — Vol 8,562 | 最新价 $0.01 | OI 11059→17629 (ΔOI +6570张) | ΔOI/Volume 76.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6570张（+59.4% vs前日OI），连续性待观察（方向未知）
01-15 130.0P — Vol 9,722 | 最新价 $2.55 | OI 25917→32281 (ΔOI +6364张) | ΔOI/Volume 65.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6364张（+24.6% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 52,104 张（Put 43,389 / Call 8,715），跨 2 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $10M，买/卖方向不可观测）｜远端彩票/名义（3 档，距现价 >10%，价 ≤$0.05）｜多期限 Put 集中加仓呈尾部对冲特征（买/卖方向不可观测）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-18  C +26.4k / P +30.5k ｜ Activity HIGH ｜ 1D
12-21  C +5.2k / P +3.1k ｜ Activity HIGH ｜ 4D
12-23  C +1.9k / P +2.7k ｜ Activity HIGH ｜ 6D
12-24  C +2.6k / P +5.7k ｜ Activity HIGH ｜ 7D

📆 12-18 Forward Structure
存量OI: C 722.4k / P 682.9k，今日变化ΔOI: C +26.4k / P +30.5k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 85.0%，净 delta 敞口 672k shares
Top ΔOI: P 145 +20,467 ｜ C 157 +8,715
仓位参考: Max Pain 145 ｜ Call Wall 160（+6.1%，弱）（OI 58.3k） ｜ Put Wall 145（-3.9%，弱）（OI 37.6k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 85.0%｜历史 Rank 92%（近端代理）｜IV/RV 2.24×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 671,515 股

📆 12-21 Forward Structure
存量OI: C 44.8k / P 11.1k，今日变化ΔOI: C +5.2k / P +3.1k，平值价格ATM: C $3.73 / P $2.82 ｜ ATM IV 50.4%，净 delta 敞口 155k shares
Top ΔOI: C 152 +1,469 ｜ C 160 +1,074 ｜ C 150 +502
仓位参考: Max Pain 139 ｜ Call Wall 155（+2.8%）（OI 20.8k） ｜ Put Wall 144（-4.5%，弱）（OI 0.9k）
量化解读： 存量 Call 重｜ATM IV 50.4%｜历史 Rank 92%（近端代理）｜IV/RV 1.33×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 155,118 股

📆 12-23 Forward Structure
存量OI: C 6.6k / P 12.7k，今日变化ΔOI: C +1.9k / P +2.7k，平值价格ATM: C $4.57 / P $3.85 ｜ ATM IV 52.6%，净 delta 敞口 42k shares
Top ΔOI: P 134 +1,016 ｜ C 155 +432 ｜ P 140 +234
仓位参考: Max Pain 148 ｜ Call Wall 155（+2.8%，弱）（OI 1.0k） ｜ Put Wall 145（-3.9%）（OI 4.8k）
量化解读： 存量 Put 重｜ATM IV 52.6%｜历史 Rank 92%（近端代理）｜IV/RV 1.39×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 41,557 股

📆 12-24 Forward Structure
存量OI: C 80.3k / P 45.7k，今日变化ΔOI: C +2.6k / P +5.7k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 72.9%，净 delta 敞口 29k shares
Top ΔOI: P 137 +1,077 ｜ P 142 +554
仓位参考: Max Pain 140 ｜ Call Wall 160（+6.1%，弱）（OI 11.9k） ｜ Put Wall 140（-7.2%）（OI 8.5k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 72.9%｜历史 Rank 92%（近端代理）｜IV/RV 1.92×（近似）｜净 delta 敞口 正 28,975 股

📅 事件差分（观察，非因果）: 12-18（1D）ATM IV 85.0% vs 12-21 50.4%（差 +34.6pp）——覆盖 新屋开工、建筑许可 Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-17/SPCX_morning.json