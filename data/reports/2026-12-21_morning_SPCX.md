# 期权晨报 2026-12-21（快照 10:21 ET）

📊 市场环境

SPY $731.32 ｜ QQQ $677.99
VIX 17.79 ↑2.3%（5D -27.7%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 40.1（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-21 15:21） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-23 08:30　【高】Personal Spending MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】PCE 物价 Price Index MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】Personal Income MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.7
- 周三 12-23 08:30　【高】GDP 增速 Rate QoQ Final　预测 4.3 ｜ 实际 待公布 ｜ 前值 2.2
- 周三 12-23 08:30　【高】耐用品订单 Orders MoM　预测 -0.6 ｜ 实际 待公布 ｜ 前值 0.2

🔍 重点速览
🟡 **近现价集中开仓**: 12-23 155C ΔOI +903（距现价 +1.6%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SPCX---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SPCX  昨收 154.00 → 今开 154.90（+0.6%） | 较昨收变动（含盘初走势） ｜ 今日高 156.76 ｜ 低 151.60

Options: P/C成交量 0.50 | OI比 0.35 | ATM IV 63.8% | Skew 2.8pp | Term 0.81 | ExpMove ±3.0%（近端） | Rank 57%
量化视角： IV 中性（Rank 57%）｜期限结构倒挂（Term 0.81，近月 IV 高于远月）｜保护溢价中性（Skew 2.8pp）｜存量 Call 偏重（OI比 0.35）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.50×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.35×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-23（2D）±3.0% ｜ 12-24（3D）±3.5% ｜ 12-28（7D）±4.1% ｜ 12-30（9D）±3.9%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 152,389,021 | GEX Change vs 上次快照 19,718,819 | Flip: Primary Flip: 142.32（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 662 / LOW 236 / INVALID 1492
结构观察区: Primary Flip 142.32（全链重定价，覆盖 99%）
Call Wall 155（弱结构｜现价低于该位 1.5%）
最近结构参考: Call Wall 155（现价低于该位 1.5%）
量化视角： 正 Gamma（1.52亿，无历史分位）｜正 Gamma 增强（+1972万）｜现价位于 Flip 上方 7.24%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 145（MaxPain，仅结算参考）；上方 155（Call Wall，弱结构）。
• Gamma 区域：切换参考 142（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-21 160.0C — Vol 28,839 | 最新价 $0.30 | OI 1617→14885 (ΔOI +13268张) | ΔOI/Volume 46.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增13268张（+820.5% vs前日OI），连续性待观察（方向未知）
01-15 125.0P — Vol 11,326 | 最新价 $0.61 | OI 37632→45272 (ΔOI +7640张) | ΔOI/Volume 67.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7640张（+20.3% vs前日OI），连续性待观察（方向未知）
12-31 130.0P — Vol 8,917 | 最新价 $0.20 | OI 3256→10016 (ΔOI +6760张) | ΔOI/Volume 75.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6760张（+207.6% vs前日OI），连续性待观察（方向未知）
12-21 152.5C — Vol 15,589 | 最新价 $2.68 | OI 2272→8032 (ΔOI +5760张) | ΔOI/Volume 37.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5760张（+253.5% vs前日OI），连续性待观察（方向未知）
01-15 165.0P — Vol 6,537 | 最新价 $15.62 | OI 2151→7643 (ΔOI +5492张) | ΔOI/Volume 84.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5492张（+255.3% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 38,920 张（Put 19,892 / Call 19,028），跨 3 个期限｜有实质成本保护 1 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 71.5k / P 25.1k，今日成交量: C 57.7k / P 29.0k，平值价格ATM: C $0.96 / P $1.14 ｜ ATM IV 63.8%，预期波动 ±1.4%，Max Pain 145
Top ΔOI: C 160 +13,268 ｜ C 155 -6,101 ｜ C 152 +5,760

📆 Forward Expiration Structure

12-23  C +5.8k / P +3.7k ｜ Activity HIGH ｜ 2D
12-24  C +22.0k / P +17.8k ｜ Activity HIGH ｜ 3D
12-28  C +2.9k / P +1.1k ｜ Activity HIGH ｜ 7D
12-30  C +0.9k / P +0.3k ｜ Activity HIGH ｜ 9D

📆 12-23 Forward Structure
存量OI: C 14.6k / P 18.0k，今日变化ΔOI: C +5.8k / P +3.7k，平值价格ATM: C $2.25 / P $2.40 ｜ ATM IV 48.0%，净 delta 敞口 97k shares
Top ΔOI: C 167 +980 ｜ C 155 +903
仓位参考: Max Pain 149 ｜ Call Wall 155（+1.6%，弱）（OI 2.3k） ｜ Put Wall 145（-5.0%）（OI 5.6k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 48.0%｜历史 Rank 57%（近端代理）｜IV/RV 1.26×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 97,455 股

📆 12-24 Forward Structure
存量OI: C 107.0k / P 69.8k，今日变化ΔOI: C +22.0k / P +17.8k，平值价格ATM: C $2.59 / P $2.67 ｜ ATM IV 46.7%，净 delta 敞口 400k shares
Top ΔOI: C 157 +4,627 ｜ C 160 +3,933 ｜ C 152 +3,799
仓位参考: Max Pain 144 ｜ Call Wall 160（+4.8%，弱）（OI 17.2k） ｜ Put Wall 140（-8.3%）（OI 9.3k）
量化解读： 存量 Call 重｜ATM IV 46.7%｜历史 Rank 57%（近端代理）｜IV/RV 1.23×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 399,699 股

📆 12-28 Forward Structure
存量OI: C 10.3k / P 3.3k，今日变化ΔOI: C +2.9k / P +1.1k，平值价格ATM: C $3.32 / P $2.90 ｜ ATM IV 36.3%，净 delta 敞口 51k shares
Top ΔOI: C 160 +359 ｜ C 150 +256
仓位参考: Max Pain 140 ｜ Call Wall 140（-8.3%）（OI 3.0k） ｜ Put Wall 147（-3.7%，弱）（OI 0.4k）
量化解读： 存量 Call 重｜ATM IV 36.3%｜历史 Rank 57%（近端代理）｜IV/RV 0.95×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 51,255 股

📆 12-30 Forward Structure
存量OI: C 2.3k / P 1.4k，今日变化ΔOI: C +0.9k / P +0.3k，平值价格ATM: C $4.20 / P $1.75 ｜ ATM IV 38.4%，净 delta 敞口 33k shares
Top ΔOI: C 155 +229 ｜ C 160 +224 ｜ C 152 +122
仓位参考: Max Pain 145 ｜ Call Wall 160（+4.8%，弱）（OI 0.4k） ｜ Put Wall 140（-8.3%，弱）（OI 98）
量化解读： 存量 Call 重｜ATM IV 38.4%｜历史 Rank 57%（近端代理）｜IV/RV 1.01×（近似）｜净 delta 敞口 正 32,902 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-21/SPCX_morning.json