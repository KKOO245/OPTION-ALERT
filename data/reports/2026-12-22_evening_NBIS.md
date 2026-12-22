# 期权晚报 2026-12-22（快照 16:40 ET）

📊 市场环境

SPY $728.70 ｜ QQQ $669.19
VIX 17.35 ↑2.1%（5D -31.7%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 44.1（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-22 21:40） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-23 08:30　【高】Personal Spending MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】PCE 物价 Price Index MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】Personal Income MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.7
- 周三 12-23 08:30　【高】GDP 增速 Rate QoQ Final　预测 4.3 ｜ 实际 待公布 ｜ 前值 2.2
- 周三 12-23 08:30　【高】耐用品订单 Orders MoM　预测 -0.6 ｜ 实际 待公布 ｜ 前值 0.2

🔍 重点速览
🟡 **事件差分**: 12-24 ATM IV 95.8% vs 12-31 85.5%（差 +10.3pp）
   ⇒ 覆盖事件的期限隐含波动相对相邻期限偏高（观察，非因果）
🟡 **近现价集中开仓**: 12-24 90P ΔOI +876（距现价 -3.3%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## NBIS---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
NBIS: 今开 95.63 → 收盘 93.03（-2.7%） ｜ 今日高 96.74 ｜ 低 91.68 ｜ 昨收 99.37 → 收盘 93.03（-6.4%）
Target 等待验证: 3D 收盘涨跌 <= -0.02（3D） — PENDING（评估日 ≈ 2026-12-25，窗口结束前不做对错判定）

Options: P/C成交量 0.77 | OI比 0.63 | ATM IV 95.8% | Skew 0.6pp | Term 0.94 | ExpMove ±5.5%（近端） | Rank 34%
量化视角： IV 中性（Rank 34%）｜期限结构正常（Term 0.94）｜保护溢价薄（Skew 0.6pp）｜存量 Call 偏重（OI比 0.63）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.77×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.63×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-24（2D）±5.5% ｜ 12-31（9D）±11.0% ｜ 01-08（17D）±15.2% ｜ 01-15（24D）±18.9%
   ⇒ IV–VIX Spread: +78.5pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -2,732,529 | GEX Change vs 上次快照 -1,946,815 | Flip: Primary Flip: 95.27（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 496 / LOW 118 / INVALID 182
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 95.27（全链重定价，覆盖 100%）
最近结构参考: Flip 95（现价低于该位 2.4%）
量化视角： 负 Gamma（273万，无历史分位）｜负 Gamma 加深（195万）｜现价位于 Flip 下方 2.35%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 100（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 95（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-24 100.0P — Vol 1,997 | 最新价 $3.75 | OI 1736→7183 (ΔOI +5447张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5447张（+313.8% vs前日OI），连续性待观察（方向未知）
01-15 40.0P — Vol 15 | 最新价 $0.06 | OI 5935→8374 (ΔOI +2439张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2439张（+41.1% vs前日OI），连续性待观察（方向未知）
01-15 160.0C — Vol 132 | 最新价 $0.40 | OI 7097→8785 (ΔOI +1688张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1688张（+23.8% vs前日OI），连续性待观察（方向未知）
12-31 100.0C — Vol 2,280 | 最新价 $5.00 | OI 1387→2948 (ΔOI +1561张) | ΔOI/Volume 68.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1561张（+112.5% vs前日OI），连续性待观察（方向未知）
12-24 110.0C — Vol 4,403 | 最新价 $0.58 | OI 4400→5613 (ΔOI +1213张) | ΔOI/Volume 27.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1213张（+27.6% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 12,348 张（Put 7,886 / Call 4,462），跨 3 个期限｜有实质成本保护 1 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +9.7k / P +4.6k ｜ Activity HIGH ｜ 2D
12-31  C +4.1k / P +7.4k ｜ Activity HIGH ｜ 9D
01-08  C +2.9k / P +0.5k ｜ Activity HIGH ｜ 17D
01-15  C +3.1k / P -3.1k ｜ Activity HIGH ｜ 24D

📆 12-24 Forward Structure
存量OI: C 45.8k / P 28.7k，今日变化ΔOI: C +9.7k / P +4.6k，平值价格ATM: C $2.63 / P $2.53 ｜ ATM IV 95.8%，净 delta 敞口 -153k shares
Top ΔOI: P 90 +876
仓位参考: Max Pain 100 ｜ Call Wall 100（+7.5%，弱）（OI 2.6k） ｜ Put Wall 100（+7.5%）（OI 7.3k）
量化解读： 存量 Call 重｜ATM IV 95.8%｜历史 Rank 34%（近端代理）｜IV/RV 0.81×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 153,301 股

📆 12-31 Forward Structure
存量OI: C 29.5k / P 20.6k，今日变化ΔOI: C +4.1k / P +7.4k，平值价格ATM: C $5.15 / P $5.11 ｜ ATM IV 85.5%，净 delta 敞口 -117k shares
Top ΔOI: P 80 +4,276 ｜ C 100 +1,454 ｜ P 95 +1,368
仓位参考: Max Pain 100 ｜ Call Wall 100（+7.5%）（OI 4.4k） ｜ Put Wall 95（+2.1%，弱）（OI 1.7k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 85.5%｜历史 Rank 34%（近端代理）｜IV/RV 0.72×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 116,749 股

📆 01-08 Forward Structure
存量OI: C 11.6k / P 4.9k，今日变化ΔOI: C +2.9k / P +0.5k，平值价格ATM: C $7.09 / P $7.00 ｜ ATM IV 91.7%，净 delta 敞口 5k shares
仓位参考: Max Pain 100 ｜ Put Wall 90（-3.3%）（OI 1.1k）
量化解读： 存量 Call 重｜ATM IV 91.7%｜历史 Rank 34%（近端代理）｜IV/RV 0.77×（近似）｜净 delta 敞口 正 4,645 股

📆 01-15 Forward Structure
存量OI: C 271.0k / P 240.9k，今日变化ΔOI: C +3.1k / P -3.1k，平值价格ATM: C $8.91 / P $8.65 ｜ ATM IV 92.7%，净 delta 敞口 253k shares
Top ΔOI: P 85 -1,516 ｜ P 180 -985 ｜ C 110 -865
仓位参考: Max Pain 105 ｜ Call Wall 100（+7.5%，弱）（OI 9.9k） ｜ Put Wall 100（+7.5%，弱）（OI 9.4k）
量化解读： 存量两侧均衡｜ATM IV 92.7%｜历史 Rank 34%（近端代理）｜IV/RV 0.78×（近似）｜净 delta 敞口 正 252,860 股

📅 事件差分（观察，非因果）: 12-24（2D）ATM IV 95.8% vs 12-31 85.5%（差 +10.3pp）——覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 3 ｜ ? 1（? put_buy_confirmation）
验证状态: N=125 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=125）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-22/NBIS_evening.json