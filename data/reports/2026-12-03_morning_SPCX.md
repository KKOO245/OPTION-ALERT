# 期权晨报 2026-12-03（快照 10:20 ET）

📊 市场环境

SPY $734.91 ｜ QQQ $669.66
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
🔴 **事件差分**: 12-04（1D）ATM IV 73.9% vs 12-07 46.5%（差 +27.3pp），覆盖 ISM 非制造业 PMI、Non Farm Payrolls、失业率、密歇根消费者信心 Consumer Sentiment Prel
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-04 145C ΔOI +3,608（距现价 +5.0%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SPCX

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SPCX  昨收 139.87 → 今开 138.46（-1.0%） | 较昨收变动（含盘初走势） ｜ 今日高 140.70 ｜ 低 137.93

Options: P/C成交量 0.58 | OI比 0.68 | ATM IV 68.4% | Skew 2.8pp | Term 0.83 | ExpMove ±0.0%（近端） | Rank 70%
量化视角： IV 中性（Rank 70%）｜期限结构倒挂（Term 0.83，近月 IV 高于远月）｜保护溢价中性（Skew 2.8pp）｜存量 Call 偏重（OI比 0.68）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.58×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.68×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-04（1D）±0.0% ｜ 12-07（4D）±3.8% ｜ 12-09（6D）±5.4% ｜ 12-11（8D）±0.0%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 90,284,905 | GEX Change vs 上次快照 -15,401,981 | Flip: Primary Flip: 132.66（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 747 / LOW 218 / INVALID 1021
结构观察区: Primary Flip 132.66（全链重定价，覆盖 99%）
Call Wall 150（弱结构｜现价低于该位 7.9%）
最近结构参考: Flip 133（现价高于该位 4.1%）
量化视角： 正 Gamma（9028万，无历史分位）｜正 Gamma 减弱（1540万）｜现价位于 Flip 上方 4.09%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 135（MaxPain，仅结算参考）；上方 150（Call Wall，弱结构）。
• Gamma 区域：切换参考 133（全链重定价，覆盖 99%）。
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
12-07  C +3.4k / P +1.9k ｜ Activity MEDIUM △ ｜ 4D
12-09  C +4.0k / P +1.6k ｜ Activity HIGH ｜ 6D
12-11  C +5.7k / P +2.7k ｜ Activity MEDIUM △ ｜ 8D

📆 12-04 Forward Structure
存量OI: C 241.5k / P 164.9k，今日变化ΔOI: C +17.5k / P +20.1k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 73.9%，净 delta 敞口 214k shares
Top ΔOI: C 145 +3,608 ｜ C 140 +2,308 ｜ P 135 +2,136
仓位参考: Max Pain 135 ｜ Call Wall 150（+8.6%）（OI 37.6k） ｜ Put Wall 140（+1.4%，弱）（OI 13.2k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 73.9%｜历史 Rank 70%（近端代理）｜IV/RV 1.89×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 213,641 股

12-07（MEDIUM △）Top ΔOI: 135C +917 ｜ 140C +477
12-07（MEDIUM △）仓位参考: Max Pain 133 ｜ Call Wall 145（+5.0%）（OI 5.0k） ｜ Put Wall 125（-9.5%，弱）（OI 1.9k）

📆 12-09 Forward Structure
存量OI: C 11.8k / P 7.1k，今日变化ΔOI: C +4.0k / P +1.6k，平值价格ATM: C $4.10 / P $3.41 ｜ ATM IV 53.0%，净 delta 敞口 128k shares
Top ΔOI: C 140 +950 ｜ C 135 +949 ｜ C 142 +494
仓位参考: Max Pain 135 ｜ Call Wall 140（+1.4%，弱）（OI 1.7k） ｜ Put Wall 135（-2.2%，弱）（OI 0.4k）
量化解读： 存量 Call 重｜ATM IV 53.0%｜历史 Rank 70%（近端代理）｜IV/RV 1.35×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 128,471 股

12-11（MEDIUM △）Top ΔOI: 145C +2,139 ｜ 130P +583
12-11（MEDIUM △）仓位参考: Max Pain 133 ｜ Call Wall 145（+5.0%，弱）（OI 14.3k） ｜ Put Wall 130（-5.9%，弱）（OI 4.1k）

📅 事件差分（观察，非因果）: 12-04（1D）ATM IV 73.9% vs 12-07 46.5%（差 +27.3pp）——覆盖 ISM 非制造业 PMI、Non Farm Payrolls、失业率、密歇根消费者信心 Consumer Sentiment Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-03/SPCX_morning.json