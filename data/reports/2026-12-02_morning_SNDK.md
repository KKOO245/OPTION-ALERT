# 期权晨报 2026-12-02（快照 10:20 ET）

📊 市场环境

SPY $739.01 ｜ QQQ $663.96
VIX 18.99 ↓1.4%（5D -32.9%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 33.1（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据来源：全部更新自 2026-12-02

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周四 12-03 10:00　【高】ISM 非制造业 PMI　预测 54.5 ｜ 实际 待公布 ｜ 前值 54.5
- 周五 12-04 08:30　【高】Non Farm Payrolls　预测 90 ｜ 实际 待公布 ｜ 前值 165
- 周五 12-04 08:30　【高】失业率　预测 4.1 ｜ 实际 待公布 ｜ 前值 4.1
- 周五 12-04 10:00　【高】密歇根消费者信心 Consumer Sentiment Prel　预测 53 ｜ 实际 待公布 ｜ 前值 51

🔍 重点速览
🔴 **事件差分**: 12-04（2D）ATM IV 133.4% vs 12-11 111.3%（差 +22.0pp），覆盖 ISM 非制造业 PMI、Non Farm Payrolls、失业率、密歇根消费者信心 Consumer Sentiment Prel
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-04 90C ΔOI +2,813（距现价 +0.7%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SNDK

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SNDK  昨收 93.87 → 今开 89.00（-5.2%） | 较昨收变动（含盘初走势） ｜ 今日高 92.77 ｜ 低 87.06

Options: P/C成交量 0.40 | OI比 0.52 | ATM IV 133.4% | Skew 1.8pp | Term 0.73 | ExpMove ±8.5%（近端） | Rank 84%
量化视角： IV 历史高位（Rank 84%，期权偏贵）｜期限结构倒挂（Term 0.73，近月 IV 高于远月）｜保护溢价薄（Skew 1.8pp）｜存量 Call 偏重（OI比 0.52）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.40×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.52×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-04（2D）±8.5% ｜ 12-11（9D）±14.2% ｜ 12-18（16D）±18.0% ｜ 12-24（22D）±22.2%
   ⇒ IV–VIX Spread: +114.4pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 7,257,514 | GEX Change vs 上次快照 2,409,057 | Flip: Primary Flip: 87.31（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 995 / LOW 746 / INVALID 729
结构观察区: Primary Flip 87.31（全链重定价，覆盖 100%）
最近结构参考: Flip 87（现价高于该位 2.3%）
量化视角： 正 Gamma（726万，无历史分位）｜正 Gamma 增强（+241万）｜现价位于 Flip 上方 2.34%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 90（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 87（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-04 100.0C — Vol 26,467 | 最新价 $2.16 | OI 13199→20693 (ΔOI +7494张) | ΔOI/Volume 28.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7494张（+56.8% vs前日OI），连续性待观察（方向未知）
12-11 110.0C — Vol 12,471 | 最新价 $2.16 | OI 2242→7642 (ΔOI +5400张) | ΔOI/Volume 43.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5400张（+240.9% vs前日OI），连续性待观察（方向未知）
12-18 110.0C — Vol 13,709 | 最新价 $3.58 | OI 8941→12603 (ΔOI +3662张) | ΔOI/Volume 26.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3662张（+41.0% vs前日OI），连续性待观察（方向未知）
12-11 100.0C — Vol 7,882 | 最新价 $4.65 | OI 2169→5111 (ΔOI +2942张) | ΔOI/Volume 37.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2942张（+135.6% vs前日OI），连续性待观察（方向未知）
12-04 90.0C — Vol 25,028 | 最新价 $6.50 | OI 7793→10606 (ΔOI +2813张) | ΔOI/Volume 11.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2813张（+36.1% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 22,311 张（Put 0 / Call 22,311），跨 3 个期限——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-04  C +22.7k / P +10.0k ｜ Activity HIGH ｜ 2D
12-11  C +14.8k / P +3.6k ｜ Activity MEDIUM △ ｜ 9D
12-18  C +2.9k / P -3.3k ｜ Activity HIGH ｜ 16D
12-24  C +2.1k / P +0.8k ｜ Activity MEDIUM △ ｜ 22D

📆 12-04 Forward Structure
存量OI: C 229.0k / P 119.5k，今日变化ΔOI: C +22.7k / P +10.0k，平值价格ATM: C $3.77 / P $3.80 ｜ ATM IV 133.4%，净 delta 敞口 193k shares
Top ΔOI: C 100 +7,494 ｜ C 90 +2,813 ｜ C 95 +2,229
仓位参考: Max Pain 90 ｜ Call Wall 90（+0.7%，弱）（OI 10.6k） ｜ Put Wall 90（+0.7%，弱）（OI 6.2k）
量化解读： 存量 Call 重｜ATM IV 133.4%｜历史 Rank 84%（近端代理）｜IV/RV 0.17×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 192,940 股

12-11（MEDIUM △）Top ΔOI: 110C +5,400 ｜ 100C +2,942
12-11（MEDIUM △）仓位参考: Max Pain 95 ｜ Call Wall 90（+0.7%，弱）（OI 2.9k）

📆 12-18 Forward Structure
存量OI: C 593.6k / P 498.9k，今日变化ΔOI: C +2.9k / P -3.3k，平值价格ATM: C $8.60 / P $7.50 ｜ ATM IV 108.0%，净 delta 敞口 311k shares
Top ΔOI: C 110 +3,662 ｜ P 87 -1,436 ｜ C 125 -1,323
仓位参考: Max Pain 102 ｜ Call Wall 90（+0.7%，弱）（OI 6.3k） ｜ Put Wall 87.5（-2.1%，弱）（OI 23.1k）
量化解读： 存量 Call 重｜ATM IV 108.0%｜历史 Rank 84%（近端代理）｜IV/RV 0.13×（近似）｜净 delta 敞口 正 310,546 股

12-24（MEDIUM △）Top ΔOI: 135C +770 ｜ 110C +290
12-24（MEDIUM △）仓位参考: Max Pain 104 ｜ Put Wall 87.5（-2.1%，弱）（OI 1.7k）

📅 事件差分（观察，非因果）: 12-04（2D）ATM IV 133.4% vs 12-11 111.3%（差 +22.0pp）——覆盖 ISM 非制造业 PMI、Non Farm Payrolls、失业率、密歇根消费者信心 Consumer Sentiment Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime DOWN | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-02/SNDK_morning.json