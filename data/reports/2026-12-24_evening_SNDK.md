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
🟡 **近现价集中开仓**: 12-31 90C ΔOI +2,884（距现价 +2.9%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SNDK---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SNDK: 今开 86.46 → 收盘 87.46（+1.2%） ｜ 今日高 91.51 ｜ 低 86.44 ｜ 昨收 87.32 → 收盘 87.46（+0.2%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.52 | OI比 0.62 | ATM IV 64.4% | Skew 1.7pp | Term 1.19 | ExpMove ±7.1%（近端） | Rank 17%
量化视角： IV 历史低位（Rank 17%，期权偏便宜）｜期限结构正常偏陡（Term 1.19）｜保护溢价薄（Skew 1.7pp）｜存量 Call 偏重（OI比 0.62）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.52×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.62×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-31（7D）±7.1% ｜ 01-08（15D）±12.0% ｜ 01-15（22D）±11.6% ｜ 01-22（29D）±17.7%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 8,062,273 | GEX Change vs 上次快照 -33,394,036 | Flip: Primary Flip: 84.96（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 475 / LOW 404 / INVALID 351
结构观察区: Primary Flip 84.96（全链重定价，覆盖 100%）
最近结构参考: Flip 85（现价高于该位 2.9%）
量化视角： 正 Gamma（806万，无历史分位）｜正 Gamma 减弱（3339万）｜现价位于 Flip 上方 2.94%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 89（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 85（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 90.0C — Vol 8,088 | 最新价 $2.10 | OI 3718→6602 (ΔOI +2884张) | ΔOI/Volume 35.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2884张（+77.6% vs前日OI），连续性待观察（方向未知）
12-31 55.0P — Vol 2 | 最新价 $0.04 | OI 1895→4066 (ΔOI +2171张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2171张（+114.6% vs前日OI），连续性待观察（方向未知）
01-08 110.0C — Vol 282 | 最新价 $0.45 | OI 1865→3328 (ΔOI +1463张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1463张（+78.5% vs前日OI），连续性待观察（方向未知）
01-15 145.0C — Vol 11 | 最新价 $0.10 | OI 1159→2580 (ΔOI +1421张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1421张（+122.6% vs前日OI），连续性待观察（方向未知）
12-31 87.0C — Vol 778 | 最新价 $3.50 | OI 243→954 (ΔOI +711张) | ΔOI/Volume 91.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增711张（+292.6% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 8,650 张（Put 2,171 / Call 6,479），跨 3 个期限｜远端彩票/名义（1 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-31  C +8.2k / P +4.5k ｜ Activity HIGH ｜ 7D
01-08  C +2.1k / P +1.1k ｜ Activity HIGH ｜ 15D
01-15  C +2.5k / P -29.4k ｜ Activity MEDIUM △ ｜ 22D
01-22  C +0.8k / P +0.2k ｜ Activity HIGH ｜ 29D

📆 12-31 Forward Structure
存量OI: C 107.0k / P 66.4k，今日变化ΔOI: C +8.2k / P +4.5k，平值价格ATM: C $3.10 / P $3.10 ｜ ATM IV 64.4%，净 delta 敞口 356k shares
Top ΔOI: C 90 +2,884 ｜ C 87 +711
仓位参考: Max Pain 89 ｜ Call Wall 92（+5.2%，弱）（OI 8.8k） ｜ Put Wall 88.75（+1.5%）（OI 8.6k）
量化解读： 存量 Call 重｜ATM IV 64.4%｜历史 Rank 17%（近端代理）｜IV/RV 0.64×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 356,342 股

📆 01-08 Forward Structure
存量OI: C 25.1k / P 16.1k，今日变化ΔOI: C +2.1k / P +1.1k，平值价格ATM: C $5.19 / P $5.30 ｜ ATM IV 73.1%，净 delta 敞口 32k shares
Top ΔOI: C 110 +1,463 ｜ P 80 +377
仓位参考: Max Pain 90 ｜ Call Wall 90（+2.9%，弱）（OI 1.7k） ｜ Put Wall 80（-8.5%，弱）（OI 2.5k）
量化解读： 存量 Call 重｜ATM IV 73.1%｜历史 Rank 17%（近端代理）｜IV/RV 0.73×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 31,994 股

01-15（MEDIUM △）Top ΔOI: 142P -7,773 ｜ 143P -4,801
01-15（MEDIUM △）仓位参考: Max Pain 92 ｜ Call Wall 88.75（+1.5%，弱）（OI 23.3k） ｜ Put Wall 87.5（+0.0%，弱）（OI 23.3k）

📆 01-22 Forward Structure
存量OI: C 11.2k / P 8.3k，今日变化ΔOI: C +0.8k / P +0.2k，平值价格ATM: C $9.30 / P $6.20 ｜ ATM IV 76.9%，净 delta 敞口 21k shares
Top ΔOI: C 100 +312
仓位参考: Max Pain 90 ｜ Call Wall 90（+2.9%，弱）（OI 1.2k） ｜ Put Wall 85（-2.8%，弱）（OI 0.7k）
量化解读： 存量 Call 重｜ATM IV 76.9%｜历史 Rank 17%（近端代理）｜IV/RV 0.77×（近似）｜净 delta 敞口 正 20,589 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-24/SNDK_evening.json