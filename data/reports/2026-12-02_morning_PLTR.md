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
🟡 **近现价集中开仓**: 12-04 180P ΔOI +2,282（距现价 -1.6%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## PLTR

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
PLTR  昨收 180.55 → 今开 180.41（-0.1%） | 较昨收变动（含盘初走势） ｜ 今日高 183.91 ｜ 低 179.91

Options: P/C成交量 0.28 | OI比 0.72 | ATM IV 59.9% | Skew 5.6pp | Term 0.79 | ExpMove ±3.8%（近端） | Rank 66%
量化视角： IV 中性（Rank 66%）｜期限结构倒挂（Term 0.79，近月 IV 高于远月）｜保护溢价中性（Skew 5.6pp）｜存量 Call 偏重（OI比 0.72）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.28×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.72×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-04（2D）±3.8% ｜ 12-11（9D）±6.7% ｜ 12-18（16D）±8.8% ｜ 12-24（22D）±9.6%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 63,486,408 | GEX Change vs 上次快照 -9,152,582 | Flip: Primary Flip: 163.84（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 98%（带内） ｜ IV 有效性: VALID 321 / LOW 193 / INVALID 308
结构观察区: Primary Flip 163.84（全链重定价，覆盖 98%）
Call Wall 170（弱结构｜现价高于该位 7.6%）
最近结构参考: Call Wall 170（现价高于该位 7.6%）
量化视角： 正 Gamma（6349万，无历史分位）｜正 Gamma 减弱（915万）｜现价位于 Flip 上方 11.63%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 170（MaxPain，仅结算参考） / 170（Call Wall，弱结构）。
• Gamma 区域：切换参考 164（全链重定价，覆盖 98%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-04 170.0P — Vol 11,926 | 最新价 $0.74 | OI 2040→5584 (ΔOI +3544张) | ΔOI/Volume 29.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3544张（+173.7% vs前日OI），连续性待观察（方向未知）
12-04 165.0P — Vol 5,160 | 最新价 $0.32 | OI 1982→4589 (ΔOI +2607张) | ΔOI/Volume 50.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2607张（+131.5% vs前日OI），连续性待观察（方向未知）
12-04 180.0P — Vol 5,907 | 最新价 $3.50 | OI 239→2521 (ΔOI +2282张) | ΔOI/Volume 38.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2282张（+954.8% vs前日OI），连续性待观察（方向未知）
12-11 187.5C — Vol 2,376 | 最新价 $3.50 | OI 128→1612 (ΔOI +1484张) | ΔOI/Volume 62.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1484张（+1159.4% vs前日OI），连续性待观察（方向未知）
12-04 177.5P — Vol 5,672 | 最新价 $2.51 | OI 71→1539 (ΔOI +1468张) | ΔOI/Volume 25.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1468张（+2067.6% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 11,385 张（Put 9,901 / Call 1,484），跨 2 个期限｜近端保护（2 档，距现价 ≤5%，权利金合计约 $1M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-04  C +3.4k / P +14.4k ｜ Activity HIGH ｜ 2D
12-11  C +5.5k / P +4.1k ｜ Activity HIGH ｜ 9D
12-18  C +0.3k / P -1.7k ｜ Activity HIGH ｜ 16D
12-24  C +1.1k / P +0.2k ｜ Activity MEDIUM △ ｜ 22D

📆 12-04 Forward Structure
存量OI: C 111.7k / P 80.8k，今日变化ΔOI: C +3.4k / P +14.4k，平值价格ATM: C $3.93 / P $3.04 ｜ ATM IV 59.9%，净 delta 敞口 -434k shares
Top ΔOI: P 170 +3,544 ｜ P 165 +2,607 ｜ P 180 +2,282
仓位参考: Max Pain 170 ｜ Call Wall 170（-7.1%，弱）（OI 15.7k） ｜ Put Wall 170（-7.1%，弱）（OI 5.6k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 59.9%｜历史 Rank 66%（近端代理）｜IV/RV 0.99×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 434,095 股

📆 12-11 Forward Structure
存量OI: C 26.2k / P 27.4k，今日变化ΔOI: C +5.5k / P +4.1k，平值价格ATM: C $6.55 / P $5.70 ｜ ATM IV 52.0%，净 delta 敞口 115k shares
Top ΔOI: C 187 +1,484 ｜ C 195 +745
仓位参考: Max Pain 170 ｜ Call Wall 200（+9.3%，弱）（OI 2.7k） ｜ Put Wall 170（-7.1%，弱）（OI 2.6k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 52.0%｜历史 Rank 66%（近端代理）｜IV/RV 0.86×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 115,320 股

📆 12-18 Forward Structure
存量OI: C 269.8k / P 266.0k，今日变化ΔOI: C +0.3k / P -1.7k，平值价格ATM: C $7.17 / P $8.90 ｜ ATM IV 50.5%，净 delta 敞口 -113k shares
Top ΔOI: P 150 -1,485 ｜ C 195 -888
仓位参考: Max Pain 140 ｜ Call Wall 185（+1.1%，弱）（OI 16.7k） ｜ Put Wall 170（-7.1%，弱）（OI 6.1k）
量化解读： 存量两侧均衡｜ATM IV 50.5%｜历史 Rank 66%（近端代理）｜IV/RV 0.83×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 112,624 股

12-24（MEDIUM △）Top ΔOI: 200C +420 ｜ 190C +232
12-24（MEDIUM △）仓位参考: Max Pain 165 ｜ Call Wall 200（+9.3%）（OI 2.2k） ｜ Put Wall 165（-9.8%，弱）（OI 0.4k）

📅 事件差分（观察，非因果）: 12-04（2D）ATM IV 59.9% vs 12-11 52.0%（差 +7.8pp）——覆盖 ISM 非制造业 PMI、Non Farm Payrolls、失业率、密歇根消费者信心 Consumer Sentiment Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-02/PLTR_morning.json