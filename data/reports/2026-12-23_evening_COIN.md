# 期权晚报 2026-12-23（快照 16:40 ET）

📊 市场环境

SPY $734.44 ｜ QQQ $677.26
VIX 15.68 ↓7.8%（5D -38.3%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 48.7（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-23 21:40） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-23 08:30　【高】Personal Spending MoM　预测 0.3 ｜ 实际 0.4 ｜ 前值 0.2　✅ 今日已公布
- 周三 12-23 08:30　【高】PCE 物价 Price Index MoM　预测 0.2 ｜ 实际 0.2 ｜ 前值 0.3　✅ 今日已公布
- 周三 12-23 08:30　【高】Personal Income MoM　预测 0.3 ｜ 实际 0.3 ｜ 前值 0.8　✅ 今日已公布
- 周三 12-23 08:30　【高】GDP 增速 Rate QoQ Final　预测 4.3 ｜ 实际 4.3 ｜ 前值 2.2　✅ 今日已公布
- 周三 12-23 08:30　【高】耐用品订单 Orders MoM　预测 -0.6 ｜ 实际 -1.6 ｜ 前值 0.2　✅ 今日已公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-24 100C ΔOI +820（距现价 +1.8%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## COIN---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
COIN: 今开 96.85 → 收盘 98.23（+1.4%） ｜ 今日高 98.43 ｜ 低 95.19 ｜ 昨收 97.08 → 收盘 98.23（+1.2%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.42 | OI比 0.54 | ATM IV 66.5% | Skew 8.8pp | Term 1.02 | ExpMove ±3.0%（近端） | Rank 22%
量化视角： IV 历史低位（Rank 22%，期权偏便宜）｜期限结构正常（Term 1.02）｜保护溢价显著（Skew 8.8pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.54）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.42×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.54×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-24（1D）±3.0% ｜ 12-31（8D）±7.2% ｜ 01-08（16D）±12.9% ｜ 01-15（23D）±13.5%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 34,278,475 | GEX Change vs 上次快照 1,530,122 | Flip: Primary Flip: 91.82（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 91%（带内） ｜ IV 有效性: VALID 388 / LOW 248 / INVALID 284
结构观察区: Primary Flip 91.82（全链重定价，覆盖 91%）
Call Wall 100（弱结构｜现价低于该位 1.8%）
最近结构参考: Call Wall 100（现价低于该位 1.8%）
量化视角： 正 Gamma（3428万，无历史分位）｜正 Gamma 增强（+153万）｜现价位于 Flip 上方 6.98%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 92（MaxPain，仅结算参考）；上方 100（Call Wall，弱结构）。
• Gamma 区域：切换参考 92（全链重定价，覆盖 91%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 100.0C — Vol 867 | 最新价 $3.20 | OI 845→1675 (ΔOI +830张) | ΔOI/Volume 95.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增830张（+98.2% vs前日OI），连续性待观察（方向未知）
12-31 120.0C — Vol 182 | 最新价 $0.19 | OI 1532→2261 (ΔOI +729张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增729张（+47.6% vs前日OI），连续性待观察（方向未知）
12-24 85.0P — Vol 643 | 最新价 $0.08 | OI 1952→2550 (ΔOI +598张) | ΔOI/Volume 93.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增598张（+30.6% vs前日OI），连续性待观察（方向未知）
12-24 101.0P — Vol 503 | 最新价 $8.07 | OI 21→506 (ΔOI +485张) | ΔOI/Volume 96.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增485张（+2309.5% vs前日OI），连续性待观察（方向未知）
01-15 130.0C — Vol 70 | 最新价 $0.49 | OI 3494→3928 (ΔOI +434张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增434张（+12.4% vs前日OI），值得跟踪（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 3,076 张（Put 1,083 / Call 1,993），跨 3 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $0M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +3.8k / P +1.4k ｜ Activity HIGH ｜ 1D
12-31  C +1.2k / P +3.3k ｜ Activity HIGH ｜ 8D
01-08  C +0.5k / P +0.6k ｜ Activity HIGH ｜ 16D
01-15  C +1.8k / P +0.3k ｜ Activity HIGH ｜ 23D

📆 12-24 Forward Structure
存量OI: C 69.8k / P 37.4k，今日变化ΔOI: C +3.8k / P +1.4k，平值价格ATM: C $1.40 / P $1.58 ｜ ATM IV 66.5%，净 delta 敞口 119k shares
Top ΔOI: C 100 +820 ｜ P 98 +715 ｜ C 101 +675
仓位参考: Max Pain 92 ｜ Call Wall 95（-3.3%，弱）（OI 8.5k） ｜ Put Wall 90（-8.4%，弱）（OI 3.7k）
量化解读： 存量 Call 重｜ATM IV 66.5%｜历史 Rank 22%（近端代理）｜IV/RV 0.88×（近似）｜净 delta 敞口 正 118,691 股

📆 12-31 Forward Structure
存量OI: C 20.1k / P 15.4k，今日变化ΔOI: C +1.2k / P +3.3k，平值价格ATM: C $3.61 / P $3.50 ｜ ATM IV 62.1%，净 delta 敞口 -8k shares
Top ΔOI: C 105 +572
仓位参考: Max Pain 95 ｜ Call Wall 92（-6.3%，弱）（OI 2.3k） ｜ Put Wall 100（+1.8%，弱）（OI 1.1k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 62.1%｜历史 Rank 22%（近端代理）｜IV/RV 0.82×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 8,106 股

📆 01-08 Forward Structure
存量OI: C 6.8k / P 8.2k，今日变化ΔOI: C +0.5k / P +0.6k，平值价格ATM: C $5.65 / P $7.00 ｜ ATM IV 66.1%，净 delta 敞口 16k shares
Top ΔOI: C 105 +81
仓位参考: Max Pain 95 ｜ Call Wall 95（-3.3%）（OI 1.5k） ｜ Put Wall 90（-8.4%，弱）（OI 0.5k）
量化解读： 存量 Put 重｜ATM IV 66.1%｜历史 Rank 22%（近端代理）｜IV/RV 0.88×（近似）｜净 delta 敞口 正 15,919 股

📆 01-15 Forward Structure
存量OI: C 185.4k / P 77.2k，今日变化ΔOI: C +1.8k / P +0.3k，平值价格ATM: C $6.88 / P $6.38 ｜ ATM IV 68.3%，净 delta 敞口 46k shares
Top ΔOI: C 110 +646 ｜ C 107 +310 ｜ C 104 +226
仓位参考: Max Pain 110 ｜ Call Wall 100（+1.8%，弱）（OI 4.2k） ｜ Put Wall 90（-8.4%，弱）（OI 4.6k）
量化解读： 存量 Call 重｜ATM IV 68.3%｜历史 Rank 22%（近端代理）｜IV/RV 0.90×（近似）｜净 delta 敞口 正 45,685 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-23/COIN_evening.json