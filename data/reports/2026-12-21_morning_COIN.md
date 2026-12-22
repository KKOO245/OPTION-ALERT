# 期权晨报 2026-12-21（快照 10:21 ET）

📊 市场环境

SPY $731.32 ｜ QQQ $677.99
VIX 17.79 ↑2.3%（5D -27.7%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 40.1（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-21 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-23 08:30　【高】Personal Spending MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】PCE 物价 Price Index MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】Personal Income MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.7
- 周三 12-23 08:30　【高】GDP 增速 Rate QoQ Final　预测 4.3 ｜ 实际 待公布 ｜ 前值 2.2
- 周三 12-23 08:30　【高】耐用品订单 Orders MoM　预测 -0.6 ｜ 实际 待公布 ｜ 前值 0.2

🔍 重点速览
🟡 **近现价集中开仓**: 12-24 96C ΔOI +5,126（距现价 +1.1%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## COIN---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
COIN  昨收 93.67 → 今开 94.00（+0.4%） | 较昨收变动（含盘初走势） ｜ 今日高 97.08 ｜ 低 92.43

Options: P/C成交量 0.34 | OI比 0.53 | ATM IV 78.3% | Skew -2.8pp | Term 0.94 | ExpMove ±5.7%（近端） | Rank 54%
量化视角： IV 中性（Rank 54%）｜期限结构正常（Term 0.94）｜Put 保护异常便宜（Skew -2.8pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.53）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.34×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.53×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-24（3D）±5.7% ｜ 12-31（10D）±9.7% ｜ 01-08（18D）±13.1% ｜ 01-15（25D）±16.9%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 16,590,472 | GEX Change vs 上次快照 7,431,322 | Flip: Primary Flip: 87.97（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 350 / LOW 198 / INVALID 372
结构观察区: Primary Flip 87.97（全链重定价，覆盖 100%）
Call Wall 100（弱结构｜现价低于该位 5.1%）
最近结构参考: Call Wall 100（现价低于该位 5.1%）
量化视角： 正 Gamma（1659万，无历史分位）｜正 Gamma 增强（+743万）｜现价位于 Flip 上方 7.90%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 91（MaxPain，仅结算参考）；上方 100（Call Wall，弱结构）。
• Gamma 区域：切换参考 88（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-24 100.0C — Vol 7,985 | 最新价 $1.13 | OI 1341→7596 (ΔOI +6255张) | ΔOI/Volume 78.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6255张（+466.4% vs前日OI），连续性待观察（方向未知）
12-24 96.0C — Vol 5,589 | 最新价 $2.25 | OI 138→5264 (ΔOI +5126张) | ΔOI/Volume 91.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5126张（+3714.5% vs前日OI），连续性待观察（方向未知）
12-24 95.0C — Vol 3,585 | 最新价 $2.67 | OI 6098→8835 (ΔOI +2737张) | ΔOI/Volume 76.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2737张（+44.9% vs前日OI），连续性待观察（方向未知）
12-24 87.0P — Vol 2,647 | 最新价 $0.91 | OI 99→2619 (ΔOI +2520张) | ΔOI/Volume 95.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2520张（+2545.4% vs前日OI），连续性待观察（方向未知）
12-24 91.0P — Vol 2,711 | 最新价 $2.05 | OI 239→2565 (ΔOI +2326张) | ΔOI/Volume 85.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2326张（+973.2% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 18,964 张（Put 4,846 / Call 14,118），跨 1 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $0M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +19.3k / P +11.0k ｜ Activity HIGH ｜ 3D
12-31  C +1.1k / P +1.0k ｜ Activity MEDIUM △ ｜ 10D
01-08  C +0.7k / P +0.1k ｜ Activity MEDIUM △ ｜ 18D
01-15  C +2.9k / P +0.3k ｜ Activity MEDIUM △ ｜ 25D

📆 12-24 Forward Structure
存量OI: C 64.2k / P 33.8k，今日变化ΔOI: C +19.3k / P +11.0k，平值价格ATM: C $2.80 / P $2.59 ｜ ATM IV 78.3%，净 delta 敞口 455k shares
Top ΔOI: C 100 +6,255 ｜ C 96 +5,126 ｜ C 95 +2,737
仓位参考: Max Pain 91 ｜ Call Wall 95（+0.1%，弱）（OI 8.8k） ｜ Put Wall 90（-5.2%，弱）（OI 3.9k）
量化解读： 存量 Call 重｜ATM IV 78.3%｜历史 Rank 54%（近端代理）｜IV/RV 1.04×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 455,114 股

12-31（MEDIUM △）Top ΔOI: 100C +201
12-31（MEDIUM △）仓位参考: Max Pain 93 ｜ Call Wall 92（-3.1%，弱）（OI 2.3k） ｜ Put Wall 100（+5.4%，弱）（OI 1.1k）

01-08（MEDIUM △）仓位参考: Max Pain 95 ｜ Call Wall 95（+0.1%）（OI 1.4k） ｜ Put Wall 90（-5.2%，弱）（OI 0.5k）

01-15（MEDIUM △）Top ΔOI: 100C +1,142 ｜ 95C +970
01-15（MEDIUM △）仓位参考: Max Pain 115 ｜ Call Wall 100（+5.4%，弱）（OI 4.5k） ｜ Put Wall 90（-5.2%，弱）（OI 4.5k）

📅 事件差分（观察，非因果）: 12-24（3D）ATM IV 78.3% vs 12-31 73.1%（差 +5.2pp）——覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-21/COIN_morning.json