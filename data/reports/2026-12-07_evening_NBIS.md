# 期权晚报 2026-12-07（快照 16:40 ET）

📊 市场环境

SPY $721.14 ｜ QQQ $644.16
VIX 23.26 ↑7.3%（5D +5.9%） ｜ Vol Regime: ELEVATED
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
🟡 **事件差分**: 12-11 ATM IV 148.8% vs 12-18 135.3%（差 +13.5pp）
   ⇒ 覆盖事件的期限隐含波动相对相邻期限偏高（观察，非因果）
🟡 **近现价集中开仓**: 12-31 90P ΔOI +93（距现价 -4.0%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## NBIS

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
NBIS: 今开 96.36 → 收盘 93.71（-2.8%） ｜ 今日高 98.98 ｜ 低 92.79 ｜ 昨收 101.65 → 收盘 93.71（-7.8%）
Target 等待验证: 3D 收盘涨跌 <= -0.02（3D） — PENDING（评估日 ≈ 2026-12-10，窗口结束前不做对错判定）

Options: P/C成交量 0.51 | OI比 0.88 | ATM IV 148.8% | Skew 7.8pp | Term 0.78 | ExpMove ±13.2%（近端） | Rank 89%
量化视角： IV 历史高位（Rank 89%，期权偏贵）｜期限结构倒挂（Term 0.78，近月 IV 高于远月）｜保护溢价显著（Skew 7.8pp，Put 明显贵于 Call）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.51×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.88×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-11（4D）±13.2% ｜ 12-18（11D）±18.7% ｜ 12-24（17D）±20.8% ｜ 12-31（24D）±24.2%
   ⇒ IV–VIX Spread: +125.5pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -4,902,310 | GEX Change vs 上次快照 -1,012,541 | Flip: Primary Flip: 100.91（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 552 / LOW 93 / INVALID 189
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 100.91（全链重定价，覆盖 100%）
最近结构参考: Flip 101（现价低于该位 7.1%）
量化视角： 负 Gamma（490万，无历史分位）｜负 Gamma 加深（101万）｜现价位于 Flip 下方 7.13%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 104（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 101（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 145.0C — Vol 95 | 最新价 $0.32 | OI 1768→3726 (ΔOI +1958张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1958张（+110.8% vs前日OI），连续性待观察（方向未知）
12-11 120.0C — Vol 2,652 | 最新价 $0.37 | OI 2514→3864 (ΔOI +1350张) | ΔOI/Volume 50.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1350张（+53.7% vs前日OI），连续性待观察（方向未知）
12-18 150.0C — Vol 1,585 | 最新价 $0.23 | OI 8222→9060 (ΔOI +838张) | ΔOI/Volume 52.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增838张（+10.2% vs前日OI），连续性待观察（方向未知）
12-18 135.0C — Vol 850 | 最新价 $0.58 | OI 5879→6666 (ΔOI +787张) | ΔOI/Volume 92.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增787张（+13.4% vs前日OI），连续性待观察（方向未知）
12-11 105.0C — Vol 2,140 | 最新价 $2.04 | OI 880→1658 (ΔOI +778张) | ΔOI/Volume 36.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增778张（+88.4% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 5,711 张（Put 0 / Call 5,711），跨 2 个期限——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-11  C +7.7k / P +4.9k ｜ Activity HIGH ｜ 4D
12-18  C +4.8k / P +0.7k ｜ Activity HIGH ｜ 11D
12-24  C +0.9k / P +0.6k ｜ Activity HIGH ｜ 17D
12-31  C +0.5k / P +0.5k ｜ Activity HIGH ｜ 24D

📆 12-11 Forward Structure
存量OI: C 34.4k / P 30.2k，今日变化ΔOI: C +7.7k / P +4.9k，平值价格ATM: C $6.13 / P $6.25 ｜ ATM IV 148.8%，净 delta 敞口 -62k shares
Top ΔOI: C 105 +778
仓位参考: Max Pain 104 ｜ Call Wall 100（+6.7%，弱）（OI 1.4k） ｜ Put Wall 100（+6.7%，弱）（OI 2.3k）
量化解读： 存量两侧均衡｜ATM IV 148.8%｜历史 Rank 89%（近端代理）｜IV/RV 1.07×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 61,686 股

📆 12-18 Forward Structure
存量OI: C 167.9k / P 121.0k，今日变化ΔOI: C +4.8k / P +0.7k，平值价格ATM: C $8.60 / P $8.91 ｜ ATM IV 135.3%，净 delta 敞口 82k shares
Top ΔOI: C 145 +1,958
仓位参考: Max Pain 125 ｜ Call Wall 100（+6.7%，弱）（OI 5.0k） ｜ Put Wall 90（-4.0%，弱）（OI 4.9k）
量化解读： 存量 Call 重｜ATM IV 135.3%｜历史 Rank 89%（近端代理）｜IV/RV 0.97×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 82,048 股

📆 12-24 Forward Structure
存量OI: C 11.7k / P 7.0k，今日变化ΔOI: C +0.9k / P +0.6k，平值价格ATM: C $9.83 / P $9.68 ｜ ATM IV 123.5%，净 delta 敞口 -6k shares
Top ΔOI: P 75 +338
仓位参考: Max Pain 110 ｜ Call Wall 100（+6.7%，弱）（OI 0.3k） ｜ Put Wall 100（+6.7%，弱）（OI 0.5k）
量化解读： 存量 Call 重｜ATM IV 123.5%｜历史 Rank 89%（近端代理）｜IV/RV 0.89×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 6,109 股

📆 12-31 Forward Structure
存量OI: C 12.3k / P 6.5k，今日变化ΔOI: C +0.5k / P +0.5k，平值价格ATM: C $10.95 / P $11.75 ｜ ATM IV 117.2%，净 delta 敞口 687 shares
Top ΔOI: C 120 +257 ｜ P 90 +93 ｜ C 95 +86
仓位参考: Max Pain 105 ｜ Call Wall 100（+6.7%，弱）（OI 0.3k） ｜ Put Wall 90（-4.0%，弱）（OI 0.4k）
量化解读： 存量 Call 重｜ATM IV 117.2%｜历史 Rank 89%（近端代理）｜IV/RV 0.84×（近似）｜净 delta 敞口 正 687 股

📅 事件差分（观察，非因果）: 12-11（4D）ATM IV 148.8% vs 12-18 135.3%（差 +13.5pp）——覆盖 成屋销售、美联储利率决议、Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 1（? put_buy_confirmation）
验证状态: N=111 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=111）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-07/NBIS_evening.json