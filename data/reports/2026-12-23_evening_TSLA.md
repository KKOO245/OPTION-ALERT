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
🟡 **近现价集中开仓**: 12-24 400C ΔOI +3,217（距现价 +1.5%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## TSLA---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
TSLA: 今开 391.62 → 收盘 394.02（+0.6%） ｜ 今日高 394.97 ｜ 低 385.18 ｜ 昨收 392.16 → 收盘 394.02（+0.5%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.67 | OI比 1.09 | ATM IV 29.2% | Skew 7.2pp | Term 1.53 | ExpMove ±0.0%（近端） | Rank 3%
量化视角： IV 历史低位（Rank 3%，期权偏便宜）｜期限结构正常偏陡（Term 1.53）｜保护溢价显著（Skew 7.2pp，Put 明显贵于 Call）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.67×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 1.09×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-24（1D）±0.0% ｜ 12-28（5D）±2.2% ｜ 12-30（7D）±3.2% ｜ 12-31（8D）±0.0%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 139,849,015 | GEX Change vs 上次快照 55,774,421 | Flip: Primary Flip: 379.84（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 89%（带内） ｜ IV 有效性: VALID 1057 / LOW 480 / INVALID 1579
结构观察区: Primary Flip 379.84（全链重定价，覆盖 89%）
最近结构参考: Flip 380（现价高于该位 3.7%）
量化视角： 正 Gamma（1.40亿，无历史分位）｜正 Gamma 增强（+5577万）｜现价位于 Flip 上方 3.73%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 390（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 380（全链重定价，覆盖 89%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-30 397.5C — Vol 343 | 最新价 $5.78 | OI 83→4981 (ΔOI +4898张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4898张（+5901.2% vs前日OI），连续性待观察（方向未知）
12-24 397.5C — Vol 2,822 | 最新价 $2.50 | OI 610→5162 (ΔOI +4552张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4552张（+746.2% vs前日OI），连续性待观察（方向未知）
01-15 215.0P — Vol 2 | 最新价 $0.14 | OI 1047→5080 (ΔOI +4033张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4033张（+385.2% vs前日OI），连续性待观察（方向未知）
量化视角： 3 个事件合计 ΔOI ≈ 13,483 张（Put 4,033 / Call 9,450），跨 3 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +8.2k / P +11.9k ｜ Activity HIGH ｜ 1D
12-28  C +5.8k / P +3.8k ｜ Activity HIGH ｜ 5D
12-30  C +1.5k / P +1.1k ｜ Activity HIGH ｜ 7D
12-31  C +13.2k / P +19.5k ｜ Activity HIGH ｜ 8D

📆 12-24 Forward Structure
存量OI: C 153.2k / P 182.3k，今日变化ΔOI: C +8.2k / P +11.9k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 24.6%，净 delta 敞口 147k shares
Top ΔOI: C 400 +3,217 ｜ C 402 +1,153
仓位参考: Max Pain 380 ｜ Call Wall 380（-3.6%，弱）（OI 13.5k）
量化解读： 存量 Put 重｜ATM IV 24.6%｜历史 Rank 3%（近端代理）｜IV/RV 0.48×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 147,055 股

📆 12-28 Forward Structure
存量OI: C 16.4k / P 9.6k，今日变化ΔOI: C +5.8k / P +3.8k，平值价格ATM: C $3.95 / P $4.82 ｜ ATM IV 23.4%，净 delta 敞口 88k shares
Top ΔOI: C 400 +1,123 ｜ C 395 +1,005
仓位参考: Max Pain 385 ｜ Call Wall 400（+1.5%）（OI 2.5k） ｜ Put Wall 380（-3.6%，弱）（OI 0.9k）
量化解读： 存量 Call 重｜ATM IV 23.4%｜历史 Rank 3%（近端代理）｜IV/RV 0.46×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 88,273 股

📆 12-30 Forward Structure
存量OI: C 11.4k / P 3.5k，今日变化ΔOI: C +1.5k / P +1.1k，平值价格ATM: C $6.00 / P $6.70 ｜ ATM IV 29.4%，净 delta 敞口 30k shares
Top ΔOI: P 387 +256 ｜ C 400 +253 ｜ C 430 +159
仓位参考: Max Pain 388 ｜ Call Wall 397.5（+0.9%）（OI 5.1k） ｜ Put Wall 390（-1.0%，弱）（OI 0.4k）
量化解读： 存量 Call 重｜ATM IV 29.4%｜历史 Rank 3%（近端代理）｜IV/RV 0.58×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 30,337 股

📆 12-31 Forward Structure
存量OI: C 101.9k / P 92.6k，今日变化ΔOI: C +13.2k / P +19.5k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 19.1%，净 delta 敞口 430k shares
Top ΔOI: C 395 +3,151 ｜ C 400 +2,759
仓位参考: Max Pain 380 ｜ Call Wall 400（+1.5%，弱）（OI 9.0k） ｜ Put Wall 390（-1.0%，弱）（OI 4.9k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 19.1%｜历史 Rank 3%（近端代理）｜IV/RV 0.37×（近似）｜净 delta 敞口 正 430,026 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-23/TSLA_evening.json