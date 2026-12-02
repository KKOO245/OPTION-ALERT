# 期权晨报 2026-12-02（快照 10:20 ET）

📊 市场环境

SPY $739.01 ｜ QQQ $664.03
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
🟡 **事件差分**: 12-04 ATM IV 57.1% vs 12-07 42.6%（差 +14.5pp）
   ⇒ 覆盖事件的期限隐含波动相对相邻期限偏高（观察，非因果）
🟡 **近现价集中开仓**: 12-04 440C ΔOI +2,481（距现价 +4.8%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## TSLA

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
TSLA  昨收 424.46 → 今开 419.89（-1.1%） | 较昨收变动（含盘初走势） ｜ 今日高 423.96 ｜ 低 415.48

Options: P/C成交量 0.85 | OI比 0.89 | ATM IV 52.2% | Skew -0.4pp | Term 0.98 | ExpMove ±0.0%（近端） | Rank 50%
量化视角： IV 中性（Rank 50%）｜期限结构正常（Term 0.98）｜Put 保护异常便宜（Skew -0.4pp，Put IV < Call IV）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.85×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.89×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-04（2D）±0.0% ｜ 12-07（5D）±4.2% ｜ 12-09（7D）±5.1% ｜ 12-11（9D）±0.0%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 121,216,879 | GEX Change vs 上次快照 -28,301,393 | Flip: Primary Flip: 392.03（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 96%（带内） ｜ IV 有效性: VALID 1119 / LOW 297 / INVALID 962
结构观察区: Primary Flip 392.03（全链重定价，覆盖 96%）
Call Wall 450（弱结构｜现价低于该位 6.7%）
最近结构参考: Call Wall 450（现价低于该位 6.7%）
量化视角： 正 Gamma（1.21亿，无历史分位）｜正 Gamma 减弱（2830万）｜现价位于 Flip 上方 7.06%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 415（MaxPain，仅结算参考）；上方 450（Call Wall，弱结构）。
• Gamma 区域：切换参考 392（全链重定价，覆盖 96%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-02 450.0C — Vol 28,506 | 最新价 $0.14 | OI 6109→15318 (ΔOI +9209张) | ΔOI/Volume 32.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9209张（+150.7% vs前日OI），连续性待观察（方向未知）
12-02 422.5P — Vol 26,317 | 最新价 $2.98 | OI 23→6201 (ΔOI +6178张) | ΔOI/Volume 23.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6178张（+26860.9% vs前日OI），连续性待观察（方向未知）
12-02 400.0P — Vol 20,844 | 最新价 $0.15 | OI 2036→6826 (ΔOI +4790张) | ΔOI/Volume 23.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4790张（+235.3% vs前日OI），连续性待观察（方向未知）
12-02 435.0C — Vol 48,863 | 最新价 $0.82 | OI 1616→6277 (ΔOI +4661张) | ΔOI/Volume 9.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4661张（+288.4% vs前日OI），连续性待观察（方向未知）
12-02 420.0C — Vol 74,537 | 最新价 $7.00 | OI 7315→10867 (ΔOI +3552张) | ΔOI/Volume 4.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3552张（+48.6% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 28,390 张（Put 10,968 / Call 17,422），跨 1 个期限｜近端保护（2 档，距现价 ≤5%，权利金合计约 $2M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 92.8k / P 82.3k，今日成交量: C 121.8k / P 103.5k，平值价格ATM: C $2.61 / P $2.16 ｜ ATM IV 52.2%，预期波动 ±1.1%，Max Pain 415
Top ΔOI: C 450 +9,209 ｜ P 422 +6,178 ｜ P 400 +4,790

📆 Forward Expiration Structure

12-04  C +10.6k / P +14.0k ｜ Activity HIGH ｜ 2D
12-07  C +4.4k / P +6.1k ｜ Activity HIGH ｜ 5D
12-09  C +3.4k / P +2.3k ｜ Activity HIGH ｜ 7D
12-11  C +5.1k / P +11.4k ｜ Activity HIGH ｜ 9D

📆 12-04 Forward Structure
存量OI: C 160.7k / P 259.8k，今日变化ΔOI: C +10.6k / P +14.0k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 57.1%，净 delta 敞口 -289k shares
Top ΔOI: C 440 +2,481 ｜ C 450 +2,016 ｜ C 430 +1,777
仓位参考: Max Pain 390 ｜ Call Wall 400（-4.7%，弱）（OI 13.3k）
量化解读： 存量 Put 重｜ATM IV 57.1%｜历史 Rank 50%（近端代理）｜IV/RV 1.00×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 288,515 股

📆 12-07 Forward Structure
存量OI: C 15.9k / P 15.7k，今日变化ΔOI: C +4.4k / P +6.1k，平值价格ATM: C $9.20 / P $8.20 ｜ ATM IV 42.6%，净 delta 敞口 -5k shares
Top ΔOI: P 380 +1,049 ｜ P 387 +711
仓位参考: Max Pain 402 ｜ Call Wall 450（+7.2%，弱）（OI 1.4k） ｜ Put Wall 387.5（-7.7%，弱）（OI 1.3k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 42.6%｜历史 Rank 50%（近端代理）｜IV/RV 0.74×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 4,832 股

📆 12-09 Forward Structure
存量OI: C 10.5k / P 5.6k，今日变化ΔOI: C +3.4k / P +2.3k，平值价格ATM: C $10.52 / P $10.90 ｜ ATM IV 45.2%，净 delta 敞口 56k shares
Top ΔOI: C 430 +1,521 ｜ C 435 +953
仓位参考: Max Pain 400 ｜ Call Wall 430（+2.5%）（OI 1.8k） ｜ Put Wall 400（-4.7%，弱）（OI 0.6k）
量化解读： 存量 Call 重｜ATM IV 45.2%｜历史 Rank 50%（近端代理）｜IV/RV 0.79×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 56,116 股

📆 12-11 Forward Structure
存量OI: C 49.6k / P 58.8k，今日变化ΔOI: C +5.1k / P +11.4k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 52.6%，净 delta 敞口 -90k shares
Top ΔOI: P 350 +1,575 ｜ P 425 +1,383
仓位参考: Max Pain 395 ｜ Call Wall 420（+0.1%）（OI 5.8k）
量化解读： 存量 Put 重｜ATM IV 52.6%｜历史 Rank 50%（近端代理）｜IV/RV 0.92×（近似）｜净 delta 敞口 负 89,541 股

📅 事件差分（观察，非因果）: 12-04（2D）ATM IV 57.1% vs 12-07 42.6%（差 +14.5pp）——覆盖 ISM 非制造业 PMI、Non Farm Payrolls、失业率、密歇根消费者信心 Consumer Sentiment Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-02/TSLA_morning.json