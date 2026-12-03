# 期权晨报 2026-12-03（快照 10:20 ET）

📊 市场环境

SPY $734.91 ｜ QQQ $669.60
VIX 19.52 ↑6.2%（5D -27.2%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 46.6（neutral）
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
🔴 **事件差分**: 12-04（1D）ATM IV 145.9% vs 12-11 117.0%（差 +28.9pp），覆盖 ISM 非制造业 PMI、Non Farm Payrolls、失业率、密歇根消费者信心 Consumer Sentiment Prel
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-04 105C ΔOI +945（距现价 -4.0%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## NBIS

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
NBIS  昨收 102.32 → 今开 102.96（+0.6%） | 较昨收变动（含盘初走势） ｜ 今日高 110.69 ｜ 低 102.60

Options: P/C成交量 0.74 | OI比 0.61 | ATM IV 145.9% | Skew -0.7pp | Term 0.72 | ExpMove ±6.8%（近端） | Rank 87%
量化视角： IV 历史高位（Rank 87%，期权偏贵）｜期限结构倒挂（Term 0.72，近月 IV 高于远月）｜Put 保护异常便宜（Skew -0.7pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.61）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.74×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.61×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-04（1D）±6.8% ｜ 12-11（8D）±14.1% ｜ 12-18（15D）±16.8% ｜ 12-24（21D）±21.5%
   ⇒ IV–VIX Spread: +126.4pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 16,688,852 | GEX Change vs 上次快照 9,047,658 | Flip: Primary Flip: 96.08（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 529 / LOW 120 / INVALID 209
结构观察区: Primary Flip 96.08（全链重定价，覆盖 100%）
最近结构参考: Flip 96（现价高于该位 13.9%）
量化视角： 正 Gamma（1669万，无历史分位）｜正 Gamma 增强（+905万）｜现价位于 Flip 上方 13.89%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 95（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 96（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 115.0C — Vol 4,099 | 最新价 $3.15 | OI 1348→3171 (ΔOI +1823张) | ΔOI/Volume 44.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1823张（+135.2% vs前日OI），连续性待观察（方向未知）
12-18 90.0P — Vol 1,925 | 最新价 $4.25 | OI 4797→6015 (ΔOI +1218张) | ΔOI/Volume 63.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1218张（+25.4% vs前日OI），连续性待观察（方向未知）
12-04 140.0C — Vol 1,402 | 最新价 $0.03 | OI 1251→2249 (ΔOI +998张) | ΔOI/Volume 71.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增998张（+79.8% vs前日OI），连续性待观察（方向未知）
12-04 105.0C — Vol 9,365 | 最新价 $2.82 | OI 1973→2918 (ΔOI +945张) | ΔOI/Volume 10.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增945张（+47.9% vs前日OI），连续性待观察（方向未知）
12-18 80.0P — Vol 1,754 | 最新价 $1.86 | OI 7947→8889 (ΔOI +942张) | ΔOI/Volume 53.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增942张（+11.8% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 5,926 张（Put 2,160 / Call 3,766），跨 3 个期限｜有实质成本保护 2 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-04  C +6.6k / P +2.2k ｜ Activity HIGH ｜ 1D
12-11  C +4.7k / P +1.8k ｜ Activity HIGH ｜ 8D
12-18  C +1.0k / P +2.3k ｜ Activity HIGH ｜ 15D
12-24  C +69 / P +0.2k ｜ Activity MEDIUM △ ｜ 21D

📆 12-04 Forward Structure
存量OI: C 75.4k / P 45.8k，今日变化ΔOI: C +6.6k / P +2.2k，平值价格ATM: C $3.70 / P $3.80 ｜ ATM IV 145.9%，净 delta 敞口 241k shares
Top ΔOI: C 105 +945
仓位参考: Max Pain 95 ｜ Call Wall 110（+0.5%，弱）（OI 6.5k） ｜ Put Wall 100（-8.6%，弱）（OI 2.3k）
量化解读： 存量 Call 重｜ATM IV 145.9%｜历史 Rank 87%（近端代理）｜IV/RV 0.97×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 240,903 股

📆 12-11 Forward Structure
存量OI: C 23.9k / P 22.0k，今日变化ΔOI: C +4.7k / P +1.8k，平值价格ATM: C $8.05 / P $7.37 ｜ ATM IV 117.0%，净 delta 敞口 156k shares
Top ΔOI: C 115 +1,823 ｜ C 120 +667
仓位参考: Max Pain 100 ｜ Call Wall 115（+5.1%）（OI 3.2k） ｜ Put Wall 100（-8.6%，弱）（OI 1.7k）
量化解读： 存量两侧均衡｜ATM IV 117.0%｜历史 Rank 87%（近端代理）｜IV/RV 0.78×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 155,522 股

📆 12-18 Forward Structure
存量OI: C 160.6k / P 118.0k，今日变化ΔOI: C +1.0k / P +2.3k，平值价格ATM: C $8.55 / P $9.82 ｜ ATM IV 114.2%，净 delta 敞口 4k shares
Top ΔOI: P 90 +1,218 ｜ P 80 +942 ｜ C 130 +497
仓位参考: Max Pain 130 ｜ Call Wall 100（-8.6%，弱）（OI 4.0k） ｜ Put Wall 100（-8.6%，弱）（OI 4.0k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 114.2%｜历史 Rank 87%（近端代理）｜IV/RV 0.76×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 4,163 股

12-24（MEDIUM △）Top ΔOI: 85C +30
12-24（MEDIUM △）仓位参考: Max Pain 110 ｜ Call Wall 120（+9.7%，弱）（OI 0.7k） ｜ Put Wall 100（-8.6%，弱）（OI 0.4k）

📅 事件差分（观察，非因果）: 12-04（1D）ATM IV 145.9% vs 12-11 117.0%（差 +28.9pp）——覆盖 ISM 非制造业 PMI、Non Farm Payrolls、失业率、密歇根消费者信心 Consumer Sentiment Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-03/NBIS_morning.json