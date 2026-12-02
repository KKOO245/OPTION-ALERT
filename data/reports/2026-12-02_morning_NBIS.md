# 期权晨报 2026-12-02（快照 10:20 ET）

📊 市场环境

SPY $738.32 ｜ QQQ $666.26
VIX 18.99 ↓1.4%（5D -32.9%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 32.4（fear）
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
🔴 **事件差分**: 12-04（2D）ATM IV 134.4% vs 12-11 115.4%（差 +19.0pp），覆盖 ISM 非制造业 PMI、Non Farm Payrolls、失业率、密歇根消费者信心 Consumer Sentiment Prel
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-11 105C ΔOI +506（距现价 +2.2%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## NBIS

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
NBIS  昨收 103.64 → 今开 99.22（-4.3%） | 较昨收变动（含盘初走势） ｜ 今日高 105.30 ｜ 低 99.05

Options: P/C成交量 0.59 | OI比 0.63 | ATM IV 134.4% | Skew 1.9pp | Term 0.77 | ExpMove ±8.5%（近端） | Rank 80%
量化视角： IV 历史高位（Rank 80%，期权偏贵）｜期限结构倒挂（Term 0.77，近月 IV 高于远月）｜保护溢价薄（Skew 1.9pp）｜存量 Call 偏重（OI比 0.63）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.59×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.63×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-04（2D）±8.5% ｜ 12-11（9D）±14.9% ｜ 12-18（16D）±19.0% ｜ 12-24（22D）±22.5%
   ⇒ IV–VIX Spread: +115.4pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 6,738,136 | GEX Change vs 上次快照 -703,353 | Flip: Primary Flip: 95.04（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 534 / LOW 113 / INVALID 171
结构观察区: Primary Flip 95.04（全链重定价，覆盖 99%）
最近结构参考: Flip 95（现价高于该位 8.1%）
量化视角： 正 Gamma（674万，无历史分位）｜正 Gamma 减弱（70万）｜现价位于 Flip 上方 8.06%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 95（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 95（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-04 110.0C — Vol 18,157 | 最新价 $2.50 | OI 3087→5883 (ΔOI +2796张) | ΔOI/Volume 15.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2796张（+90.6% vs前日OI），连续性待观察（方向未知）
12-18 135.0C — Vol 2,190 | 最新价 $2.06 | OI 4652→6401 (ΔOI +1749张) | ΔOI/Volume 79.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1749张（+37.6% vs前日OI），连续性待观察（方向未知）
12-04 120.0C — Vol 5,417 | 最新价 $0.73 | OI 3174→4686 (ΔOI +1512张) | ΔOI/Volume 27.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1512张（+47.6% vs前日OI），连续性待观察（方向未知）
12-18 105.0C — Vol 1,901 | 最新价 $9.59 | OI 1212→2520 (ΔOI +1308张) | ΔOI/Volume 68.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1308张（+107.9% vs前日OI），连续性待观察（方向未知）
12-04 115.0C — Vol 3,802 | 最新价 $1.40 | OI 2722→3967 (ΔOI +1245张) | ΔOI/Volume 32.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1245张（+45.7% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 8,610 张（Put 0 / Call 8,610），跨 2 个期限——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-04  C +8.5k / P +7.0k ｜ Activity HIGH ｜ 2D
12-11  C +3.0k / P +2.2k ｜ Activity MEDIUM △ ｜ 9D
12-18  C +5.3k / P +2.2k ｜ Activity MEDIUM △ ｜ 16D
12-24  C +1.0k / P +1.1k ｜ Activity HIGH ｜ 22D

📆 12-04 Forward Structure
存量OI: C 68.8k / P 43.6k，今日变化ΔOI: C +8.5k / P +7.0k，平值价格ATM: C $4.25 / P $4.49 ｜ ATM IV 134.4%，净 delta 敞口 -190k shares
Top ΔOI: C 110 +2,796 ｜ C 120 +1,512 ｜ C 115 +1,245
仓位参考: Max Pain 95 ｜ Call Wall 110（+7.1%，弱）（OI 5.9k） ｜ Put Wall 95（-7.5%，弱）（OI 2.2k）
量化解读： 存量 Call 重｜ATM IV 134.4%｜历史 Rank 80%（近端代理）｜IV/RV 0.89×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 190,100 股

12-11（MEDIUM △）Top ΔOI: 115C +566 ｜ 105C +506
12-11（MEDIUM △）仓位参考: Max Pain 100 ｜ Call Wall 100（-2.6%，弱）（OI 1.2k） ｜ Put Wall 100（-2.6%，弱）（OI 1.5k）

12-18（MEDIUM △）Top ΔOI: 135C +1,749 ｜ 105C +1,308
12-18（MEDIUM △）仓位参考: Max Pain 130 ｜ Call Wall 100（-2.6%，弱）（OI 4.0k） ｜ Put Wall 100（-2.6%，弱）（OI 3.8k）

📆 12-24 Forward Structure
存量OI: C 10.2k / P 6.1k，今日变化ΔOI: C +1.0k / P +1.1k，平值价格ATM: C $10.60 / P $12.50 ｜ ATM IV 111.2%，净 delta 敞口 16k shares
Top ΔOI: P 70 +949 ｜ C 120 +229
仓位参考: Max Pain 110 ｜ Call Wall 110（+7.1%，弱）（OI 0.6k） ｜ Put Wall 100（-2.6%，弱）（OI 0.4k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 111.2%｜历史 Rank 80%（近端代理）｜IV/RV 0.74×（近似）｜净 delta 敞口 正 16,115 股

📅 事件差分（观察，非因果）: 12-04（2D）ATM IV 134.4% vs 12-11 115.4%（差 +19.0pp）——覆盖 ISM 非制造业 PMI、Non Farm Payrolls、失业率、密歇根消费者信心 Consumer Sentiment Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-02/NBIS_morning.json