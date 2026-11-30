# 期权晨报 2026-11-30（快照 10:20 ET）

📊 市场环境

SPY $731.27 ｜ QQQ $655.15
VIX 23.20 ↓2.6%（5D -12.8%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 31.2（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据来源：全部更新自 2026-11-30

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周二 12-01 10:00　【高】ISM 制造业 PMI　预测 55 ｜ 实际 待公布 ｜ 前值 55.5
- 周二 12-01 10:00　【高】职位空缺(JOLTS) Job Openings　预测 7.45 ｜ 实际 待公布 ｜ 前值 7.523
- 周四 12-03 10:00　【高】ISM 非制造业 PMI　预测 54.5 ｜ 实际 待公布 ｜ 前值 54.5
- 周五 12-04 08:30　【高】Non Farm Payrolls　预测 90 ｜ 实际 待公布 ｜ 前值 165
- 周五 12-04 08:30　【高】失业率　预测 4.1 ｜ 实际 待公布 ｜ 前值 4.1
- 周五 12-04 10:00　【高】密歇根消费者信心 Consumer Sentiment Prel　预测 53 ｜ 实际 待公布 ｜ 前值 51

🔍 重点速览
🟡 **近现价集中开仓**: 12-04 108C ΔOI +4,165（距现价 +0.7%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## COIN

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
COIN  昨收 107.04 → 今开 106.00（-1.0%） | 较昨收变动（含盘初走势） ｜ 今日高 108.85 ｜ 低 105.06

Options: P/C成交量 0.72 | OI比 0.57 | ATM IV 88.4% | Skew 9.3pp | Term 0.89 | ExpMove ±7.7%（近端） | Rank 77%
量化视角： IV 历史高位（Rank 77%，期权偏贵）｜期限结构倒挂（Term 0.89，近月 IV 高于远月）｜保护溢价显著（Skew 9.3pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.57）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.72×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.57×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-04（4D）±7.7% ｜ 12-11（11D）±11.2% ｜ 12-18（18D）±13.8% ｜ 12-24（24D）±16.0%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 12,302,100 | GEX Change vs 上次快照 5,708,415 | Flip: Primary Flip: 95.65（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 442 / LOW 179 / INVALID 305
结构观察区: Primary Flip 95.65（全链重定价，覆盖 100%）
Put Wall 110（弱结构｜现价低于该位 2.5%）
最近结构参考: Put Wall 110（现价低于该位 2.5%）
量化视角： 正 Gamma（1230万，无历史分位）｜正 Gamma 增强（+571万）｜现价位于 Flip 上方 12.10%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 104（MaxPain，仅结算参考）；上方 110（Put Wall，弱结构）。
• Gamma 区域：切换参考 96（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-04 108.0C — Vol 4,317 | 最新价 $4.10 | OI 46→4211 (ΔOI +4165张) | ΔOI/Volume 96.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4165张（+9054.4% vs前日OI），连续性待观察（方向未知）
12-04 112.0C — Vol 4,313 | 最新价 $2.35 | OI 375→4517 (ΔOI +4142张) | ΔOI/Volume 96.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4142张（+1104.5% vs前日OI），连续性待观察（方向未知）
12-04 111.0C — Vol 3,821 | 最新价 $2.78 | OI 2064→5738 (ΔOI +3674张) | ΔOI/Volume 96.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3674张（+178.0% vs前日OI），连续性待观察（方向未知）
12-04 107.0C — Vol 4,003 | 最新价 $4.50 | OI 3506→7130 (ΔOI +3624张) | ΔOI/Volume 90.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3624张（+103.4% vs前日OI），连续性待观察（方向未知）
12-04 104.0P — Vol 2,845 | 最新价 $3.65 | OI 76→2815 (ΔOI +2739张) | ΔOI/Volume 96.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2739张（+3603.9% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 18,344 张（Put 2,739 / Call 15,605），跨 1 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $1M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-04  C +17.4k / P +8.9k ｜ Activity HIGH ｜ 4D
12-11  C +1.1k / P +1.4k ｜ Activity HIGH ｜ 11D
12-18  C +0.3k / P -25 ｜ Activity MEDIUM △ ｜ 18D
12-24  C +0.5k / P +70 ｜ Activity MEDIUM △ ｜ 24D

📆 12-04 Forward Structure
存量OI: C 61.6k / P 35.3k，今日变化ΔOI: C +17.4k / P +8.9k，平值价格ATM: C $4.20 / P $4.00 ｜ ATM IV 88.3%，净 delta 敞口 487k shares
Top ΔOI: C 108 +4,165 ｜ C 112 +4,142 ｜ C 111 +3,674
仓位参考: Max Pain 104 ｜ Call Wall 105（-2.1%，弱）（OI 7.5k） ｜ Put Wall 100（-6.7%，弱）（OI 3.7k）
量化解读： 存量 Call 重｜ATM IV 88.3%｜历史 Rank 77%（近端代理）｜IV/RV 1.63×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 486,962 股

📆 12-11 Forward Structure
存量OI: C 6.6k / P 8.2k，今日变化ΔOI: C +1.1k / P +1.4k，平值价格ATM: C $6.20 / P $5.84 ｜ ATM IV 80.9%，净 delta 敞口 22k shares
Top ΔOI: C 113 +256
仓位参考: Max Pain 115 ｜ Call Wall 110（+2.6%，弱）（OI 0.3k） ｜ Put Wall 100（-6.7%，弱）（OI 0.7k）
量化解读： 存量 Put 重｜ATM IV 80.9%｜历史 Rank 77%（近端代理）｜IV/RV 1.49×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 22,312 股

12-18（MEDIUM △）Top ΔOI: 140P -184
12-18（MEDIUM △）仓位参考: Max Pain 130 ｜ Put Wall 110（+2.6%）（OI 7.9k）

12-24（MEDIUM △）仓位参考: Max Pain 105 ｜ Call Wall 105（-2.1%，弱）（OI 0.5k） ｜ Put Wall 105（-2.1%）（OI 0.6k）

📅 事件差分（观察，非因果）: 12-04（4D）ATM IV 88.3% vs 12-11 80.9%（差 +7.5pp）——覆盖 ISM 制造业 PMI、职位空缺(JOLTS) Job Openings 等
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-11-30/COIN_morning.json