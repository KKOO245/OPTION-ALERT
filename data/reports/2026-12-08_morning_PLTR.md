# 期权晨报 2026-12-08（快照 10:20 ET）

📊 市场环境

SPY $723.15 ｜ QQQ $649.73
VIX 22.74 ↓2.2%（5D +18.1%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 30.7（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据来源：全部更新自 2026-12-08

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-09 10:00　【高】成屋销售　预测 3.65 ｜ 实际 待公布 ｜ 前值 3.75
- 周三 12-09 14:00　【高】美联储利率决议　预测 4.25 ｜ 实际 待公布
- 周四 12-10 08:30　【高】Core Inflation Rate MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周四 12-10 08:30　【高】Core Inflation Rate YoY　预测 2.9 ｜ 实际 待公布 ｜ 前值 2.6
- 周四 12-10 08:30　【高】Inflation Rate MoM　预测 -0.1 ｜ 实际 待公布 ｜ 前值 0.4
- 周四 12-10 08:30　【高】Inflation Rate YoY　预测 3.7 ｜ 实际 待公布 ｜ 前值 3.7

🔍 重点速览
🟡 **近现价集中开仓**: 12-11 185C ΔOI +5,445（距现价 +0.5%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## PLTR

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
PLTR  昨收 177.56 → 今开 179.57（+1.1%） | 较昨收变动（含盘初走势） ｜ 今日高 187.00 ｜ 低 178.80

Options: P/C成交量 0.37 | OI比 0.56 | ATM IV 69.8% | Skew 7.1pp | Term 0.75 | ExpMove ±5.4%（近端） | Rank 77%
量化视角： IV 历史高位（Rank 77%，期权偏贵）｜期限结构倒挂（Term 0.75，近月 IV 高于远月）｜保护溢价显著（Skew 7.1pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.56）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.37×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.56×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-11（3D）±5.4% ｜ 12-18（10D）±8.2% ｜ 12-24（16D）±9.3% ｜ 12-31（23D）±10.9%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 69,059,064 | GEX Change vs 上次快照 26,194,649 | Flip: Primary Flip: 164.90（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 530 / LOW 151 / INVALID 177
结构观察区: Primary Flip 164.90（全链重定价，覆盖 100%）
Call Wall 200（弱结构｜现价低于该位 8.0%）
最近结构参考: Call Wall 200（现价低于该位 8.0%）
量化视角： 正 Gamma（6906万，无历史分位）｜正 Gamma 增强（+2619万）｜现价位于 Flip 上方 11.58%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 172（MaxPain，仅结算参考）；上方 200（Call Wall，弱结构）。
• Gamma 区域：切换参考 165（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 197.5C — Vol 8,280 | 最新价 $0.30 | OI 282→7883 (ΔOI +7601张) | ΔOI/Volume 91.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7601张（+2695.4% vs前日OI），连续性待观察（方向未知）
12-11 185.0C — Vol 10,509 | 最新价 $2.11 | OI 9728→15173 (ΔOI +5445张) | ΔOI/Volume 51.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5445张（+56.0% vs前日OI），连续性待观察（方向未知）
12-11 195.0C — Vol 10,950 | 最新价 $0.46 | OI 9568→13628 (ΔOI +4060张) | ΔOI/Volume 37.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4060张（+42.4% vs前日OI），连续性待观察（方向未知）
12-11 190.0C — Vol 5,691 | 最新价 $1.02 | OI 9519→10892 (ΔOI +1373张) | ΔOI/Volume 24.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1373张（+14.4% vs前日OI），连续性待观察（方向未知）
12-11 170.0P — Vol 3,664 | 最新价 $2.30 | OI 4535→5778 (ΔOI +1243张) | ΔOI/Volume 33.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1243张（+27.4% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 19,722 张（Put 1,243 / Call 18,479），跨 1 个期限｜有实质成本保护 1 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-11  C +22.0k / P +6.4k ｜ Activity HIGH ｜ 3D
12-18  C -4.8k / P +2.8k ｜ Activity HIGH ｜ 10D
12-24  C +0.3k / P +0.6k ｜ Activity MEDIUM △ ｜ 16D
12-31  C +0.4k / P +99 ｜ Activity MEDIUM △ ｜ 23D

📆 12-11 Forward Structure
存量OI: C 88.1k / P 49.5k，今日变化ΔOI: C +22.0k / P +6.4k，平值价格ATM: C $4.51 / P $5.45 ｜ ATM IV 69.8%，净 delta 敞口 527k shares
Top ΔOI: C 197 +7,601 ｜ C 185 +5,445 ｜ C 195 +4,060
仓位参考: Max Pain 172 ｜ Call Wall 185（+0.5%，弱）（OI 15.2k） ｜ Put Wall 170（-7.6%，弱）（OI 5.8k）
量化解读： 存量 Call 重｜ATM IV 69.8%｜历史 Rank 77%（近端代理）｜IV/RV 1.15×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 527,337 股

📆 12-18 Forward Structure
存量OI: C 268.9k / P 280.0k，今日变化ΔOI: C -4.8k / P +2.8k，平值价格ATM: C $7.17 / P $8.00 ｜ ATM IV 59.8%，净 delta 敞口 -467k shares
Top ΔOI: C 165 -5,791 ｜ C 195 -630
仓位参考: Max Pain 140 ｜ Call Wall 185（+0.5%，弱）（OI 16.7k） ｜ Put Wall 170（-7.6%，弱）（OI 6.3k）
量化解读： 存量两侧均衡｜ATM IV 59.8%｜历史 Rank 77%（近端代理）｜IV/RV 0.98×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 467,121 股

12-24（MEDIUM △）Top ΔOI: 197C +86
12-24（MEDIUM △）仓位参考: Max Pain 165 ｜ Call Wall 200（+8.7%）（OI 2.3k） ｜ Put Wall 170（-7.6%，弱）（OI 0.4k）

12-31（MEDIUM △）Top ΔOI: 190C +162 ｜ 170P +75
12-31（MEDIUM △）仓位参考: Max Pain 170 ｜ Call Wall 200（+8.7%，弱）（OI 1.8k） ｜ Put Wall 170（-7.6%，弱）（OI 1.3k）

📅 事件差分（观察，非因果）: 12-11（3D）ATM IV 69.8% vs 12-18 59.8%（差 +9.9pp）——覆盖 成屋销售、美联储利率决议、Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-08/PLTR_morning.json