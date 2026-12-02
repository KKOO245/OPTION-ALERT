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
🔴 **事件差分**: 12-04（2D）ATM IV 118.1% vs 12-11 100.7%（差 +17.5pp），覆盖 ISM 非制造业 PMI、Non Farm Payrolls、失业率、密歇根消费者信心 Consumer Sentiment Prel
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-11 225P ΔOI +654（距现价 +0.1%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## BE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
BE  昨收 227.22 → 今开 219.20（-3.5%） | 较昨收变动（含盘初走势） ｜ 今日高 225.85 ｜ 低 214.55

Options: P/C成交量 0.62 | OI比 0.96 | ATM IV 118.1% | Skew 1.0pp | Term 0.76 | ExpMove ±7.5%（近端） | Rank 74%
量化视角： IV 中性（Rank 74%）｜期限结构倒挂（Term 0.76，近月 IV 高于远月）｜保护溢价薄（Skew 1.0pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.62×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.96×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-04（2D）±7.5% ｜ 12-11（9D）±13.5% ｜ 12-18（16D）±16.3% ｜ 12-24（22D）±19.3%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 6,335,922 | GEX Change vs 上次快照 -2,132,179 | Flip: Primary Flip: 197.51（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 538 / LOW 152 / INVALID 292
结构观察区: Primary Flip 197.51（全链重定价，覆盖 100%）
最近结构参考: Flip 198（现价高于该位 13.9%）
量化视角： 正 Gamma（634万，无历史分位）｜正 Gamma 减弱（213万）｜现价位于 Flip 上方 13.86%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 195（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 198（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-04 250.0C — Vol 15,360 | 最新价 $2.40 | OI 1025→2805 (ΔOI +1780张) | ΔOI/Volume 11.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1780张（+173.7% vs前日OI），连续性待观察（方向未知）
12-18 230.0C — Vol 5,710 | 最新价 $17.43 | OI 2910→4673 (ΔOI +1763张) | ΔOI/Volume 30.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1763张（+60.6% vs前日OI），连续性待观察（方向未知）
12-04 240.0C — Vol 9,672 | 最新价 $4.49 | OI 386→2085 (ΔOI +1699张) | ΔOI/Volume 17.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1699张（+440.2% vs前日OI），连续性待观察（方向未知）
12-04 260.0C — Vol 5,678 | 最新价 $1.15 | OI 157→1735 (ΔOI +1578张) | ΔOI/Volume 27.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1578张（+1005.1% vs前日OI），连续性待观察（方向未知）
12-04 300.0C — Vol 3,329 | 最新价 $0.07 | OI 287→1761 (ΔOI +1474张) | ΔOI/Volume 44.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1474张（+513.6% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 8,294 张（Put 0 / Call 8,294），跨 2 个期限——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-04  C +10.8k / P +16.3k ｜ Activity HIGH ｜ 2D
12-11  C +3.7k / P +4.5k ｜ Activity HIGH ｜ 9D
12-18  C +3.8k / P +2.1k ｜ Activity HIGH ｜ 16D
12-24  C +0.9k / P +2.1k ｜ Activity HIGH ｜ 22D

📆 12-04 Forward Structure
存量OI: C 49.9k / P 48.1k，今日变化ΔOI: C +10.8k / P +16.3k，平值价格ATM: C $8.35 / P $8.40 ｜ ATM IV 118.1%，净 delta 敞口 -489k shares
Top ΔOI: C 250 +1,780 ｜ C 240 +1,699 ｜ C 260 +1,578
仓位参考: Max Pain 195 ｜ Call Wall 230（+2.3%，弱）（OI 2.5k） ｜ Put Wall 225（+0.1%，弱）（OI 1.3k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 118.1%｜历史 Rank 74%（近端代理）｜IV/RV 0.85×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 489,160 股

📆 12-11 Forward Structure
存量OI: C 15.1k / P 12.7k，今日变化ΔOI: C +3.7k / P +4.5k，平值价格ATM: C $14.46 / P $15.85 ｜ ATM IV 100.7%，净 delta 敞口 -96k shares
Top ΔOI: C 300 +819 ｜ P 225 +654 ｜ P 215 +555
仓位参考: Max Pain 190 ｜ Call Wall 230（+2.3%，弱）（OI 0.9k） ｜ Put Wall 225（+0.1%，弱）（OI 0.7k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 100.7%｜历史 Rank 74%（近端代理）｜IV/RV 0.72×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 95,609 股

📆 12-18 Forward Structure
存量OI: C 73.8k / P 84.6k，今日变化ΔOI: C +3.8k / P +2.1k，平值价格ATM: C $21.10 / P $15.50 ｜ ATM IV 96.8%，净 delta 敞口 -62k shares
Top ΔOI: C 230 +1,763 ｜ C 290 +1,411 ｜ C 270 +1,073
仓位参考: Max Pain 200 ｜ Call Wall 230（+2.3%，弱）（OI 4.7k） ｜ Put Wall 210（-6.6%，弱）（OI 4.3k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 96.8%｜历史 Rank 74%（近端代理）｜IV/RV 0.69×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 62,417 股

📆 12-24 Forward Structure
存量OI: C 6.6k / P 7.4k，今日变化ΔOI: C +0.9k / P +2.1k，平值价格ATM: C $20.53 / P $22.90 ｜ ATM IV 92.7%，净 delta 敞口 -3k shares
Top ΔOI: P 160 +990 ｜ P 170 +434
仓位参考: Max Pain 175 ｜ Call Wall 220（-2.2%，弱）（OI 0.4k）
量化解读： 存量两侧均衡｜ATM IV 92.7%｜历史 Rank 74%（近端代理）｜IV/RV 0.66×（近似）｜净 delta 敞口 负 3,416 股

📅 事件差分（观察，非因果）: 12-04（2D）ATM IV 118.1% vs 12-11 100.7%（差 +17.5pp）——覆盖 ISM 非制造业 PMI、Non Farm Payrolls、失业率、密歇根消费者信心 Consumer Sentiment Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-02/BE_morning.json