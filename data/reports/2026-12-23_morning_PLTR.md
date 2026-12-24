# 期权晨报 2026-12-23（快照 10:21 ET）

📊 市场环境

SPY $734.46 ｜ QQQ $677.26
VIX 16.75 ↓1.5%（5D -34.1%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 48.7（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-23 15:21） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-23 08:30　【高】Personal Spending MoM　预测 0.3 ｜ 实际 0.4 ｜ 前值 0.2　✅ 今日已公布
- 周三 12-23 08:30　【高】PCE 物价 Price Index MoM　预测 0.2 ｜ 实际 0.2 ｜ 前值 0.3　✅ 今日已公布
- 周三 12-23 08:30　【高】Personal Income MoM　预测 0.3 ｜ 实际 0.3 ｜ 前值 0.8　✅ 今日已公布
- 周三 12-23 08:30　【高】GDP 增速 Rate QoQ Final　预测 4.3 ｜ 实际 4.3 ｜ 前值 2.2　✅ 今日已公布
- 周三 12-23 08:30　【高】耐用品订单 Orders MoM　预测 -0.6 ｜ 实际 -1.6 ｜ 前值 0.2　✅ 今日已公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-24 215C ΔOI +1,283（距现价 +4.1%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## PLTR---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
PLTR  昨收 205.75 → 今开 205.29（-0.2%） | 较昨收变动（含盘初走势） ｜ 今日高 207.57 ｜ 低 203.33

Options: P/C成交量 0.27 | OI比 0.39 | ATM IV 43.5% | Skew 2.2pp | Term 0.99 | ExpMove ±1.9%（近端） | Rank 6%
量化视角： IV 历史低位（Rank 6%，期权偏便宜）｜期限结构正常（Term 0.99）｜保护溢价中性（Skew 2.2pp）｜存量 Call 偏重（OI比 0.39）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.27×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.39×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-24（1D）±1.9% ｜ 12-31（8D）±4.5% ｜ 01-08（16D）±6.9% ｜ 01-15（23D）±8.6%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 104,366,664 | GEX Change vs 上次快照 7,631,311 | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 442 / LOW 129 / INVALID 89
结构观察区: NO_CROSS
Call Wall 200（弱结构｜现价高于该位 3.3%）
最近结构参考: Call Wall 200（现价高于该位 3.3%）
量化视角： 正 Gamma（1.04亿，无历史分位）｜正 Gamma 增强（+763万）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 190（MaxPain，仅结算参考） / 200（Call Wall，弱结构）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-24 220.0C — Vol 3,312 | 最新价 $0.05 | OI 10385→12249 (ΔOI +1864张) | ΔOI/Volume 56.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1864张（+17.9% vs前日OI），连续性待观察（方向未知）
01-15 240.0C — Vol 1,781 | 最新价 $0.82 | OI 9216→10746 (ΔOI +1530张) | ΔOI/Volume 85.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1530张（+16.6% vs前日OI），连续性待观察（方向未知）
12-24 195.0P — Vol 3,327 | 最新价 $0.27 | OI 2292→3619 (ΔOI +1327张) | ΔOI/Volume 39.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1327张（+57.9% vs前日OI），连续性待观察（方向未知）
12-24 215.0C — Vol 7,745 | 最新价 $0.26 | OI 4762→6045 (ΔOI +1283张) | ΔOI/Volume 16.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1283张（+26.9% vs前日OI），连续性待观察（方向未知）
01-15 150.0P — Vol 2,526 | 最新价 $0.32 | OI 14664→15781 (ΔOI +1117张) | ΔOI/Volume 44.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1117张（+7.6% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 7,121 张（Put 2,444 / Call 4,677），跨 2 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +2.5k / P +2.7k ｜ Activity HIGH ｜ 1D
12-31  C +2.0k / P +2.8k ｜ Activity HIGH ｜ 8D
01-08  C +0.9k / P +1.1k ｜ Activity MEDIUM △ ｜ 16D
01-15  C +0.2k / P +4.8k ｜ Activity MEDIUM △ ｜ 23D

📆 12-24 Forward Structure
存量OI: C 118.3k / P 46.7k，今日变化ΔOI: C +2.5k / P +2.7k，平值价格ATM: C $1.68 / P $2.33 ｜ ATM IV 43.5%，净 delta 敞口 -72k shares
Top ΔOI: C 220 +1,864 ｜ P 195 +1,327 ｜ C 215 +1,283
仓位参考: Max Pain 190 ｜ Call Wall 200（-3.2%，弱）（OI 18.3k） ｜ Put Wall 195（-5.6%，弱）（OI 3.6k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 43.5%｜历史 Rank 6%（近端代理）｜IV/RV 0.88×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 71,795 股

📆 12-31 Forward Structure
存量OI: C 31.5k / P 27.8k，今日变化ΔOI: C +2.0k / P +2.8k，平值价格ATM: C $4.35 / P $5.00 ｜ ATM IV 37.8%，净 delta 敞口 25k shares
Top ΔOI: P 190 +728 ｜ C 205 +423
仓位参考: Max Pain 190 ｜ Call Wall 210（+1.6%，弱）（OI 3.6k） ｜ Put Wall 190（-8.0%，弱）（OI 1.8k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 37.8%｜历史 Rank 6%（近端代理）｜IV/RV 0.76×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 24,744 股

01-08（MEDIUM △）Top ΔOI: 205C +289 ｜ 205P +262
01-08（MEDIUM △）仓位参考: Max Pain 180 ｜ Call Wall 220（+6.5%，弱）（OI 1.8k）

01-15（MEDIUM △）Top ΔOI: 240C +1,530 ｜ 200P +868
01-15（MEDIUM △）仓位参考: Max Pain 140 ｜ Call Wall 200（-3.2%，弱）（OI 25.6k）

📅 事件差分（观察，非因果）: 12-24（1D）ATM IV 43.5% vs 12-31 37.8%（差 +5.6pp）——覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-23/PLTR_morning.json