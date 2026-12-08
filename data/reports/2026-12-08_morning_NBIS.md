# 期权晨报 2026-12-08（快照 10:20 ET）

📊 市场环境

SPY $722.98 ｜ QQQ $646.96
VIX 22.74 ↓2.2%（5D +18.1%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 31.0（fear）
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
🔴 **事件差分**: 12-11（3D）ATM IV 156.1% vs 12-18 136.2%（差 +19.8pp），覆盖 成屋销售、美联储利率决议、Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-11 96C ΔOI +4,489（距现价 +4.9%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## NBIS

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
NBIS  昨收 93.71 → 今开 94.03（+0.3%） | 较昨收变动（含盘初走势） ｜ 今日高 94.05 ｜ 低 90.40

Options: P/C成交量 0.81 | OI比 0.73 | ATM IV 156.1% | Skew 6.7pp | Term 0.74 | ExpMove ±11.8%（近端） | Rank 92%
量化视角： IV 历史高位（Rank 92%，期权偏贵）｜期限结构倒挂（Term 0.74，近月 IV 高于远月）｜保护溢价显著（Skew 6.7pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.73）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.81×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.73×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-11（3D）±11.8% ｜ 12-18（10D）±18.1% ｜ 12-24（16D）±20.8% ｜ 12-31（23D）±23.2%
   ⇒ IV–VIX Spread: +133.3pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -2,874,864 | GEX Change vs 上次快照 2,745,184 | Flip: Primary Flip: 94.90（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 563 / LOW 89 / INVALID 182
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 94.90（全链重定价，覆盖 100%）
最近结构参考: Flip 95（现价低于该位 3.6%）
量化视角： 负 Gamma（287万，无历史分位）｜负 Gamma 缓解（+275万）｜现价位于 Flip 下方 3.55%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 97（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 95（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 96.0C — Vol 5,580 | 最新价 $4.85 | OI 38→4527 (ΔOI +4489张) | ΔOI/Volume 80.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4489张（+11813.2% vs前日OI），连续性待观察（方向未知）
12-11 99.0C — Vol 1,508 | 最新价 $3.60 | OI 154→1074 (ΔOI +920张) | ΔOI/Volume 61.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增920张（+597.4% vs前日OI），连续性待观察（方向未知）
12-11 72.0P — Vol 908 | 最新价 $0.41 | OI 444→1318 (ΔOI +874张) | ΔOI/Volume 96.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增874张（+196.8% vs前日OI），连续性待观察（方向未知）
12-18 115.0C — Vol 1,096 | 最新价 $2.30 | OI 2966→3660 (ΔOI +694张) | ΔOI/Volume 63.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增694张（+23.4% vs前日OI），连续性待观察（方向未知）
12-18 65.0P — Vol 1,455 | 最新价 $0.86 | OI 1693→2373 (ΔOI +680张) | ΔOI/Volume 46.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增680张（+40.2% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 7,657 张（Put 1,554 / Call 6,103），跨 2 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-11  C +10.5k / P +2.6k ｜ Activity HIGH ｜ 3D
12-18  C +2.5k / P -1.6k ｜ Activity HIGH ｜ 10D
12-24  C +0.2k / P +0.3k ｜ Activity MEDIUM △ ｜ 16D
12-31  C +0.3k / P +0.4k ｜ Activity MEDIUM △ ｜ 23D

📆 12-11 Forward Structure
存量OI: C 45.0k / P 32.9k，今日变化ΔOI: C +10.5k / P +2.6k，平值价格ATM: C $5.40 / P $5.40 ｜ ATM IV 156.1%，净 delta 敞口 353k shares
Top ΔOI: C 96 +4,489 ｜ C 99 +920
仓位参考: Max Pain 97 ｜ Call Wall 96（+4.9%，弱）（OI 4.5k） ｜ Put Wall 100（+9.3%，弱）（OI 1.9k）
量化解读： 存量 Call 重｜ATM IV 156.1%｜历史 Rank 92%（近端代理）｜IV/RV 1.14×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 352,613 股

📆 12-18 Forward Structure
存量OI: C 170.4k / P 119.4k，今日变化ΔOI: C +2.5k / P -1.6k，平值价格ATM: C $8.35 / P $8.20 ｜ ATM IV 136.2%，净 delta 敞口 441k shares
Top ΔOI: P 175 -1,945 ｜ P 170 -1,608
仓位参考: Max Pain 120 ｜ Call Wall 100（+9.3%，弱）（OI 5.4k） ｜ Put Wall 90（-1.7%，弱）（OI 5.3k）
量化解读： 存量 Call 重｜ATM IV 136.2%｜历史 Rank 92%（近端代理）｜IV/RV 1.00×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 440,771 股

12-24（MEDIUM △）Top ΔOI: 87P +82 ｜ 89P +58
12-24（MEDIUM △）仓位参考: Max Pain 110 ｜ Call Wall 100（+9.3%，弱）（OI 0.3k） ｜ Put Wall 100（+9.3%，弱）（OI 0.5k）

12-31（MEDIUM △）Top ΔOI: 115P +74
12-31（MEDIUM △）仓位参考: Max Pain 105 ｜ Call Wall 100（+9.3%，弱）（OI 0.3k） ｜ Put Wall 90（-1.7%，弱）（OI 0.4k）

📅 事件差分（观察，非因果）: 12-11（3D）ATM IV 156.1% vs 12-18 136.2%（差 +19.8pp）——覆盖 成屋销售、美联储利率决议、Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 1（? put_buy_confirmation）
验证状态: N=114 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=114）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-08/NBIS_morning.json