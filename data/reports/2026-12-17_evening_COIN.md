# 期权晚报 2026-12-17（快照 16:40 ET）

📊 市场环境

SPY $719.14 ｜ QQQ $667.39
VIX 20.38 ↓14.3%（5D -22.3%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 32.0（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-17 21:40） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周四 12-17 08:30　【高】新屋开工　预测 1.254 ｜ 实际 1.191 ｜ 前值 1.282　✅ 今日已公布
- 周四 12-17 08:30　【高】建筑许可 Prel　预测 1.31 ｜ 实际 1.191 ｜ 前值 1.295　✅ 今日已公布

🔍 重点速览
🟡 **事件差分**: 12-18 ATM IV 88.4% vs 12-24 75.0%（差 +13.4pp）
   ⇒ 覆盖事件的期限隐含波动相对相邻期限偏高（观察，非因果）
🟡 **近现价集中开仓**: 12-24 92C ΔOI +4,071（距现价 -0.9%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## COIN---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
COIN: 今开 89.77 → 收盘 92.87（+3.5%） ｜ 今日高 93.18 ｜ 低 88.88 ｜ 昨收 86.57 → 收盘 92.87（+7.3%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.91 | OI比 0.38 | ATM IV 88.5% | Skew -1.2pp | Term 0.89 | ExpMove ±4.0%（近端） | Rank 76%
量化视角： IV 历史高位（Rank 76%，期权偏贵）｜期限结构倒挂（Term 0.89，近月 IV 高于远月）｜Put 保护异常便宜（Skew -1.2pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.38）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.91×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.38×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-18（1D）±4.0% ｜ 12-24（7D）±8.2% ｜ 12-31（14D）±11.7% ｜ 01-08（22D）±15.1%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -7,335,758 | GEX Change vs 上次快照 1,160,079 | Flip: Primary Flip: 95.01（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 95%（带内） ｜ IV 有效性: VALID 397 / LOW 234 / INVALID 429
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 95.01（全链重定价，覆盖 95%）
最近结构参考: Flip 95（现价低于该位 2.3%）
量化视角： 负 Gamma（734万，无历史分位）｜负 Gamma 缓解（+116万）｜现价位于 Flip 下方 2.25%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 100（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 95（全链重定价，覆盖 95%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-24 88.0C — Vol 102 | 最新价 $6.45 | OI 7→4156 (ΔOI +4149张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4149张（+59271.4% vs前日OI），连续性待观察（方向未知）
12-24 92.0C — Vol 359 | 最新价 $4.43 | OI 29→4100 (ΔOI +4071张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4071张（+14037.9% vs前日OI），连续性待观察（方向未知）
12-24 80.0P — Vol 654 | 最新价 $0.50 | OI 977→2681 (ΔOI +1704张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1704张（+174.4% vs前日OI），连续性待观察（方向未知）
01-15 135.0C — Vol 1,142 | 最新价 $0.52 | OI 3020→4489 (ΔOI +1469张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1469张（+48.6% vs前日OI），连续性待观察（方向未知）
12-24 83.0P — Vol 109 | 最新价 $0.81 | OI 12→1137 (ΔOI +1125张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1125张（+9375.0% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 12,518 张（Put 2,829 / Call 9,689），跨 2 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-18  C -12.9k / P -3.8k ｜ Activity HIGH ｜ 1D
12-24  C +10.6k / P +7.1k ｜ Activity HIGH ｜ 7D
12-31  C +1.3k / P +0.6k ｜ Activity HIGH ｜ 14D
01-08  C +0.6k / P +0.3k ｜ Activity HIGH ｜ 22D

📆 12-18 Forward Structure
存量OI: C 187.0k / P 71.5k，今日变化ΔOI: C -12.9k / P -3.8k，平值价格ATM: C $1.69 / P $2.00 ｜ ATM IV 88.4%，净 delta 敞口 651k shares
Top ΔOI: C 101 -5,037 ｜ P 110 -3,588
仓位参考: Max Pain 100 ｜ Call Wall 102（+9.8%，弱）（OI 5.0k） ｜ Put Wall 85（-8.5%，弱）（OI 4.6k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 88.4%｜历史 Rank 76%（近端代理）｜IV/RV 1.15×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 650,632 股

📆 12-24 Forward Structure
存量OI: C 23.9k / P 18.1k，今日变化ΔOI: C +10.6k / P +7.1k，平值价格ATM: C $3.70 / P $3.90 ｜ ATM IV 75.0%，净 delta 敞口 535k shares
Top ΔOI: C 88 +4,149 ｜ C 92 +4,071 ｜ P 80 +1,704
仓位参考: Max Pain 90 ｜ Call Wall 88（-5.2%，弱）（OI 4.2k） ｜ Put Wall 90（-3.1%，弱）（OI 1.1k）
量化解读： 存量 Call 重｜ATM IV 75.0%｜历史 Rank 76%（近端代理）｜IV/RV 0.98×（近似）｜净 delta 敞口 正 535,468 股

📆 12-31 Forward Structure
存量OI: C 10.9k / P 9.7k，今日变化ΔOI: C +1.3k / P +0.6k，平值价格ATM: C $5.45 / P $5.38 ｜ ATM IV 75.0%，净 delta 敞口 43k shares
Top ΔOI: C 90 +93
仓位参考: Max Pain 100 ｜ Call Wall 95（+2.3%，弱）（OI 0.6k） ｜ Put Wall 100（+7.7%，弱）（OI 1.1k）
量化解读： 存量两侧均衡｜ATM IV 75.0%｜历史 Rank 76%（近端代理）｜IV/RV 0.98×（近似）｜净 delta 敞口 正 43,233 股

📆 01-08 Forward Structure
存量OI: C 4.9k / P 6.7k，今日变化ΔOI: C +0.6k / P +0.3k，平值价格ATM: C $6.09 / P $7.97 ｜ ATM IV 75.5%，净 delta 敞口 6k shares
仓位参考: Max Pain 95 ｜ Call Wall 95（+2.3%）（OI 1.3k） ｜ Put Wall 90（-3.1%，弱）（OI 0.5k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 75.5%｜历史 Rank 76%（近端代理）｜IV/RV 0.99×（近似）｜净 delta 敞口 正 5,705 股

📅 事件差分（观察，非因果）: 12-18（1D）ATM IV 88.4% vs 12-24 75.0%（差 +13.4pp）——覆盖 新屋开工、建筑许可 Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-17/COIN_evening.json