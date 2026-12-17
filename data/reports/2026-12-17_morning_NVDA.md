# 期权晨报 2026-12-17（快照 10:20 ET）

📊 市场环境

SPY $716.46 ｜ QQQ $663.01
VIX 21.35 ↓10.2%（5D -18.6%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 31.6（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-17 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周四 12-17 08:30　【高】新屋开工　预测 1.254 ｜ 实际 1.191 ｜ 前值 1.282　✅ 今日已公布
- 周四 12-17 08:30　【高】建筑许可 Prel　预测 1.31 ｜ 实际 1.191 ｜ 前值 1.295　✅ 今日已公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-18 130C ΔOI +13,359（距现价 -2.7%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## NVDA---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
NVDA  昨收 123.28 → 今开 130.41（+5.8%） | 较昨收变动（含盘初走势） ｜ 今日高 135.08 ｜ 低 130.39

Options: P/C成交量 0.58 | OI比 0.62 | ATM IV 70.1% | Skew 1.5pp | Term 0.83 | ExpMove ±0.0%（近端） | Rank 86%
量化视角： IV 历史高位（Rank 86%，期权偏贵）｜期限结构倒挂（Term 0.83，近月 IV 高于远月）｜保护溢价薄（Skew 1.5pp）｜存量 Call 偏重（OI比 0.62）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.58×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.62×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-18（1D）±0.0% ｜ 12-21（4D）±5.2% ｜ 12-23（6D）±6.6% ｜ 12-24（7D）±0.0%
   ⇒ IV–VIX Spread: +48.8pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 276,148,011 | GEX Change vs 上次快照 276,618,199 | Flip: Primary Flip: 123.99（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 98%（带内） ｜ IV 有效性: VALID 1171 / LOW 260 / INVALID 1523
结构观察区: Primary Flip 123.99（全链重定价，覆盖 98%）
最近结构参考: Flip 124（现价高于该位 7.7%）
量化视角： 正 Gamma（2.76亿，无历史分位）｜由负转正（+2.77亿）｜现价位于 Flip 上方 7.71%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 133（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 124（全链重定价，覆盖 98%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 130.0C — Vol 78,875 | 最新价 $0.82 | OI 69553→82912 (ΔOI +13359张) | ΔOI/Volume 16.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增13359张（+19.2% vs前日OI），连续性待观察（方向未知）
01-15 125.0C — Vol 33,902 | 最新价 $8.20 | OI 24374→37607 (ΔOI +13233张) | ΔOI/Volume 39.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增13233张（+54.3% vs前日OI），连续性待观察（方向未知）
12-24 130.0C — Vol 24,835 | 最新价 $2.41 | OI 17643→27928 (ΔOI +10285张) | ΔOI/Volume 41.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增10285张（+58.3% vs前日OI），连续性待观察（方向未知）
12-18 125.0C — Vol 94,807 | 最新价 $2.18 | OI 25453→33732 (ΔOI +8279张) | ΔOI/Volume 8.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8279张（+32.5% vs前日OI），连续性待观察（方向未知）
01-15 140.0C — Vol 41,496 | 最新价 $3.14 | OI 44123→52270 (ΔOI +8147张) | ΔOI/Volume 19.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8147张（+18.5% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 53,303 张（Put 0 / Call 53,303），跨 3 个期限——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-18  C +71.7k / P -17.2k ｜ Activity MEDIUM △ ｜ 1D
12-21  C +17.7k / P +16.1k ｜ Activity HIGH ｜ 4D
12-23  C +13.1k / P +6.3k ｜ Activity HIGH ｜ 6D
12-24  C +38.7k / P +28.3k ｜ Activity HIGH ｜ 7D

📆 12-18 Forward Structure
存量OI: C 2381.8k / P 1486.2k，今日变化ΔOI: C +71.7k / P -17.2k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 59.0%，净 delta 敞口 9.0M shares
Top ΔOI: C 130 +13,359 ｜ P 160 -9,963 ｜ C 125 +8,279
仓位参考: Max Pain 133 ｜ Call Wall 130（-2.7%，弱）（OI 82.9k） ｜ Put Wall 125（-6.4%，弱）（OI 38.0k）
量化解读： 存量 Call 重｜ATM IV 59.0%｜历史 Rank 86%（近端代理）｜IV/RV 0.98×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 9,002,736 股

📆 12-21 Forward Structure
存量OI: C 70.5k / P 40.9k，今日变化ΔOI: C +17.7k / P +16.1k，平值价格ATM: C $3.25 / P $3.65 ｜ ATM IV 58.9%，净 delta 敞口 910k shares
Top ΔOI: C 130 +2,591 ｜ C 140 +2,472
仓位参考: Max Pain 123 ｜ Call Wall 140（+4.8%，弱）（OI 6.0k） ｜ Put Wall 125（-6.4%，弱）（OI 1.9k）
量化解读： 存量 Call 重｜ATM IV 58.9%｜历史 Rank 86%（近端代理）｜IV/RV 0.98×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 910,374 股

📆 12-23 Forward Structure
存量OI: C 43.3k / P 20.9k，今日变化ΔOI: C +13.1k / P +6.3k，平值价格ATM: C $4.20 / P $4.60 ｜ ATM IV 63.0%，净 delta 敞口 638k shares
Top ΔOI: C 125 +2,276 ｜ C 130 +808 ｜ P 120 +729
仓位参考: Max Pain 124 ｜ Call Wall 140（+4.8%）（OI 5.9k） ｜ Put Wall 121（-9.4%，弱）（OI 0.7k）
量化解读： 存量 Call 重｜ATM IV 63.0%｜历史 Rank 86%（近端代理）｜IV/RV 1.05×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 637,561 股

📆 12-24 Forward Structure
存量OI: C 304.3k / P 146.9k，今日变化ΔOI: C +38.7k / P +28.3k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 62.0%，净 delta 敞口 1.8M shares
Top ΔOI: C 130 +10,285 ｜ P 120 +6,273 ｜ C 165 +6,191
仓位参考: Max Pain 128 ｜ Call Wall 130（-2.7%，弱）（OI 27.9k） ｜ Put Wall 125（-6.4%，弱）（OI 6.1k）
量化解读： 存量 Call 重｜ATM IV 62.0%｜历史 Rank 86%（近端代理）｜IV/RV 1.03×（近似）｜净 delta 敞口 正 1,825,072 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 3 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-17/NVDA_morning.json