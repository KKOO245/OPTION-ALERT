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
🔴 **事件差分**: 12-04（1D）ATM IV 135.9% vs 12-11 109.9%（差 +26.0pp），覆盖 ISM 非制造业 PMI、Non Farm Payrolls、失业率、密歇根消费者信心 Consumer Sentiment Prel
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-04 100C ΔOI +2,300（距现价 +2.5%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SNDK

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SNDK  昨收 90.07 → 今开 93.76（+4.1%） | 较昨收变动（含盘初走势） ｜ 今日高 100.47 ｜ 低 93.75

Options: P/C成交量 0.49 | OI比 0.51 | ATM IV 135.9% | Skew 3.7pp | Term 0.70 | ExpMove ±6.3%（近端） | Rank 85%
量化视角： IV 历史高位（Rank 85%，期权偏贵）｜期限结构倒挂（Term 0.70，近月 IV 高于远月）｜保护溢价中性（Skew 3.7pp）｜存量 Call 偏重（OI比 0.51）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.49×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.51×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-04（1D）±6.3% ｜ 12-11（8D）±13.3% ｜ 12-18（15D）±18.0% ｜ 12-24（21D）±19.4%
   ⇒ IV–VIX Spread: +116.8pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 29,781,755 | GEX Change vs 上次快照 23,003,582 | Flip: Primary Flip: 90.55（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 97%（带内） ｜ IV 有效性: VALID 1050 / LOW 679 / INVALID 745
结构观察区: Primary Flip 90.55（全链重定价，覆盖 97%）
Call Wall 100（弱结构｜现价低于该位 2.4%）
最近结构参考: Call Wall 100（现价低于该位 2.4%）
量化视角： 正 Gamma（2978万，无历史分位）｜正 Gamma 增强（+2300万）｜现价位于 Flip 上方 7.75%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 89（MaxPain，仅结算参考）；上方 100（Call Wall，弱结构）。
• Gamma 区域：切换参考 91（全链重定价，覆盖 97%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 95.0C — Vol 8,113 | 最新价 $4.07 | OI 2402→6237 (ΔOI +3835张) | ΔOI/Volume 47.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3835张（+159.7% vs前日OI），连续性待观察（方向未知）
12-04 100.0C — Vol 24,083 | 最新价 $0.58 | OI 20693→22993 (ΔOI +2300张) | ΔOI/Volume 9.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2300张（+11.1% vs前日OI），连续性待观察（方向未知）
12-04 92.5C — Vol 8,615 | 最新价 $2.30 | OI 2269→4085 (ΔOI +1816张) | ΔOI/Volume 21.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1816张（+80.0% vs前日OI），连续性待观察（方向未知）
12-11 100.0C — Vol 10,701 | 最新价 $2.65 | OI 5111→6871 (ΔOI +1760张) | ΔOI/Volume 16.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1760张（+34.4% vs前日OI），连续性待观察（方向未知）
12-11 85.0P — Vol 4,042 | 最新价 $3.70 | OI 1607→3250 (ΔOI +1643张) | ΔOI/Volume 40.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1643张（+102.2% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 11,354 张（Put 1,643 / Call 9,711），跨 2 个期限｜有实质成本保护 1 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-04  C +15.1k / P +5.7k ｜ Activity HIGH ｜ 1D
12-11  C +9.9k / P +5.9k ｜ Activity HIGH ｜ 8D
12-18  C +3.3k / P +3.6k ｜ Activity HIGH ｜ 15D
12-24  C +0.9k / P +1.3k ｜ Activity HIGH ｜ 21D

📆 12-04 Forward Structure
存量OI: C 244.1k / P 125.2k，今日变化ΔOI: C +15.1k / P +5.7k，平值价格ATM: C $3.50 / P $2.70 ｜ ATM IV 135.9%，净 delta 敞口 1.1M shares
Top ΔOI: C 100 +2,300 ｜ C 92 +1,816 ｜ C 95 +1,461
仓位参考: Max Pain 89 ｜ Call Wall 100（+2.5%）（OI 23.0k） ｜ Put Wall 90（-7.8%，弱）（OI 6.7k）
量化解读： 存量 Call 重｜ATM IV 135.9%｜历史 Rank 85%（近端代理）｜IV/RV 0.17×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 1,076,708 股

📆 12-11 Forward Structure
存量OI: C 107.0k / P 60.7k，今日变化ΔOI: C +9.9k / P +5.9k，平值价格ATM: C $6.70 / P $6.30 ｜ ATM IV 109.9%，净 delta 敞口 479k shares
Top ΔOI: C 95 +3,835 ｜ C 100 +1,760 ｜ P 85 +1,643
仓位参考: Max Pain 92 ｜ Call Wall 100（+2.5%，弱）（OI 6.9k）
量化解读： 存量 Call 重｜ATM IV 109.9%｜历史 Rank 85%（近端代理）｜IV/RV 0.14×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 479,229 股

📆 12-18 Forward Structure
存量OI: C 597.0k / P 502.5k，今日变化ΔOI: C +3.3k / P +3.6k，平值价格ATM: C $8.60 / P $8.94 ｜ ATM IV 107.3%，净 delta 敞口 101k shares
Top ΔOI: C 110 +1,269 ｜ P 85 +1,179 ｜ P 75 +760
仓位参考: Max Pain 102 ｜ Call Wall 100（+2.5%，弱）（OI 10.9k） ｜ Put Wall 100（+2.5%，弱）（OI 8.9k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 107.3%｜历史 Rank 85%（近端代理）｜IV/RV 0.13×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 100,620 股

📆 12-24 Forward Structure
存量OI: C 37.5k / P 31.1k，今日变化ΔOI: C +0.9k / P +1.3k，平值价格ATM: C $9.40 / P $9.50 ｜ ATM IV 101.8%，净 delta 敞口 25k shares
Top ΔOI: P 67 +1,004 ｜ C 95 +158
仓位参考: Max Pain 103 ｜ Put Wall 100（+2.5%，弱）（OI 0.6k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 101.8%｜历史 Rank 85%（近端代理）｜IV/RV 0.13×（近似）｜净 delta 敞口 正 25,461 股

📅 事件差分（观察，非因果）: 12-04（1D）ATM IV 135.9% vs 12-11 109.9%（差 +26.0pp）——覆盖 ISM 非制造业 PMI、Non Farm Payrolls、失业率、密歇根消费者信心 Consumer Sentiment Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-03/SNDK_morning.json