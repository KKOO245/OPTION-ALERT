# 期权晨报 2026-12-03（快照 10:20 ET）

📊 市场环境

SPY $734.91 ｜ QQQ $669.32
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
🔴 **事件差分**: 12-04（1D）ATM IV 117.5% vs 12-11 94.8%（差 +22.7pp），覆盖 ISM 非制造业 PMI、Non Farm Payrolls、失业率、密歇根消费者信心 Consumer Sentiment Prel
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🔴 **Gamma Regime 切换**: POSITIVE → NEGATIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）
🟡 **近现价集中开仓**: 12-11 98P ΔOI +909（距现价 -0.5%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## COIN

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
COIN  昨收 108.10 → 今开 97.99（-9.4%） | 较昨收变动（含盘初走势） ｜ 今日高 99.79 ｜ 低 95.43

Options: P/C成交量 0.96 | OI比 0.69 | ATM IV 117.5% | Skew 12.0pp | Term 0.70 | ExpMove ±5.5%（近端） | Rank 93%
量化视角： IV 历史高位（Rank 93%，期权偏贵）｜期限结构倒挂（Term 0.70，近月 IV 高于远月）｜保护溢价显著（Skew 12.0pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.69）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.96×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.69×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-04（1D）±5.5% ｜ 12-11（8D）±11.6% ｜ 12-18（15D）±14.1% ｜ 12-24（21D）±16.5%
   ⇒ IV–VIX Spread: +98.0pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -5,958,368 | GEX Change vs 上次快照 -26,379,110 | Flip: Primary Flip: 100.63（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 443 / LOW 207 / INVALID 276
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 100.63（全链重定价，覆盖 100%）
最近结构参考: Flip 101（现价低于该位 2.1%）
量化视角： 负 Gamma（596万，无历史分位）｜由正转负（2638万）｜现价位于 Flip 下方 2.14%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 105（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 101（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 75.0P — Vol 10,921 | 最新价 $0.59 | OI 167→10423 (ΔOI +10256张) | ΔOI/Volume 93.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增10256张（+6141.3% vs前日OI），连续性待观察（方向未知）
12-31 100.0P — Vol 1,572 | 最新价 $4.85 | OI 168→1701 (ΔOI +1533张) | ΔOI/Volume 97.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1533张（+912.5% vs前日OI），连续性待观察（方向未知）
12-04 115.0C — Vol 3,289 | 最新价 $0.59 | OI 1349→2296 (ΔOI +947张) | ΔOI/Volume 28.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增947张（+70.2% vs前日OI），连续性待观察（方向未知）
12-11 98.0P — Vol 1,836 | 最新价 $1.60 | OI 23→932 (ΔOI +909张) | ΔOI/Volume 49.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增909张（+3952.2% vs前日OI），连续性待观察（方向未知）
12-31 110.0P — Vol 515 | 最新价 $9.47 | OI 159→652 (ΔOI +493张) | ΔOI/Volume 95.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增493张（+310.1% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 14,138 张（Put 13,191 / Call 947），跨 3 个期限｜近端保护（2 档，距现价 ≤5%，权利金合计约 $1M，买/卖方向不可观测）｜多期限 Put 集中加仓呈尾部对冲特征（买/卖方向不可观测）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-04  C +2.7k / P -2.3k ｜ Activity HIGH ｜ 1D
12-11  C +0.6k / P +2.4k ｜ Activity HIGH ｜ 8D
12-18  C -9.4k / P +1.2k ｜ Activity HIGH ｜ 15D
12-24  C +0.1k / P -11 ｜ Activity MEDIUM △ ｜ 21D

📆 12-04 Forward Structure
存量OI: C 69.7k / P 48.3k，今日变化ΔOI: C +2.7k / P -2.3k，平值价格ATM: C $3.03 / P $2.42 ｜ ATM IV 117.5%，净 delta 敞口 229k shares
Top ΔOI: P 107 -1,944
仓位参考: Max Pain 105 ｜ Call Wall 105（+6.6%，弱）（OI 7.4k） ｜ Put Wall 96（-2.5%，弱）（OI 5.8k）
量化解读： 存量 Call 重｜ATM IV 117.5%｜历史 Rank 93%（近端代理）｜IV/RV 1.99×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 228,740 股

📆 12-11 Forward Structure
存量OI: C 13.9k / P 12.8k，今日变化ΔOI: C +0.6k / P +2.4k，平值价格ATM: C $5.94 / P $5.47 ｜ ATM IV 94.8%，净 delta 敞口 -71k shares
Top ΔOI: P 98 +909
仓位参考: Max Pain 110 ｜ Put Wall 98（-0.5%，弱）（OI 0.9k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 94.8%｜历史 Rank 93%（近端代理）｜IV/RV 1.61×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 71,418 股

📆 12-18 Forward Structure
存量OI: C 142.6k / P 66.1k，今日变化ΔOI: C -9.4k / P +1.2k，平值价格ATM: C $7.11 / P $6.80 ｜ ATM IV 88.9%，净 delta 敞口 -60k shares
Top ΔOI: C 130 -8,614
仓位参考: Max Pain 130 ｜ Put Wall 100（+1.5%，弱）（OI 2.9k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 88.9%｜历史 Rank 93%（近端代理）｜IV/RV 1.51×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 59,744 股

12-24（MEDIUM △）仓位参考: Max Pain 105 ｜ Call Wall 105（+6.6%，弱）（OI 0.5k） ｜ Put Wall 105（+6.6%，弱）（OI 0.6k）

📅 事件差分（观察，非因果）: 12-04（1D）ATM IV 117.5% vs 12-11 94.8%（差 +22.7pp）——覆盖 ISM 非制造业 PMI、Non Farm Payrolls、失业率、密歇根消费者信心 Consumer Sentiment Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 1（? put_buy_confirmation）
验证状态: N=111 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=111）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-03/COIN_morning.json