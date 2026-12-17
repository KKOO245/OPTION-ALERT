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
🟡 **近现价集中开仓**: 12-21 140C ΔOI +2,472（距现价 +1.6%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## NVDA---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
NVDA: 今开 130.41 → 收盘 137.77（+5.6%） ｜ 今日高 138.46 ｜ 低 130.39 ｜ 昨收 123.28 → 收盘 137.77（+11.8%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.90 | OI比 0.62 | ATM IV 63.6% | Skew -2.6pp | Term 0.89 | ExpMove ±0.0%（近端） | Rank 83%
量化视角： IV 历史高位（Rank 83%，期权偏贵）｜期限结构倒挂（Term 0.89，近月 IV 高于远月）｜Put 保护异常便宜（Skew -2.6pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.62）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.90×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.62×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-18（1D）±0.0% ｜ 12-21（4D）±4.6% ｜ 12-23（6D）±6.3% ｜ 12-24（7D）±0.0%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 264,003,430 | GEX Change vs 上次快照 -12,144,581 | Flip: Primary Flip: 125.52（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 98%（带内） ｜ IV 有效性: VALID 1152 / LOW 258 / INVALID 1544
结构观察区: Primary Flip 125.52（全链重定价，覆盖 98%）
最近结构参考: Flip 126（现价高于该位 9.8%）
量化视角： 正 Gamma（2.64亿，无历史分位）｜正 Gamma 减弱（1214万）｜现价位于 Flip 上方 9.76%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 133（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 126（全链重定价，覆盖 98%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 130.0C — Vol 51,304 | 最新价 $8.08 | OI 69553→82912 (ΔOI +13359张) | ΔOI/Volume 26.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增13359张（+19.2% vs前日OI），连续性待观察（方向未知）
01-15 125.0C — Vol 22,113 | 最新价 $17.03 | OI 24374→37607 (ΔOI +13233张) | ΔOI/Volume 59.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增13233张（+54.3% vs前日OI），连续性待观察（方向未知）
12-24 130.0C — Vol 19,491 | 最新价 $9.62 | OI 17643→27928 (ΔOI +10285张) | ΔOI/Volume 52.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增10285张（+58.3% vs前日OI），连续性待观察（方向未知）
12-18 125.0C — Vol 29,108 | 最新价 $13.00 | OI 25453→33732 (ΔOI +8279张) | ΔOI/Volume 28.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8279张（+32.5% vs前日OI），连续性待观察（方向未知）
01-15 140.0C — Vol 33,606 | 最新价 $8.04 | OI 44123→52270 (ΔOI +8147张) | ΔOI/Volume 24.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8147张（+18.5% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 53,303 张（Put 0 / Call 53,303），跨 3 个期限——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-18  C +71.7k / P -17.2k ｜ Activity MEDIUM △ ｜ 1D
12-21  C +17.7k / P +16.1k ｜ Activity HIGH ｜ 4D
12-23  C +13.1k / P +6.3k ｜ Activity HIGH ｜ 6D
12-24  C +38.7k / P +28.3k ｜ Activity HIGH ｜ 7D

📆 12-18 Forward Structure
存量OI: C 2381.8k / P 1486.2k，今日变化ΔOI: C +71.7k / P -17.2k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 49.8%，净 delta 敞口 9.7M shares
Top ΔOI: C 130 +13,359 ｜ P 160 -9,963 ｜ C 125 +8,279
仓位参考: Max Pain 133 ｜ Call Wall 130（-5.6%，弱）（OI 82.9k） ｜ Put Wall 125（-9.3%，弱）（OI 38.0k）
量化解读： 存量 Call 重｜ATM IV 49.8%｜历史 Rank 83%（近端代理）｜IV/RV 0.83×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 9,729,545 股

📆 12-21 Forward Structure
存量OI: C 70.5k / P 40.9k，今日变化ΔOI: C +17.7k / P +16.1k，平值价格ATM: C $3.18 / P $3.20 ｜ ATM IV 55.6%，净 delta 敞口 1.2M shares
Top ΔOI: C 130 +2,591 ｜ C 140 +2,472
仓位参考: Max Pain 123 ｜ Call Wall 140（+1.6%，弱）（OI 6.0k） ｜ Put Wall 125（-9.3%，弱）（OI 1.9k）
量化解读： 存量 Call 重｜ATM IV 55.6%｜历史 Rank 83%（近端代理）｜IV/RV 0.93×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 1,189,628 股

📆 12-23 Forward Structure
存量OI: C 43.3k / P 20.9k，今日变化ΔOI: C +13.1k / P +6.3k，平值价格ATM: C $4.33 / P $4.40 ｜ ATM IV 62.1%，净 delta 敞口 792k shares
Top ΔOI: C 125 +2,276 ｜ C 130 +808
仓位参考: Max Pain 124 ｜ Call Wall 140（+1.6%）（OI 5.9k） ｜ Put Wall 133（-3.5%，弱）（OI 0.7k）
量化解读： 存量 Call 重｜ATM IV 62.1%｜历史 Rank 83%（近端代理）｜IV/RV 1.04×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 792,066 股

📆 12-24 Forward Structure
存量OI: C 304.3k / P 146.9k，今日变化ΔOI: C +38.7k / P +28.3k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 91.8%，净 delta 敞口 2.2M shares
Top ΔOI: C 130 +10,285 ｜ P 120 +6,273 ｜ C 165 +6,191
仓位参考: Max Pain 128 ｜ Call Wall 130（-5.6%，弱）（OI 27.9k） ｜ Put Wall 125（-9.3%，弱）（OI 6.1k）
量化解读： 存量 Call 重｜ATM IV 91.8%｜历史 Rank 83%（近端代理）｜IV/RV 1.53×（近似）｜净 delta 敞口 正 2,198,557 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-17/NVDA_evening.json