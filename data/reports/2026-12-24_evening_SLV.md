# 期权晚报 2026-12-24（快照 21:01 ET）

📊 市场环境

SPY $740.23 ｜ QQQ $680.84
VIX 14.82 ↓5.5%（5D -27.3%） ｜ Vol Regime: LOW
CNN 恐惧贪婪 54.3（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-25 01:04） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-28 39C ΔOI +1,946（距现价 +1.8%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SLV---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SLV: 今开 38.27 → 收盘 38.30（+0.1%） ｜ 今日高 38.67 ｜ 低 38.17 ｜ 昨收 37.86 → 收盘 38.30（+1.2%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.46 | OI比 0.73 | ATM IV 24.4% | Skew -0.0pp | Term 1.68 | ExpMove ±2.2%（近端） | Rank 15%
量化视角： IV 历史低位（Rank 15%，期权偏便宜）｜期限结构正常偏陡（Term 1.68）｜Put 保护异常便宜（Skew -0.0pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.73）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.46×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.73×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-28（4D）±2.2% ｜ 12-30（6D）±3.4% ｜ 12-31（7D）±4.3% ｜ 01-04（11D）±4.8%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 48,407,101 | GEX Change vs 上次快照 -30,057,867 | Flip: Primary Flip: 36.96（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 707 / LOW 299 / INVALID 640
结构观察区: Primary Flip 36.96（全链重定价，覆盖 100%）
最近结构参考: Flip 37（现价高于该位 3.6%）
量化视角： 正 Gamma（4841万，无历史分位）｜正 Gamma 减弱（3006万）｜现价位于 Flip 上方 3.61%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 38（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 37（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 41.5C — Vol 171 | 最新价 $0.08 | OI 213→6243 (ΔOI +6030张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6030张（+2831.0% vs前日OI），连续性待观察（方向未知）
12-31 41.0C — Vol 638 | 最新价 $0.13 | OI 2012→6643 (ΔOI +4631张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4631张（+230.2% vs前日OI），连续性待观察（方向未知）
12-28 39.0C — Vol 3,869 | 最新价 $0.18 | OI 478→2424 (ΔOI +1946张) | ΔOI/Volume 50.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1946张（+407.1% vs前日OI），连续性待观察（方向未知）
12-31 42.0C — Vol 313 | 最新价 $0.06 | OI 7191→8108 (ΔOI +917张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增917张（+12.8% vs前日OI），值得跟踪（方向未知）
12-28 36.0P — Vol 192 | 最新价 $0.02 | OI 172→987 (ΔOI +815张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增815张（+473.8% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 14,339 张（Put 815 / Call 13,524），跨 2 个期限｜彩票/名义 1 档（价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-28  C +5.3k / P +2.5k ｜ Activity HIGH ｜ 4D
12-30  C +2.0k / P +1.9k ｜ Activity HIGH ｜ 6D
12-31  C +14.2k / P -10.5k ｜ Activity HIGH ｜ 7D
01-04  C +0.4k / P +0.4k ｜ Activity HIGH ｜ 11D

📆 12-28 Forward Structure
存量OI: C 16.1k / P 11.8k，今日变化ΔOI: C +5.3k / P +2.5k，平值价格ATM: C $0.35 / P $0.49 ｜ ATM IV 24.4%，净 delta 敞口 131k shares
Top ΔOI: C 39 +1,946 ｜ P 36 +815
仓位参考: Max Pain 38 ｜ Call Wall 39（+1.8%，弱）（OI 2.4k） ｜ Put Wall 37（-3.4%）（OI 5.2k）
量化解读： 存量 Call 重｜ATM IV 24.4%｜历史 Rank 15%（近端代理）｜IV/RV 0.58×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 131,408 股

📆 12-30 Forward Structure
存量OI: C 5.0k / P 4.5k，今日变化ΔOI: C +2.0k / P +1.9k，平值价格ATM: C $0.56 / P $0.74 ｜ ATM IV 34.1%，净 delta 敞口 50k shares
Top ΔOI: P 37 +363
仓位参考: Max Pain 38 ｜ Call Wall 40（+4.4%）（OI 1.3k） ｜ Put Wall 37（-3.4%，弱）（OI 0.4k）
量化解读： 存量两侧均衡｜ATM IV 34.1%｜历史 Rank 15%（近端代理）｜IV/RV 0.81×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 49,874 股

📆 12-31 Forward Structure
存量OI: C 370.2k / P 43.4k，今日变化ΔOI: C +14.2k / P -10.5k，平值价格ATM: C $0.73 / P $0.90 ｜ ATM IV 36.9%，净 delta 敞口 1.4M shares
Top ΔOI: P 47 -6,425 ｜ C 41 +6,030 ｜ C 41 +4,631
仓位参考: Max Pain 39 ｜ Call Wall 42（+9.7%，弱）（OI 8.1k） ｜ Put Wall 35（-8.6%，弱）（OI 5.4k）
量化解读： 存量 Call 重｜ATM IV 36.9%｜历史 Rank 15%（近端代理）｜IV/RV 0.88×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 1,440,451 股

📆 01-04 Forward Structure
存量OI: C 2.3k / P 0.9k，今日变化ΔOI: C +0.4k / P +0.4k，平值价格ATM: C $0.82 / P $1.03 ｜ ATM IV 32.7%，净 delta 敞口 6k shares
Top ΔOI: C 40 +93 ｜ P 36 +74 ｜ C 37 +74
仓位参考: Max Pain 38 ｜ Call Wall 39（+1.8%）（OI 0.8k） ｜ Put Wall 36.5（-4.7%，弱）（OI 75）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 32.7%｜历史 Rank 15%（近端代理）｜IV/RV 0.78×（近似）｜净 delta 敞口 正 5,646 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-24/SLV_evening.json