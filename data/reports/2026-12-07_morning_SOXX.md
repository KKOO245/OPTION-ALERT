# 期权晨报 2026-12-07（快照 10:20 ET）

📊 市场环境

SPY $720.80 ｜ QQQ $644.16
VIX 22.86 ↑5.5%（5D +4.1%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 32.0（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据来源：全部更新自 2026-12-07

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-09 10:00　【高】成屋销售　预测 3.65 ｜ 实际 待公布 ｜ 前值 3.75
- 周三 12-09 14:00　【高】美联储利率决议　预测 4.25 ｜ 实际 待公布
- 周四 12-10 08:30　【高】Core Inflation Rate MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周四 12-10 08:30　【高】Core Inflation Rate YoY　预测 2.9 ｜ 实际 待公布 ｜ 前值 2.6
- 周四 12-10 08:30　【高】Inflation Rate MoM　预测 -0.1 ｜ 实际 待公布 ｜ 前值 0.4
- 周四 12-10 08:30　【高】Inflation Rate YoY　预测 3.7 ｜ 实际 待公布 ｜ 前值 3.7

🔍 重点速览
🟡 **事件差分**: 12-11 ATM IV 85.0% vs 12-18 70.7%（差 +14.3pp）
   ⇒ 覆盖事件的期限隐含波动相对相邻期限偏高（观察，非因果）
🟡 **近现价集中开仓**: 12-11 134P ΔOI -7,731（距现价 +2.1%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-11 134P ΔOI -7,731 占该期限总 OI 17.4%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## SOXX

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SOXX  昨收 137.60 → 今开 132.18（-3.9%） | 较昨收变动（含盘初走势） ｜ 今日高 132.62 ｜ 低 129.72

Options: P/C成交量 2.59 | OI比 1.77 | ATM IV 85.0% | Skew 22.6pp | Term 0.71 | ExpMove ±7.6%（近端） | Rank 98%
量化视角： IV 历史高位（Rank 98%，期权偏贵）｜期限结构倒挂（Term 0.71，近月 IV 高于远月）｜保护溢价显著（Skew 22.6pp，Put 明显贵于 Call）｜当日成交偏 Put（P/C量 2.59）——观察点，非方向信号
   ⇒ Put/Call Volume: 2.59×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 1.77×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 12-11（4D）±7.6% ｜ 12-18（11D）±16.5% ｜ 12-24（17D）±8.2% ｜ 12-31（24D）±18.7%
   ⇒ IV–VIX Spread: +62.1pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -30,281,658 | GEX Change vs 上次快照 -34,317,817 | Flip: Primary Flip: 139.13（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 666 / LOW 332 / INVALID 506
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 139.13（全链重定价，覆盖 100%）
Put Wall 125（弱结构｜现价高于该位 5.0%）
最近结构参考: Put Wall 125（现价高于该位 5.0%）
量化视角： 负 Gamma（3028万，无历史分位）｜由正转负（3432万）｜现价位于 Flip 下方 5.71%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 125（Put Wall，弱结构）；上方 140（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 139（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 130.0P — Vol 3,393 | 最新价 $3.90 | OI 14856→16360 (ΔOI +1504张) | ΔOI/Volume 44.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1504张（+10.1% vs前日OI），连续性待观察（方向未知）
12-11 137.0P — Vol 1,033 | 最新价 $4.50 | OI 529→1530 (ΔOI +1001张) | ΔOI/Volume 96.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1001张（+189.2% vs前日OI），连续性待观察（方向未知）
12-11 130.0P — Vol 1,406 | 最新价 $2.30 | OI 414→1110 (ΔOI +696张) | ΔOI/Volume 49.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增696张（+168.1% vs前日OI），连续性待观察（方向未知）
12-11 120.0P — Vol 860 | 最新价 $0.63 | OI 4725→5224 (ΔOI +499张) | ΔOI/Volume 58.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增499张（+10.6% vs前日OI），连续性待观察（方向未知）
12-31 141.0C — Vol 470 | 最新价 $7.05 | OI 15→472 (ΔOI +457张) | ΔOI/Volume 97.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增457张（+3046.7% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 4,157 张（Put 3,700 / Call 457），跨 3 个期限｜近端保护（3 档，距现价 ≤5%，权利金合计约 $1M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-11  C +0.9k / P -4.7k ｜ Activity HIGH ｜ 4D
12-18  C -4.0k / P +0.3k ｜ Activity MEDIUM △ ｜ 11D
12-24  C +0.3k / P +0.6k ｜ Activity MEDIUM △ ｜ 17D
12-31  C +1.2k / P +0.7k ｜ Activity MEDIUM △ ｜ 24D

📆 12-11 Forward Structure
存量OI: C 16.1k / P 28.5k，今日变化ΔOI: C +0.9k / P -4.7k，平值价格ATM: C $4.83 / P $5.10 ｜ ATM IV 85.0%，净 delta 敞口 312k shares
Top ΔOI: P 134 -7,731 ｜ P 137 +1,001 ｜ P 130 +696
仓位参考: Max Pain 140 ｜ Call Wall 135（+2.9%）（OI 2.6k） ｜ Put Wall 134（+2.1%，弱）（OI 2.3k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 85.0%｜历史 Rank 98%（近端代理）｜IV/RV 1.00×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 311,799 股

12-18（MEDIUM △）Top ΔOI: 155C -3,910 ｜ 125P -2,235
12-18（MEDIUM △）仓位参考: Max Pain 145 ｜ Put Wall 125（-4.7%，弱）（OI 24.3k）

12-24（MEDIUM △）Top ΔOI: 130C +401 ｜ 137P +273
12-24（MEDIUM △）仓位参考: Max Pain 131 ｜ Call Wall 131（-0.1%）（OI 10.0k）

12-31（MEDIUM △）Top ΔOI: 141C +457 ｜ 140C +281
12-31（MEDIUM △）仓位参考: Max Pain 140 ｜ Put Wall 135（+2.9%）（OI 15.5k）

📅 事件差分（观察，非因果）: 12-11（4D）ATM IV 85.0% vs 12-18 70.7%（差 +14.3pp）——覆盖 成屋销售、美联储利率决议、Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 1（? put_buy_confirmation）
验证状态: N=111 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=111）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-07/SOXX_morning.json