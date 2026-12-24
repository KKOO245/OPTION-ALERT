# 期权晚报 2026-12-24（快照 16:40 ET）

📊 市场环境

SPY $740.23 ｜ QQQ $680.84
VIX 14.82 ↓5.5%（5D -27.3%） ｜ Vol Regime: LOW
CNN 恐惧贪婪 54.3（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-24 21:40） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-28 39C ΔOI +1,946（距现价 +1.8%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SLV---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SLV: 今开 38.27 → 收盘 38.30（+0.1%） ｜ 今日高 38.67 ｜ 低 38.17 ｜ 昨收 37.86 → 收盘 38.30（+1.2%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2026-12-31，窗口结束前不做对错判定）

Options: P/C成交量 0.22 | OI比 0.38 | ATM IV 69.8% | Skew 53.4pp | Term 0.59 | ExpMove ±2.2%（近端） | Rank 94%
量化视角： IV 历史高位（Rank 94%，期权偏贵）｜期限结构倒挂（Term 0.59，近月 IV 高于远月）｜保护溢价显著（Skew 53.4pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.38）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.22×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.38×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-28（4D）±2.2% ｜ 12-30（6D）±3.4% ｜ 12-31（7D）±4.3% ｜ 01-04（11D）±4.8%
   ⇒ IV–VIX Spread: +55.0pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 56,511,688 | GEX Change vs 上次快照 -21,953,281 | Flip: Primary Flip: 36.71（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 92%（带内） ｜ IV 有效性: VALID 713 / LOW 316 / INVALID 791
结构观察区: Primary Flip 36.71（全链重定价，覆盖 92%）
Put Wall 35（弱结构｜现价高于该位 9.4%）
最近结构参考: Flip 37（现价高于该位 4.3%）
量化视角： 正 Gamma（5651万，无历史分位）｜正 Gamma 减弱（2195万）｜现价位于 Flip 上方 4.33%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 35（Put Wall，弱结构） / 38（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 37（全链重定价，覆盖 92%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 37.0C — Vol 444 | 最新价 $2.20 | OI 2833→9965 (ΔOI +7132张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7132张（+251.8% vs前日OI），连续性待观察（方向未知）
01-22 42.0C — Vol 80 | 最新价 $0.61 | OI 865→6271 (ΔOI +5406张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5406张（+625.0% vs前日OI），连续性待观察（方向未知）
01-22 44.0C — Vol 94 | 最新价 $0.36 | OI 679→5920 (ΔOI +5241张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5241张（+771.9% vs前日OI），连续性待观察（方向未知）
01-15 71.5C — Vol 9 | 最新价 $0.01 | OI 801→3514 (ΔOI +2713张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2713张（+338.7% vs前日OI），连续性待观察（方向未知）
01-15 24.5P — Vol 697 | 最新价 $0.02 | OI 98→2591 (ΔOI +2493张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2493张（+2543.9% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 22,985 张（Put 2,493 / Call 20,492），跨 2 个期限｜远端彩票/名义（1 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-28  C +5.3k / P +2.5k ｜ Activity HIGH ｜ 4D
12-30  C +2.0k / P +1.9k ｜ Activity HIGH ｜ 6D
12-31  C +14.2k / P -10.5k ｜ Activity HIGH ｜ 7D
01-04  C +0.4k / P +0.4k ｜ Activity HIGH ｜ 11D

📆 12-28 Forward Structure
存量OI: C 16.1k / P 11.8k，今日变化ΔOI: C +5.3k / P +2.5k，平值价格ATM: C $0.35 / P $0.49 ｜ ATM IV 24.4%，净 delta 敞口 131k shares
Top ΔOI: C 39 +1,946 ｜ P 36 +815
仓位参考: Max Pain 38 ｜ Call Wall 39（+1.8%，弱）（OI 2.4k） ｜ Put Wall 37（-3.4%）（OI 5.2k）
量化解读： 存量 Call 重｜ATM IV 24.4%｜历史 Rank 94%（近端代理）｜IV/RV 0.58×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 131,408 股

📆 12-30 Forward Structure
存量OI: C 5.0k / P 4.5k，今日变化ΔOI: C +2.0k / P +1.9k，平值价格ATM: C $0.56 / P $0.74 ｜ ATM IV 34.1%，净 delta 敞口 50k shares
Top ΔOI: P 37 +363
仓位参考: Max Pain 38 ｜ Call Wall 40（+4.4%）（OI 1.3k） ｜ Put Wall 37（-3.4%，弱）（OI 0.4k）
量化解读： 存量两侧均衡｜ATM IV 34.1%｜历史 Rank 94%（近端代理）｜IV/RV 0.81×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 49,874 股

📆 12-31 Forward Structure
存量OI: C 370.2k / P 43.4k，今日变化ΔOI: C +14.2k / P -10.5k，平值价格ATM: C $0.73 / P $0.90 ｜ ATM IV 36.9%，净 delta 敞口 1.4M shares
Top ΔOI: P 47 -6,425 ｜ C 41 +6,030 ｜ C 41 +4,631
仓位参考: Max Pain 39 ｜ Call Wall 42（+9.7%，弱）（OI 8.1k） ｜ Put Wall 35（-8.6%，弱）（OI 5.4k）
量化解读： 存量 Call 重｜ATM IV 36.9%｜历史 Rank 94%（近端代理）｜IV/RV 0.88×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 1,440,451 股

📆 01-04 Forward Structure
存量OI: C 2.3k / P 0.9k，今日变化ΔOI: C +0.4k / P +0.4k，平值价格ATM: C $0.82 / P $1.03 ｜ ATM IV 32.7%，净 delta 敞口 6k shares
Top ΔOI: C 40 +93 ｜ P 36 +74 ｜ C 37 +74
仓位参考: Max Pain 38 ｜ Call Wall 39（+1.8%）（OI 0.8k） ｜ Put Wall 36.5（-4.7%，弱）（OI 75）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 32.7%｜历史 Rank 94%（近端代理）｜IV/RV 0.78×（近似）｜净 delta 敞口 正 5,646 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime RANGE | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol LOW（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-24/SLV_evening.json