# 期权晨报 2026-12-22（快照 10:20 ET）

📊 市场环境

SPY $728.38 ｜ QQQ $667.53
VIX 17.99 ↑5.8%（5D -29.2%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 44.1（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-22 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-23 08:30　【高】Personal Spending MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】PCE 物价 Price Index MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】Personal Income MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.7
- 周三 12-23 08:30　【高】GDP 增速 Rate QoQ Final　预测 4.3 ｜ 实际 待公布 ｜ 前值 2.2
- 周三 12-23 08:30　【高】耐用品订单 Orders MoM　预测 -0.6 ｜ 实际 待公布 ｜ 前值 0.2

🔍 重点速览
🟡 **事件差分**: 12-24 ATM IV 93.2% vs 12-31 78.7%（差 +14.5pp）
   ⇒ 覆盖事件的期限隐含波动相对相邻期限偏高（观察，非因果）
🟡 **近现价集中开仓**: 12-24 90C ΔOI +3,146（距现价 +4.9%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SNDK---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SNDK  昨收 91.85 → 今开 85.25（-7.2%） | 较昨收变动（含盘初走势） ｜ 今日高 86.62 ｜ 低 83.67

Options: P/C成交量 0.67 | OI比 0.54 | ATM IV 93.2% | Skew -3.8pp | Term 0.90 | ExpMove ±5.9%（近端） | Rank 42%
量化视角： IV 中性（Rank 42%）｜期限结构倒挂（Term 0.90，近月 IV 高于远月）｜Put 保护异常便宜（Skew -3.8pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.54）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.67×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.54×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-24（2D）±5.9% ｜ 12-31（9D）±9.9% ｜ 01-08（17D）±14.4% ｜ 01-15（24D）±18.0%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 11,357,040 | GEX Change vs 上次快照 -18,642,575 | Flip: Primary Flip: 83.34（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 659 / LOW 475 / INVALID 432
结构观察区: Primary Flip 83.34（全链重定价，覆盖 100%）
最近结构参考: Flip 83（现价高于该位 3.0%）
量化视角： 正 Gamma（1136万，无历史分位）｜正 Gamma 减弱（1864万）｜现价位于 Flip 上方 2.95%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 88（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 83（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 88.75P — Vol 8,890 | 最新价 $3.10 | OI 378→8533 (ΔOI +8155张) | ΔOI/Volume 91.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8155张（+2157.4% vs前日OI），连续性待观察（方向未知）
12-31 92.0C — Vol 9,302 | 最新价 $4.70 | OI 146→8202 (ΔOI +8056张) | ΔOI/Volume 86.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8056张（+5517.8% vs前日OI），连续性待观察（方向未知）
01-15 82.5P — Vol 4,178 | 最新价 $3.80 | OI 5870→9171 (ΔOI +3301张) | ΔOI/Volume 79.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3301张（+56.2% vs前日OI），连续性待观察（方向未知）
12-24 90.0C — Vol 20,408 | 最新价 $3.85 | OI 5386→8532 (ΔOI +3146张) | ΔOI/Volume 15.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3146张（+58.4% vs前日OI），连续性待观察（方向未知）
12-24 80.0P — Vol 3,997 | 最新价 $0.16 | OI 2874→4796 (ΔOI +1922张) | ΔOI/Volume 48.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1922张（+66.9% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 24,580 张（Put 13,378 / Call 11,202），跨 3 个期限｜近端保护（2 档，距现价 ≤5%，权利金合计约 $4M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +19.1k / P +9.6k ｜ Activity HIGH ｜ 2D
12-31  C +14.7k / P +11.0k ｜ Activity HIGH ｜ 9D
01-08  C +1.3k / P +0.5k ｜ Activity HIGH ｜ 17D
01-15  C +5.1k / P -7.5k ｜ Activity HIGH ｜ 24D

📆 12-24 Forward Structure
存量OI: C 128.8k / P 69.7k，今日变化ΔOI: C +19.1k / P +9.6k，平值价格ATM: C $2.40 / P $2.63 ｜ ATM IV 93.2%，净 delta 敞口 -21k shares
Top ΔOI: C 90 +3,146 ｜ P 118 -2,440 ｜ P 80 +1,922
仓位参考: Max Pain 88 ｜ Call Wall 87.5（+2.0%，弱）（OI 9.1k） ｜ Put Wall 80（-6.8%）（OI 4.8k）
量化解读： 存量 Call 重｜ATM IV 93.2%｜历史 Rank 42%（近端代理）｜IV/RV 0.94×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 21,331 股

📆 12-31 Forward Structure
存量OI: C 91.6k / P 52.7k，今日变化ΔOI: C +14.7k / P +11.0k，平值价格ATM: C $4.20 / P $4.27 ｜ ATM IV 78.7%，净 delta 敞口 -225k shares
Top ΔOI: P 88 +8,155 ｜ C 92 +8,056 ｜ C 100 +1,807
仓位参考: Max Pain 90 ｜ Call Wall 92（+7.2%，弱）（OI 8.2k） ｜ Put Wall 88.75（+3.4%）（OI 8.5k）
量化解读： 存量 Call 重｜ATM IV 78.7%｜历史 Rank 42%（近端代理）｜IV/RV 0.79×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 224,753 股

📆 01-08 Forward Structure
存量OI: C 21.0k / P 13.8k，今日变化ΔOI: C +1.3k / P +0.5k，平值价格ATM: C $6.28 / P $6.10 ｜ ATM IV 82.6%，净 delta 敞口 39k shares
Top ΔOI: C 60 +320
仓位参考: Max Pain 90 ｜ Call Wall 90（+4.9%，弱）（OI 1.4k） ｜ Put Wall 80（-6.8%，弱）（OI 2.0k）
量化解读： 存量 Call 重｜ATM IV 82.6%｜历史 Rank 42%（近端代理）｜IV/RV 0.83×（近似）｜净 delta 敞口 正 38,744 股

📆 01-15 Forward Structure
存量OI: C 901.6k / P 953.5k，今日变化ΔOI: C +5.1k / P -7.5k，平值价格ATM: C $7.68 / P $7.77 ｜ ATM IV 85.0%，净 delta 敞口 1.5M shares
Top ΔOI: P 161 -5,186 ｜ P 82 +3,301 ｜ P 162 -1,656
仓位参考: Max Pain 98 ｜ Call Wall 88.75（+3.4%，弱）（OI 23.3k） ｜ Put Wall 87.5（+2.0%，弱）（OI 23.2k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 85.0%｜历史 Rank 42%（近端代理）｜IV/RV 0.86×（近似）｜净 delta 敞口 正 1,459,130 股

📅 事件差分（观察，非因果）: 12-24（2D）ATM IV 93.2% vs 12-31 78.7%（差 +14.5pp）——覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-22/SNDK_morning.json