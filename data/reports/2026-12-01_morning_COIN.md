# 期权晨报 2026-12-01（快照 10:20 ET）

📊 市场环境

SPY $736.62 ｜ QQQ $665.09
VIX 20.39 ↓7.2%（5D -22.6%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 35.2（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据来源：全部更新自 2026-12-01

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周二 12-01 10:00　【高】ISM 制造业 PMI　预测 55 ｜ 实际 55.4 ｜ 前值 55.5　✅ 今日已公布
- 周二 12-01 10:00　【高】职位空缺(JOLTS) Job Openings　预测 7.45 ｜ 实际 7.739 ｜ 前值 7.525　✅ 今日已公布
- 周四 12-03 10:00　【高】ISM 非制造业 PMI　预测 54.5 ｜ 实际 待公布 ｜ 前值 54.5
- 周五 12-04 08:30　【高】Non Farm Payrolls　预测 90 ｜ 实际 待公布 ｜ 前值 165
- 周五 12-04 08:30　【高】失业率　预测 4.1 ｜ 实际 待公布 ｜ 前值 4.1
- 周五 12-04 10:00　【高】密歇根消费者信心 Consumer Sentiment Prel　预测 53 ｜ 实际 待公布 ｜ 前值 51

🔍 重点速览
🟡 **近现价集中开仓**: 12-04 107P ΔOI +3,185（距现价 -5.0%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## COIN

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
COIN  昨收 103.91 → 今开 111.11（+6.9%） | 较昨收变动（含盘初走势） ｜ 今日高 113.62 ｜ 低 109.75

Options: P/C成交量 0.43 | OI比 0.68 | ATM IV 88.4% | Skew 5.7pp | Term 0.80 | ExpMove ±6.6%（近端） | Rank 77%
量化视角： IV 历史高位（Rank 77%，期权偏贵）｜期限结构倒挂（Term 0.80，近月 IV 高于远月）｜保护溢价中性（Skew 5.7pp）｜存量 Call 偏重（OI比 0.68）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.43×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.68×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-04（3D）±6.6% ｜ 12-11（10D）±10.2% ｜ 12-18（17D）±13.2% ｜ 12-24（23D）±15.0%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 14,064,672 | GEX Change vs 上次快照 2,873,948 | Flip: Primary Flip: 97.71（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 423 / LOW 201 / INVALID 302
结构观察区: Primary Flip 97.71（全链重定价，覆盖 100%）
Put Wall 110（弱结构｜现价高于该位 2.4%）
最近结构参考: Put Wall 110（现价高于该位 2.4%）
量化视角： 正 Gamma（1406万，无历史分位）｜正 Gamma 增强（+287万）｜现价位于 Flip 上方 15.25%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 110（Put Wall，弱结构） / 104（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 98（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-04 107.0P — Vol 3,390 | 最新价 $5.40 | OI 138→3323 (ΔOI +3185张) | ΔOI/Volume 94.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3185张（+2308.0% vs前日OI），连续性待观察（方向未知）
12-18 50.0P — Vol 3,478 | 最新价 $0.06 | OI 735→3804 (ΔOI +3069张) | ΔOI/Volume 88.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3069张（+417.6% vs前日OI），连续性待观察（方向未知）
12-04 80.0P — Vol 2,800 | 最新价 $0.09 | OI 802→3500 (ΔOI +2698张) | ΔOI/Volume 96.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2698张（+336.4% vs前日OI），连续性待观察（方向未知）
12-04 96.0P — Vol 3,577 | 最新价 $1.16 | OI 3168→5801 (ΔOI +2633张) | ΔOI/Volume 73.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2633张（+83.1% vs前日OI），连续性待观察（方向未知）
12-18 70.0P — Vol 1,792 | 最新价 $0.28 | OI 342→2101 (ΔOI +1759张) | ΔOI/Volume 98.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1759张（+514.3% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 13,344 张（Put 13,344 / Call 0），跨 2 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $2M，买/卖方向不可观测）｜多期限 Put 集中加仓呈尾部对冲特征（买/卖方向不可观测）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-04  C +4.0k / P +9.1k ｜ Activity HIGH ｜ 3D
12-11  C +1.3k / P +0.9k ｜ Activity HIGH ｜ 10D
12-18  C +2.1k / P +7.6k ｜ Activity HIGH ｜ 17D
12-24  C +0.5k / P +0.2k ｜ Activity MEDIUM △ ｜ 23D

📆 12-04 Forward Structure
存量OI: C 65.6k / P 44.4k，今日变化ΔOI: C +4.0k / P +9.1k，平值价格ATM: C $3.55 / P $3.93 ｜ ATM IV 88.4%，净 delta 敞口 364k shares
Top ΔOI: P 107 +3,185 ｜ P 96 +2,633
仓位参考: Max Pain 104 ｜ Call Wall 105（-6.8%，弱）（OI 7.8k） ｜ Put Wall 107（-5.0%，弱）（OI 3.3k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 88.4%｜历史 Rank 77%（近端代理）｜IV/RV 1.62×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 364,256 股

📆 12-11 Forward Structure
存量OI: C 7.9k / P 9.1k，今日变化ΔOI: C +1.3k / P +0.9k，平值价格ATM: C $5.78 / P $5.73 ｜ ATM IV 78.5%，净 delta 敞口 60k shares
仓位参考: Max Pain 110 ｜ Call Wall 120（+6.6%，弱）（OI 0.3k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 78.5%｜历史 Rank 77%（近端代理）｜IV/RV 1.43×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 60,285 股

📆 12-18 Forward Structure
存量OI: C 149.3k / P 62.3k，今日变化ΔOI: C +2.1k / P +7.6k，平值价格ATM: C $7.55 / P $7.35 ｜ ATM IV 75.8%，净 delta 敞口 85k shares
仓位参考: Max Pain 130 ｜ Put Wall 110（-2.3%）（OI 7.9k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 75.8%｜历史 Rank 77%（近端代理）｜IV/RV 1.39×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 85,419 股

12-24（MEDIUM △）Top ΔOI: 120C +370
12-24（MEDIUM △）仓位参考: Max Pain 105 ｜ Call Wall 120（+6.6%，弱）（OI 0.6k） ｜ Put Wall 105（-6.8%）（OI 0.6k）

📅 事件差分（观察，非因果）: 12-04（3D）ATM IV 88.4% vs 12-11 78.5%（差 +9.9pp）——覆盖 ISM 制造业 PMI、职位空缺(JOLTS) Job Openings 等
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-01/COIN_morning.json