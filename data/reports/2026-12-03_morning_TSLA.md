# 期权晨报 2026-12-03（快照 10:20 ET）

📊 市场环境

SPY $734.91 ｜ QQQ $669.30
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
🔴 **事件差分**: 12-04（1D）ATM IV 62.8% vs 12-07 43.3%（差 +19.5pp），覆盖 ISM 非制造业 PMI、Non Farm Payrolls、失业率、密歇根消费者信心 Consumer Sentiment Prel
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-04 427C ΔOI +2,645（距现价 +1.0%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## TSLA

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
TSLA  昨收 424.59 → 今开 420.06（-1.1%） | 较昨收变动（含盘初走势） ｜ 今日高 426.50 ｜ 低 418.08

Options: P/C成交量 0.48 | OI比 1.60 | ATM IV 62.8% | Skew 4.5pp | Term 0.77 | ExpMove ±3.0%（近端） | Rank 74%
量化视角： IV 中性（Rank 74%）｜期限结构倒挂（Term 0.77，近月 IV 高于远月）｜保护溢价中性（Skew 4.5pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.48×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 1.60×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 12-04（1D）±3.0% ｜ 12-07（4D）±3.7% ｜ 12-09（6D）±4.9% ｜ 12-11（8D）±5.8%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 114,017,005 | GEX Change vs 上次快照 -6,966,048 | Flip: Primary Flip: 388.67（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 1204 / LOW 257 / INVALID 917
结构观察区: Primary Flip 388.67（全链重定价，覆盖 100%）
最近结构参考: Flip 389（现价高于该位 8.9%）
量化视角： 正 Gamma（1.14亿，无历史分位）｜正 Gamma 减弱（697万）｜现价位于 Flip 上方 8.95%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 400（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 389（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 440.0C — Vol 7,539 | 最新价 $6.28 | OI 1703→4385 (ΔOI +2682张) | ΔOI/Volume 35.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2682张（+157.5% vs前日OI），连续性待观察（方向未知）
12-04 427.5C — Vol 9,456 | 最新价 $5.65 | OI 1779→4424 (ΔOI +2645张) | ΔOI/Volume 28.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2645张（+148.7% vs前日OI），连续性待观察（方向未知）
12-04 500.0C — Vol 4,587 | 最新价 $0.05 | OI 4765→7199 (ΔOI +2434张) | ΔOI/Volume 53.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2434张（+51.1% vs前日OI），连续性待观察（方向未知）
12-04 420.0P — Vol 14,056 | 最新价 $4.90 | OI 1751→3876 (ΔOI +2125张) | ΔOI/Volume 15.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2125张（+121.4% vs前日OI），连续性待观察（方向未知）
12-07 340.0P — Vol 2,356 | 最新价 $0.16 | OI 127→2183 (ΔOI +2056张) | ΔOI/Volume 87.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2056张（+1618.9% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 11,942 张（Put 4,181 / Call 7,761），跨 3 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $1M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-04  C +18.1k / P +26.9k ｜ Activity HIGH ｜ 1D
12-07  C +4.7k / P +7.7k ｜ Activity HIGH ｜ 4D
12-09  C +1.2k / P +3.4k ｜ Activity HIGH ｜ 6D
12-11  C +7.7k / P +5.0k ｜ Activity HIGH ｜ 8D

📆 12-04 Forward Structure
存量OI: C 178.8k / P 286.7k，今日变化ΔOI: C +18.1k / P +26.9k，平值价格ATM: C $7.00 / P $5.65 ｜ ATM IV 62.8%，净 delta 敞口 -125k shares
Top ΔOI: C 427 +2,645 ｜ P 420 +2,125
仓位参考: Max Pain 400 ｜ Call Wall 400（-5.5%，弱）（OI 13.1k）
量化解读： 存量 Put 重｜ATM IV 62.8%｜历史 Rank 74%（近端代理）｜IV/RV 1.09×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 124,652 股

📆 12-07 Forward Structure
存量OI: C 20.7k / P 23.4k，今日变化ΔOI: C +4.7k / P +7.7k，平值价格ATM: C $8.50 / P $7.10 ｜ ATM IV 43.3%，净 delta 敞口 -24k shares
Top ΔOI: P 415 +1,092
仓位参考: Max Pain 410 ｜ Call Wall 450（+6.3%）（OI 2.0k） ｜ Put Wall 415（-2.0%，弱）（OI 1.6k）
量化解读： 存量两侧均衡｜ATM IV 43.3%｜历史 Rank 74%（近端代理）｜IV/RV 0.75×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 24,138 股

📆 12-09 Forward Structure
存量OI: C 11.7k / P 9.0k，今日变化ΔOI: C +1.2k / P +3.4k，平值价格ATM: C $11.10 / P $9.73 ｜ ATM IV 46.2%，净 delta 敞口 -56k shares
Top ΔOI: P 415 +1,346 ｜ C 450 +614 ｜ P 390 +387
仓位参考: Max Pain 415 ｜ Call Wall 430（+1.5%，弱）（OI 1.7k） ｜ Put Wall 415（-2.0%）（OI 1.4k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 46.2%｜历史 Rank 74%（近端代理）｜IV/RV 0.81×（近似）｜净 delta 敞口 负 55,717 股

📆 12-11 Forward Structure
存量OI: C 57.2k / P 63.8k，今日变化ΔOI: C +7.7k / P +5.0k，平值价格ATM: C $13.30 / P $11.26 ｜ ATM IV 48.2%，净 delta 敞口 153k shares
Top ΔOI: C 440 +2,682 ｜ C 452 +1,769
仓位参考: Max Pain 395 ｜ Call Wall 420（-0.8%，弱）（OI 5.7k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 48.2%｜历史 Rank 74%（近端代理）｜IV/RV 0.84×（近似）｜净 delta 敞口 正 153,463 股

📅 事件差分（观察，非因果）: 12-04（1D）ATM IV 62.8% vs 12-07 43.3%（差 +19.5pp）——覆盖 ISM 非制造业 PMI、Non Farm Payrolls、失业率、密歇根消费者信心 Consumer Sentiment Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-03/TSLA_morning.json