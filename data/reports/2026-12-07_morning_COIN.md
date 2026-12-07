# 期权晨报 2026-12-07（快照 10:20 ET）

📊 市场环境

SPY $723.28 ｜ QQQ $646.59
VIX 22.86 ↑5.5%（5D +4.1%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 33.3（fear）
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
🟡 **事件差分**: 12-11 ATM IV 113.7% vs 12-18 101.4%（差 +12.3pp）
   ⇒ 覆盖事件的期限隐含波动相对相邻期限偏高（观察，非因果）
🟡 **近现价集中开仓**: 12-11 99C ΔOI +6,207（距现价 +3.6%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## COIN

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
COIN  昨收 91.32 → 今开 90.48（-0.9%） | 较昨收变动（含盘初走势） ｜ 今日高 96.24 ｜ 低 90.32

Options: P/C成交量 0.58 | OI比 0.84 | ATM IV 113.7% | Skew 12.3pp | Term 0.77 | ExpMove ±10.1%（近端） | Rank 92%
量化视角： IV 历史高位（Rank 92%，期权偏贵）｜期限结构倒挂（Term 0.77，近月 IV 高于远月）｜保护溢价显著（Skew 12.3pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.84）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.58×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.84×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-11（4D）±10.1% ｜ 12-18（11D）±14.3% ｜ 12-24（17D）±0.0% ｜ 12-31（24D）±18.9%
   ⇒ IV–VIX Spread: +90.9pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -1,090,296 | GEX Change vs 上次快照 7,825,871 | Flip: Primary Flip: 96.52（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 408 / LOW 237 / INVALID 345
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 96.52（全链重定价，覆盖 100%）
最近结构参考: Flip 97（现价低于该位 1.0%）
量化视角： 负 Gamma（109万，无历史分位）｜负 Gamma 缓解（+783万）｜现价位于 Flip 下方 0.99%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 96（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 97（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 85.0P — Vol 8,774 | 最新价 $2.99 | OI 1125→7815 (ΔOI +6690张) | ΔOI/Volume 76.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6690张（+594.7% vs前日OI），连续性待观察（方向未知）
12-11 99.0C — Vol 6,631 | 最新价 $2.85 | OI 198→6405 (ΔOI +6207张) | ΔOI/Volume 93.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6207张（+3134.8% vs前日OI），连续性待观察（方向未知）
12-11 95.0C — Vol 6,987 | 最新价 $3.78 | OI 175→6221 (ΔOI +6046张) | ΔOI/Volume 86.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6046张（+3454.9% vs前日OI），连续性待观察（方向未知）
12-11 89.0P — Vol 5,655 | 最新价 $4.43 | OI 99→5289 (ΔOI +5190张) | ΔOI/Volume 91.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5190张（+5242.4% vs前日OI），连续性待观察（方向未知）
12-11 100.0C — Vol 7,527 | 最新价 $2.11 | OI 2403→7561 (ΔOI +5158张) | ΔOI/Volume 68.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5158张（+214.7% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 29,291 张（Put 11,880 / Call 17,411），跨 1 个期限｜有实质成本保护 2 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-11  C +39.7k / P +18.9k ｜ Activity HIGH ｜ 4D
12-18  C +4.7k / P +1.1k ｜ Activity HIGH ｜ 11D
12-24  C +0.6k / P -0.3k ｜ Activity MEDIUM △ ｜ 17D
12-31  C +1.4k / P +1.6k ｜ Activity HIGH ｜ 24D

📆 12-11 Forward Structure
存量OI: C 63.4k / P 53.0k，今日变化ΔOI: C +39.7k / P +18.9k，平值价格ATM: C $4.49 / P $5.20 ｜ ATM IV 113.7%，净 delta 敞口 1.3M shares
Top ΔOI: P 85 +6,690 ｜ C 99 +6,207 ｜ C 95 +6,046
仓位参考: Max Pain 96 ｜ Call Wall 100（+4.6%，弱）（OI 7.6k） ｜ Put Wall 87（-9.0%，弱）（OI 5.9k）
量化解读： 存量 Call 重｜ATM IV 113.7%｜历史 Rank 92%（近端代理）｜IV/RV 1.70×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 1,258,140 股

📆 12-18 Forward Structure
存量OI: C 150.7k / P 68.4k，今日变化ΔOI: C +4.7k / P +1.1k，平值价格ATM: C $6.44 / P $7.20 ｜ ATM IV 101.4%，净 delta 敞口 218k shares
Top ΔOI: C 100 +1,298 ｜ C 94 +973 ｜ C 90 +949
仓位参考: Max Pain 125 ｜ Call Wall 100（+4.6%，弱）（OI 2.9k） ｜ Put Wall 100（+4.6%，弱）（OI 3.0k）
量化解读： 存量 Call 重｜ATM IV 101.4%｜历史 Rank 92%（近端代理）｜IV/RV 1.52×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 218,299 股

12-24（MEDIUM △）Top ΔOI: 95C +136
12-24（MEDIUM △）仓位参考: Max Pain 105 ｜ Call Wall 105（+9.9%，弱）（OI 0.7k） ｜ Put Wall 90（-5.8%，弱）（OI 1.0k）

📆 12-31 Forward Structure
存量OI: C 6.8k / P 17.8k，今日变化ΔOI: C +1.4k / P +1.6k，平值价格ATM: C $8.50 / P $9.54 ｜ ATM IV 93.8%，净 delta 敞口 25k shares
Top ΔOI: C 95 +402
仓位参考: Max Pain 110 ｜ Call Wall 95（-0.6%，弱）（OI 0.4k）
量化解读： 存量 Put 重｜ATM IV 93.8%｜历史 Rank 92%（近端代理）｜IV/RV 1.40×（近似）｜净 delta 敞口 正 24,976 股

📅 事件差分（观察，非因果）: 12-11（4D）ATM IV 113.7% vs 12-18 101.4%（差 +12.3pp）——覆盖 成屋销售、美联储利率决议、Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-07/COIN_morning.json