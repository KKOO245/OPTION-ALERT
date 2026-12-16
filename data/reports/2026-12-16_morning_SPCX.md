# 期权晨报 2026-12-16（快照 09:08 ET）

📊 市场环境

SPY $697.02 ｜ QQQ $638.94
VIX 24.38 ↓4.0%（5D +17.6%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 22.6（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-16 14:08） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-16 08:30　【高】零售销售 MoM　预测 0 ｜ 实际 0 ｜ 前值 0.3　✅ 今日已公布
- 周四 12-17 08:30　【高】新屋开工　预测 1.254 ｜ 实际 待公布 ｜ 前值 1.309
- 周四 12-17 08:30　【高】建筑许可 Prel　预测 1.31 ｜ 实际 待公布 ｜ 前值 1.295

🔍 重点速览
🟡 **近现价集中开仓**: 12-18 147P ΔOI +32,839（距现价 -2.1%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-21 155C ΔOI +20,142 占该期限总 OI 42.4%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## SPCX---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SPCX  昨收 149.25 → 今开 146.98（-1.5%） | 较昨收变动（含盘初走势） ｜ 今日高 150.38 ｜ 低 145.80

Options: P/C成交量 0.55 | OI比 0.87 | ATM IV 55.1% | Skew 2.7pp | Term 0.99 | ExpMove ±0.0%（近端） | Rank 37%
量化视角： IV 中性（Rank 37%）｜期限结构正常（Term 0.99）｜保护溢价中性（Skew 2.7pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.55×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.87×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-18（2D）±0.0% ｜ 12-21（5D）±5.0% ｜ 12-23（7D）±6.0% ｜ 12-24（8D）±0.0%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 192,655,865 | GEX Change vs 上次快照 688,810 | Flip: Primary Flip: 141.47（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 785 / LOW 204 / INVALID 1513
结构观察区: Primary Flip 141.47（全链重定价，覆盖 99%）
Call Wall 155（弱结构｜现价低于该位 3.1%）
最近结构参考: Call Wall 155（现价低于该位 3.1%）
量化视角： 正 Gamma（1.93亿，无历史分位）｜正 Gamma 增强（+69万）｜现价位于 Flip 上方 6.14%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 146（MaxPain，仅结算参考）；上方 155（Call Wall，弱结构）。
• Gamma 区域：切换参考 141（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 147.0P — Vol 37,395 | 最新价 $2.33 | OI 3008→35847 (ΔOI +32839张) | ΔOI/Volume 87.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增32839张（+1091.7% vs前日OI），连续性待观察（方向未知）
12-21 155.0C — Vol 21,484 | 最新价 $1.64 | OI 384→20526 (ΔOI +20142张) | ΔOI/Volume 93.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增20142张（+5245.3% vs前日OI），连续性待观察（方向未知）
12-18 50.0P — Vol 14,648 | 最新价 $0.01 | OI 8026→20530 (ΔOI +12504张) | ΔOI/Volume 85.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增12504张（+155.8% vs前日OI），连续性待观察（方向未知）
12-18 152.5C — Vol 13,382 | 最新价 $1.99 | OI 6364→11519 (ΔOI +5155张) | ΔOI/Volume 38.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5155张（+81.0% vs前日OI），连续性待观察（方向未知）
12-16 155.0C — Vol 22,178 | 最新价 $0.18 | OI 4703→9723 (ΔOI +5020张) | ΔOI/Volume 22.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5020张（+106.7% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 75,660 张（Put 45,343 / Call 30,317），跨 3 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $8M，买/卖方向不可观测）｜远端彩票/名义（1 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 48.8k / P 42.5k，今日成交量: C 134.9k / P 74.2k，平值价格ATM: C $1.40 / P $2.13 ｜ ATM IV 55.1%，预期波动 ±2.4%，Max Pain 146
Top ΔOI: C 155 +5,020 ｜ C 152 +3,033 ｜ C 150 +2,795

📆 Forward Expiration Structure

12-18  C -14.2k / P +53.7k ｜ Activity HIGH ｜ 2D
12-21  C +21.5k / P +1.1k ｜ Activity HIGH ｜ 5D
12-23  C +1.5k / P +2.3k ｜ Activity HIGH ｜ 7D
12-24  C +4.5k / P +4.3k ｜ Activity HIGH ｜ 8D

📆 12-18 Forward Structure
存量OI: C 696.0k / P 652.4k，今日变化ΔOI: C -14.2k / P +53.7k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 52.6%，净 delta 敞口 -2.3M shares
Top ΔOI: P 147 +32,839 ｜ C 150 -22,969
仓位参考: Max Pain 144 ｜ Call Wall 160（+6.6%，弱）（OI 57.3k） ｜ Put Wall 147（-2.1%，弱）（OI 35.8k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 52.6%｜历史 Rank 37%（近端代理）｜IV/RV 1.25×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 2,284,008 股

📆 12-21 Forward Structure
存量OI: C 39.5k / P 8.0k，今日变化ΔOI: C +21.5k / P +1.1k，平值价格ATM: C $3.56 / P $4.00 ｜ ATM IV 49.3%，净 delta 敞口 590k shares
Top ΔOI: C 155 +20,142 ｜ P 140 +319 ｜ C 165 +289
仓位参考: Max Pain 139 ｜ Call Wall 155（+3.2%）（OI 20.5k） ｜ Put Wall 144（-4.1%，弱）（OI 0.8k）
量化解读： 存量 Call 重｜ATM IV 49.3%｜历史 Rank 37%（近端代理）｜IV/RV 1.17×（近似）｜净 delta 敞口 正 589,618 股

📆 12-23 Forward Structure
存量OI: C 4.7k / P 10.0k，今日变化ΔOI: C +1.5k / P +2.3k，平值价格ATM: C $4.32 / P $4.70 ｜ ATM IV 50.2%，净 delta 敞口 -38k shares
Top ΔOI: P 149 +1,232 ｜ C 155 +442 ｜ C 160 +410
仓位参考: Max Pain 148 ｜ Call Wall 150（-0.1%，弱）（OI 0.8k） ｜ Put Wall 145（-3.4%）（OI 4.8k）
量化解读： 存量 Put 重｜ATM IV 50.2%｜历史 Rank 37%（近端代理）｜IV/RV 1.19×（近似）｜净 delta 敞口 负 38,005 股

📆 12-24 Forward Structure
存量OI: C 77.6k / P 40.0k，今日变化ΔOI: C +4.5k / P +4.3k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 0.0%，净 delta 敞口 -24k shares
Top ΔOI: C 162 +2,173 ｜ P 142 +1,143 ｜ P 143 +1,103
仓位参考: Max Pain 140 ｜ Call Wall 160（+6.6%，弱）（OI 11.8k） ｜ Put Wall 140（-6.8%）（OI 8.0k）
量化解读： 存量 Call 重｜净 delta 敞口 负 24,361 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-16/SPCX_morning.json