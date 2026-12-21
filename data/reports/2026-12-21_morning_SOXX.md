# 期权晨报 2026-12-21（快照 10:21 ET）

📊 市场环境

SPY $730.60 ｜ QQQ $675.57
VIX 17.79 ↑2.3%（5D -27.7%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 40.3（fear）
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
🟡 **近现价集中开仓**: 12-24 140P ΔOI +1,320（距现价 -3.1%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SOXX---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SOXX  昨收 148.74 → 今开 147.98（-0.5%） | 较昨收变动（含盘初走势） ｜ 今日高 148.42 ｜ 低 144.10

Options: P/C成交量 5.47 | OI比 0.94 | ATM IV 48.9% | Skew 4.1pp | Term 0.94 | ExpMove ±3.6%（近端） | Rank 78%
量化视角： IV 历史高位（Rank 78%，期权偏贵）｜期限结构正常（Term 0.94）｜保护溢价中性（Skew 4.1pp）｜当日成交偏 Put（P/C量 5.47）——观察点，非方向信号
   ⇒ Put/Call Volume: 5.47×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 0.94×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-24（3D）±3.6% ｜ 12-31（10D）±6.0% ｜ 01-08（18D）±8.0% ｜ 01-15（25D）±10.0%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 65,479,085 | GEX Change vs 上次快照 11,946,810 | Flip: Primary Flip: 128.62（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 97%（带内） ｜ IV 有效性: VALID 485 / LOW 271 / INVALID 366
结构观察区: Primary Flip 128.62（全链重定价，覆盖 97%）
最近结构参考: Flip 129（现价高于该位 12.4%）
量化视角： 正 Gamma（6548万，无历史分位）｜正 Gamma 增强（+1195万）｜现价位于 Flip 上方 12.37%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 131（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 129（全链重定价，覆盖 97%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 150.0C — Vol 50,813 | 最新价 $7.10 | OI 26564→68507 (ΔOI +41943张) | ΔOI/Volume 82.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增41943张（+157.9% vs前日OI），连续性待观察（方向未知）
01-15 140.0P — Vol 16,532 | 最新价 $4.02 | OI 11423→19995 (ΔOI +8572张) | ΔOI/Volume 51.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8572张（+75.0% vs前日OI），连续性待观察（方向未知）
01-15 166.67C — Vol 48,781 | 最新价 $1.80 | OI 25170→32041 (ΔOI +6871张) | ΔOI/Volume 14.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6871张（+27.3% vs前日OI），连续性待观察（方向未知）
01-15 100.0P — Vol 3,279 | 最新价 $0.15 | OI 5816→7720 (ΔOI +1904张) | ΔOI/Volume 58.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1904张（+32.7% vs前日OI），连续性待观察（方向未知）
12-24 140.0P — Vol 2,243 | 最新价 $0.75 | OI 1105→2425 (ΔOI +1320张) | ΔOI/Volume 58.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1320张（+119.5% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 60,610 张（Put 11,796 / Call 48,814），跨 2 个期限｜近端保护（2 档，距现价 ≤5%，权利金合计约 $3M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +1.6k / P +2.9k ｜ Activity HIGH ｜ 3D
12-31  C +0.5k / P +1.8k ｜ Activity MEDIUM △ ｜ 10D
01-08  C +0.4k / P +0.2k ｜ Activity MEDIUM △ ｜ 18D
01-15  C +49.0k / P +8.4k ｜ Activity MEDIUM △ ｜ 25D

📆 12-24 Forward Structure
存量OI: C 38.5k / P 36.2k，今日变化ΔOI: C +1.6k / P +2.9k，平值价格ATM: C $2.50 / P $2.75 ｜ ATM IV 48.9%，净 delta 敞口 -3k shares
Top ΔOI: P 140 +1,320 ｜ C 140 +721 ｜ P 138 +559
仓位参考: Max Pain 131 ｜ Call Wall 139（-3.8%）（OI 15.0k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 48.9%｜历史 Rank 78%（近端代理）｜IV/RV 0.66×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 3,089 股

12-31（MEDIUM △）Top ΔOI: 141P +240 ｜ 156C +234
12-31（MEDIUM △）仓位参考: Max Pain 140 ｜ Call Wall 140（-3.1%，弱）（OI 3.2k）

01-08（MEDIUM △）Top ΔOI: 150C +109 ｜ 165P +109
01-08（MEDIUM △）仓位参考: Max Pain 140 ｜ Call Wall 145（+0.3%，弱）（OI 0.3k）

01-15（MEDIUM △）Top ΔOI: 150C +41,943 ｜ 140P +8,572
01-15（MEDIUM △）仓位参考: Max Pain 142 ｜ Call Wall 141.67（-2.0%，弱）（OI 72.2k） ｜ Put Wall 140（-3.1%，弱）（OI 20.0k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-21/SOXX_morning.json