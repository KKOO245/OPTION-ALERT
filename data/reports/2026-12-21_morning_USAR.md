# 期权晨报 2026-12-21（快照 10:21 ET）

📊 市场环境

SPY $730.60 ｜ QQQ $675.43
VIX 17.79 ↑2.3%（5D -27.7%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 40.3（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-12-17 01:04） —— 已自动降级 ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-23 08:30　【高】Personal Spending MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】PCE 物价 Price Index MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】Personal Income MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.7
- 周三 12-23 08:30　【高】GDP 增速 Rate QoQ Final　预测 4.3 ｜ 实际 待公布 ｜ 前值 2.2
- 周三 12-23 08:30　【高】耐用品订单 Orders MoM　预测 -0.6 ｜ 实际 待公布 ｜ 前值 0.2

🔍 重点速览
🟡 **近现价集中开仓**: 12-24 5C ΔOI +1,012（距现价 -2.5%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 01-08 6C ΔOI +950 占该期限总 OI 18.2%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## USAR---YAHOO

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
USAR  昨收 5.09 → 今开 5.24（+2.9%） | 较昨收变动（含盘初走势） ｜ 今日高 5.52 ｜ 低 5.07

Options: P/C成交量 0.25 | OI比 0.34 | ATM IV 98.8% | Skew 25.8pp | Term 1.09 | ExpMove ±8.8%（近端） | Rank 28%
量化视角： IV 中性（Rank 28%）｜期限结构正常（Term 1.09）｜保护溢价显著（Skew 25.8pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.34）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.25×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.34×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-24（3D）±8.8% ｜ 12-31（10D）±13.7% ｜ 01-08（18D）±18.5% ｜ 01-15（25D）±21.2%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 2,502,752 | GEX Change vs 上次快照 nan | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 190 / LOW 94 / INVALID 24
结构观察区: NO_CROSS
量化视角： 正 Gamma（250万，无历史分位）｜GEX 变化（nan万）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 5（MaxPain，仅结算参考）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 8.0C — Vol 538 | 最新价 $0.06 | OI 18795→48491 (ΔOI +29696张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增29696张（+158.0% vs前日OI），连续性待观察（方向未知）
01-15 8.0P — Vol 10 | 最新价 $3.00 | OI 28806→32028 (ΔOI +3222张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增3222张（+11.2% vs前日OI），值得跟踪（方向未知）
01-15 5.0C — Vol 2,822 | 最新价 $0.61 | OI 172→2847 (ΔOI +2675张) | ΔOI/Volume 94.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2675张（+1555.2% vs前日OI），连续性待观察（方向未知）
01-15 5.0P — Vol 417 | 最新价 $0.56 | OI 1156→3162 (ΔOI +2006张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2006张（+173.5% vs前日OI），连续性待观察（方向未知）
01-15 6.0C — Vol 219 | 最新价 $0.28 | OI 1357→2968 (ΔOI +1611张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1611张（+118.7% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 39,210 张（Put 5,228 / Call 33,982），跨 1 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $1M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +2.2k / P +0.2k ｜ Activity HIGH ｜ 3D
12-31  C +1.0k / P +1.1k ｜ Activity HIGH ｜ 10D（新行权价 C 76 / P 0.2k）
01-08  C +1.7k / P +0.3k ｜ Activity HIGH ｜ 18D（新行权价 C 0.4k / P 0.1k）
01-15  C +34.1k / P +4.0k ｜ Activity MEDIUM △ ｜ 25D

📆 12-24 Forward Structure
存量OI: C 8.8k / P 3.0k，今日变化ΔOI: C +2.2k / P +0.2k，平值价格ATM: C $0.27 / P $0.18 ｜ ATM IV 98.8%，净 delta 敞口 94k shares
Top ΔOI: C 5 +1,012
仓位参考: Max Pain 5 ｜ Call Wall 5（-2.5%，弱）（OI 1.0k） ｜ Put Wall 5（-2.5%）（OI 0.9k）
量化解读： 存量 Call 重｜ATM IV 98.8%｜历史 Rank 28%（近端代理）｜IV/RV 0.82×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 93,977 股

📆 12-31 Forward Structure
存量OI: C 11.2k / P 2.4k，今日变化ΔOI: C +1.0k / P +1.1k（新行权价 C 76 / P 0.2k），平值价格ATM: C $0.41 / P $0.29 ｜ ATM IV 95.7%，净 delta 敞口 -27k shares
Top ΔOI: P 5 +324
仓位参考: Max Pain 6 ｜ Put Wall 5（-2.5%，弱）（OI 0.3k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 95.7%｜历史 Rank 28%（近端代理）｜IV/RV 0.80×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 26,976 股

📆 01-08 Forward Structure
存量OI: C 3.8k / P 1.4k，今日变化ΔOI: C +1.7k / P +0.3k（新行权价 C 0.4k / P 0.1k），平值价格ATM: C $0.65 / P $0.30 ｜ ATM IV 108.4%，净 delta 敞口 28k shares
Top ΔOI: C 5 +218
仓位参考: Max Pain 6 ｜ Call Wall 5.5（+7.2%，弱）（OI 0.3k） ｜ Put Wall 5（-2.5%，弱）（OI 0.3k）
量化解读： 存量 Call 重｜ATM IV 108.4%｜历史 Rank 28%（近端代理）｜IV/RV 0.90×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 27,971 股

01-15（MEDIUM △）Top ΔOI: 8C +29,696 ｜ 8P +3,222
01-15（MEDIUM △）仓位参考: Max Pain 10

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-21/USAR_morning.json