# 期权晨报 2026-12-10（快照 10:20 ET）

📊 市场环境

SPY $702.34 ｜ QQQ $632.60
VIX 21.64 ↑4.4%（5D +17.2%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 24.1（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-10 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周四 12-10 08:30　【高】Core Inflation Rate MoM　预测 0.2 ｜ 实际 0.2 ｜ 前值 0.3　✅ 今日已公布
- 周四 12-10 08:30　【高】Core Inflation Rate YoY　预测 2.9 ｜ 实际 2.9 ｜ 前值 2.6　✅ 今日已公布
- 周四 12-10 08:30　【高】Inflation Rate MoM　预测 -0.1 ｜ 实际 -0.1 ｜ 前值 0.4　✅ 今日已公布
- 周四 12-10 08:30　【高】Inflation Rate YoY　预测 3.7 ｜ 实际 3.7 ｜ 前值 3.7　✅ 今日已公布

🔍 重点速览
🔴 **事件差分**: 12-11（1D）ATM IV 61.3% vs 12-14 45.1%（差 +16.2pp），覆盖 Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-11 357P ΔOI +3,777（距现价 -0.0%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-14 390C ΔOI -9,228 占该期限总 OI 21.3%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## TSLA---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
TSLA  昨收 349.02 → 今开 349.35（+0.1%） | 较昨收变动（含盘初走势） ｜ 今日高 362.45 ｜ 低 348.86

Options: P/C成交量 0.49 | OI比 1.52 | ATM IV 61.3% | Skew 2.8pp | Term 0.94 | ExpMove ±2.9%（近端） | Rank 71%
量化视角： IV 中性（Rank 71%）｜期限结构正常（Term 0.94）｜保护溢价中性（Skew 2.8pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.49×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 1.52×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 12-11（1D）±2.9% ｜ 12-14（4D）±3.9% ｜ 12-16（6D）±5.2% ｜ 12-18（8D）±6.3%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) 378,495 | GEX Change vs 上次快照 40,685,779 | Flip: Primary Flip: 357.48（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 98%（带内） ｜ IV 有效性: VALID 1153 / LOW 349 / INVALID 1550
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 357.48（全链重定价，覆盖 98%）
最近结构参考: Flip 357（现价高于该位 0.0%）
量化视角： 正 Gamma（38万，无历史分位）｜由负转正（+4069万）｜现价位于 Flip 上方 0.02%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 362（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 357（全链重定价，覆盖 98%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 357.5P — Vol 6,897 | 最新价 $11.80 | OI 1048→4825 (ΔOI +3777张) | ΔOI/Volume 54.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3777张（+360.4% vs前日OI），连续性待观察（方向未知）
12-11 360.0C — Vol 14,630 | 最新价 $2.53 | OI 5213→8493 (ΔOI +3280张) | ΔOI/Volume 22.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3280张（+62.9% vs前日OI），连续性待观察（方向未知）
12-11 370.0C — Vol 13,899 | 最新价 $0.89 | OI 2991→6256 (ΔOI +3265张) | ΔOI/Volume 23.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3265张（+109.2% vs前日OI），连续性待观察（方向未知）
12-24 345.0C — Vol 3,495 | 最新价 $17.90 | OI 36→3211 (ΔOI +3175张) | ΔOI/Volume 90.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3175张（+8819.4% vs前日OI），连续性待观察（方向未知）
12-18 360.0C — Vol 5,284 | 最新价 $7.80 | OI 7491→10387 (ΔOI +2896张) | ΔOI/Volume 54.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2896张（+38.7% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 16,393 张（Put 3,777 / Call 12,616），跨 3 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $4M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-11  C +28.3k / P +8.4k ｜ Activity HIGH ｜ 1D
12-14  C -4.6k / P +2.4k ｜ Activity HIGH ｜ 4D
12-16  C +3.5k / P +2.2k ｜ Activity HIGH ｜ 6D
12-18  C +13.2k / P -3.0k ｜ Activity HIGH ｜ 8D

📆 12-11 Forward Structure
存量OI: C 178.7k / P 271.9k，今日变化ΔOI: C +28.3k / P +8.4k，平值价格ATM: C $5.22 / P $5.00 ｜ ATM IV 61.3%，净 delta 敞口 1.3M shares
Top ΔOI: P 357 +3,777 ｜ C 360 +3,280 ｜ C 370 +3,265
仓位参考: Max Pain 362 ｜ Call Wall 380（+6.3%，弱）（OI 9.2k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 61.3%｜历史 Rank 71%（近端代理）｜IV/RV 0.86×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 1,259,779 股

📆 12-14 Forward Structure
存量OI: C 31.7k / P 11.5k，今日变化ΔOI: C -4.6k / P +2.4k，平值价格ATM: C $7.00 / P $6.90 ｜ ATM IV 45.1%，净 delta 敞口 101k shares
Top ΔOI: C 390 -9,228 ｜ P 345 +1,307
仓位参考: Max Pain 365 ｜ Call Wall 390（+9.1%）（OI 9.3k） ｜ Put Wall 345（-3.5%）（OI 1.9k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 45.1%｜历史 Rank 71%（近端代理）｜IV/RV 0.63×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 100,508 股

📆 12-16 Forward Structure
存量OI: C 11.6k / P 6.8k，今日变化ΔOI: C +3.5k / P +2.2k，平值价格ATM: C $9.55 / P $9.20 ｜ ATM IV 49.5%，净 delta 敞口 82k shares
仓位参考: Max Pain 375 ｜ Call Wall 390（+9.1%，弱）（OI 0.5k） ｜ Put Wall 340（-4.9%，弱）（OI 0.4k）
量化解读： 存量 Call 重｜ATM IV 49.5%｜历史 Rank 71%（近端代理）｜IV/RV 0.70×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 81,762 股

📆 12-18 Forward Structure
存量OI: C 508.6k / P 414.8k，今日变化ΔOI: C +13.2k / P -3.0k，平值价格ATM: C $11.50 / P $11.08 ｜ ATM IV 52.5%，净 delta 敞口 957k shares
Top ΔOI: P 440 -2,909 ｜ C 360 +2,896 ｜ P 450 -2,286
仓位参考: Max Pain 355 ｜ Call Wall 360（+0.7%，弱）（OI 10.4k） ｜ Put Wall 350（-2.1%，弱）（OI 14.4k）
量化解读： 存量 Call 重｜ATM IV 52.5%｜历史 Rank 71%（近端代理）｜IV/RV 0.74×（近似）｜净 delta 敞口 正 956,882 股

📅 事件差分（观察，非因果）: 12-11（1D）ATM IV 61.3% vs 12-14 45.1%（差 +16.2pp）——覆盖 Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-10/TSLA_morning.json