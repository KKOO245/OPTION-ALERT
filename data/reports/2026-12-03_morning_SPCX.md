# 期权晨报 2026-12-03（快照 11:10 ET）

📊 市场环境

SPY $739.34 ｜ QQQ $672.16
VIX 19.11 ↑4.0%（5D -28.7%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 47.2（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据来源：全部更新自 2026-12-03

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周四 12-03 10:00　【高】ISM 非制造业 PMI　预测 54.5 ｜ 实际 55.8 ｜ 前值 54.5　✅ 今日已公布
- 周五 12-04 08:30　【高】Non Farm Payrolls　预测 90 ｜ 实际 待公布 ｜ 前值 165
- 周五 12-04 08:30　【高】失业率　预测 4.1 ｜ 实际 待公布 ｜ 前值 4.1
- 周五 12-04 10:00　【高】密歇根消费者信心 Consumer Sentiment Prel　预测 53 ｜ 实际 待公布 ｜ 前值 51

🔍 重点速览
🔴 **事件差分**: 12-04（1D）ATM IV 112.5% vs 12-07 45.8%（差 +66.7pp），覆盖 ISM 非制造业 PMI、Non Farm Payrolls、失业率、密歇根消费者信心 Consumer Sentiment Prel
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-04 145C ΔOI +3,608（距现价 +3.9%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SPCX

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SPCX  昨收 139.87 → 今开 138.46（-1.0%） | 较昨收变动（含盘初走势） ｜ 今日高 140.75 ｜ 低 137.93

Options: P/C成交量 0.56 | OI比 0.68 | ATM IV 87.2% | Skew 2.2pp | Term 0.63 | ExpMove ±0.0%（近端） | Rank 93%
量化视角： IV 历史高位（Rank 93%，期权偏贵）｜期限结构倒挂（Term 0.63，近月 IV 高于远月）｜保护溢价中性（Skew 2.2pp）｜存量 Call 偏重（OI比 0.68）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.56×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.68×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-04（1D）±0.0% ｜ 12-07（4D）±4.1% ｜ 12-09（6D）±5.5% ｜ 12-11（8D）±0.0%
   ⇒ IV–VIX Spread: +68.1pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 108,974,970 | GEX Change vs 上次快照 3,288,084 | Flip: Primary Flip: 132.97（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 98%（带内） ｜ IV 有效性: VALID 648 / LOW 216 / INVALID 1122
结构观察区: Primary Flip 132.97（全链重定价，覆盖 98%）
Call Wall 150（弱结构｜现价低于该位 6.9%）
最近结构参考: Flip 133（现价高于该位 5.0%）
量化视角： 正 Gamma（1.09亿，无历史分位）｜正 Gamma 增强（+329万）｜现价位于 Flip 上方 4.98%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 135（MaxPain，仅结算参考）；上方 150（Call Wall，弱结构）。
• Gamma 区域：切换参考 133（全链重定价，覆盖 98%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 80.0P — Vol 12,029 | 最新价 $0.03 | OI 6672→16283 (ΔOI +9611张) | ΔOI/Volume 79.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9611张（+144.1% vs前日OI），连续性待观察（方向未知）
12-04 145.0C — Vol 9,548 | 最新价 $0.61 | OI 13723→17331 (ΔOI +3608张) | ΔOI/Volume 37.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3608张（+26.3% vs前日OI），连续性待观察（方向未知）
12-04 140.0C — Vol 19,615 | 最新价 $2.30 | OI 17678→19986 (ΔOI +2308张) | ΔOI/Volume 11.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2308张（+13.1% vs前日OI），连续性待观察（方向未知）
12-11 145.0C — Vol 3,437 | 最新价 $2.55 | OI 12162→14301 (ΔOI +2139张) | ΔOI/Volume 62.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2139张（+17.6% vs前日OI），连续性待观察（方向未知）
12-04 135.0P — Vol 5,347 | 最新价 $0.78 | OI 4786→6922 (ΔOI +2136张) | ΔOI/Volume 40.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2136张（+44.6% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 19,802 张（Put 11,747 / Call 8,055），跨 3 个期限｜远端彩票/名义（1 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-04  C +17.5k / P +20.1k ｜ Activity HIGH ｜ 1D
12-07  C +3.4k / P +1.9k ｜ Activity HIGH ｜ 4D
12-09  C +4.0k / P +1.6k ｜ Activity HIGH ｜ 6D
12-11  C +5.7k / P +2.7k ｜ Activity HIGH ｜ 8D

📆 12-04 Forward Structure
存量OI: C 241.5k / P 164.9k，今日变化ΔOI: C +17.5k / P +20.1k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 112.5%，净 delta 敞口 379k shares
Top ΔOI: C 145 +3,608 ｜ C 140 +2,308 ｜ P 135 +2,136
仓位参考: Max Pain 135 ｜ Call Wall 150（+7.5%）（OI 37.6k） ｜ Put Wall 140（+0.3%，弱）（OI 13.2k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 112.5%｜历史 Rank 93%（近端代理）｜IV/RV 2.88×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 378,590 股

📆 12-07 Forward Structure
存量OI: C 21.8k / P 11.4k，今日变化ΔOI: C +3.4k / P +1.9k，平值价格ATM: C $2.75 / P $2.95 ｜ ATM IV 45.8%，净 delta 敞口 106k shares
Top ΔOI: C 135 +917 ｜ C 140 +477
仓位参考: Max Pain 133 ｜ Call Wall 145（+3.9%）（OI 5.0k） ｜ Put Wall 130（-6.9%，弱）（OI 1.9k）
量化解读： 存量 Call 重｜ATM IV 45.8%｜历史 Rank 93%（近端代理）｜IV/RV 1.17×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 105,507 股

📆 12-09 Forward Structure
存量OI: C 11.8k / P 7.1k，今日变化ΔOI: C +4.0k / P +1.6k，平值价格ATM: C $3.70 / P $3.96 ｜ ATM IV 52.1%，净 delta 敞口 150k shares
Top ΔOI: C 140 +950 ｜ C 135 +949 ｜ C 142 +494
仓位参考: Max Pain 135 ｜ Call Wall 140（+0.3%，弱）（OI 1.7k） ｜ Put Wall 135（-3.3%，弱）（OI 0.4k）
量化解读： 存量 Call 重｜ATM IV 52.1%｜历史 Rank 93%（近端代理）｜IV/RV 1.33×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 150,325 股

📆 12-11 Forward Structure
存量OI: C 86.7k / P 75.9k，今日变化ΔOI: C +5.7k / P +2.7k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 76.1%，净 delta 敞口 66k shares
Top ΔOI: C 145 +2,139 ｜ P 130 +583
仓位参考: Max Pain 133 ｜ Call Wall 145（+3.9%，弱）（OI 14.3k） ｜ Put Wall 130（-6.9%，弱）（OI 4.1k）
量化解读： 存量两侧均衡｜ATM IV 76.1%｜历史 Rank 93%（近端代理）｜IV/RV 1.95×（近似）｜净 delta 敞口 正 65,718 股

📅 事件差分（观察，非因果）: 12-04（1D）ATM IV 112.5% vs 12-07 45.8%（差 +66.7pp）——覆盖 ISM 非制造业 PMI、Non Farm Payrolls、失业率、密歇根消费者信心 Consumer Sentiment Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-03/SPCX_morning.json