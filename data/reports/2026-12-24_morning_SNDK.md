# 期权晨报 2026-12-24（快照 10:20 ET）

📊 市场环境

SPY $739.54 ｜ QQQ $680.84
VIX 15.22 ↓2.9%（5D -25.3%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 54.3（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-24 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-31 90C ΔOI +2,884（距现价 -0.5%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SNDK---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SNDK  昨收 87.32 → 今开 86.46（-1.0%） | 较昨收变动（含盘初走势） ｜ 今日高 91.51 ｜ 低 86.44

Options: P/C成交量 0.34 | OI比 0.52 | ATM IV 99.9% | Skew -0.5pp | Term 0.76 | ExpMove ±7.3%（近端） | Rank 49%
量化视角： IV 中性（Rank 49%）｜期限结构倒挂（Term 0.76，近月 IV 高于远月）｜Put 保护异常便宜（Skew -0.5pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.52）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.34×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.52×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-31（7D）±7.3% ｜ 01-08（15D）±11.9% ｜ 01-15（22D）±14.9% ｜ 01-22（29D）±17.0%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 41,456,309 | GEX Change vs 上次快照 19,289,249 | Flip: Primary Flip: 83.47（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 93%（带内） ｜ IV 有效性: VALID 580 / LOW 495 / INVALID 497
结构观察区: Primary Flip 83.47（全链重定价，覆盖 93%）
最近结构参考: Flip 83（现价高于该位 8.4%）
量化视角： 正 Gamma（4146万，无历史分位）｜正 Gamma 增强（+1929万）｜现价位于 Flip 上方 8.42%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 87（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 83（全链重定价，覆盖 93%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-24 85.0P — Vol 10,405 | 最新价 $0.43 | OI 5093→9598 (ΔOI +4505张) | ΔOI/Volume 43.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4505张（+88.5% vs前日OI），连续性待观察（方向未知）
12-31 90.0C — Vol 9,033 | 最新价 $2.42 | OI 3718→6602 (ΔOI +2884张) | ΔOI/Volume 31.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2884张（+77.6% vs前日OI），连续性待观察（方向未知）
12-31 55.0P — Vol 1,100 | 最新价 $0.05 | OI 1895→4066 (ΔOI +2171张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2171张（+114.6% vs前日OI），连续性待观察（方向未知）
12-24 88.0C — Vol 6,829 | 最新价 $1.05 | OI 1376→3071 (ΔOI +1695张) | ΔOI/Volume 24.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1695张（+123.2% vs前日OI），连续性待观察（方向未知）
01-08 110.0C — Vol 2,027 | 最新价 $0.65 | OI 1865→3328 (ΔOI +1463张) | ΔOI/Volume 72.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1463张（+78.5% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 12,718 张（Put 6,676 / Call 6,042），跨 3 个期限｜远端彩票/名义（1 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 144.8k / P 75.0k，今日成交量: C 39.5k / P 13.5k，平值价格ATM: C $0.68 / P $0.72 ｜ ATM IV 99.9%，预期波动 ±1.5%，Max Pain 87
Top ΔOI: P 85 +4,505 ｜ C 88 +1,695 ｜ C 85 +1,341

📆 Forward Expiration Structure

12-31  C +8.2k / P +4.5k ｜ Activity HIGH ｜ 7D
01-08  C +2.1k / P +1.1k ｜ Activity HIGH ｜ 15D
01-15  C +2.5k / P -29.4k ｜ Activity HIGH ｜ 22D
01-22  C +0.8k / P +0.2k ｜ Activity MEDIUM △ ｜ 29D

📆 12-31 Forward Structure
存量OI: C 107.0k / P 66.4k，今日变化ΔOI: C +8.2k / P +4.5k，平值价格ATM: C $3.59 / P $3.00 ｜ ATM IV 64.6%，净 delta 敞口 497k shares
Top ΔOI: C 90 +2,884 ｜ C 87 +711
仓位参考: Max Pain 89 ｜ Call Wall 92（+1.7%，弱）（OI 8.8k） ｜ Put Wall 88.75（-1.9%）（OI 8.6k）
量化解读： 存量 Call 重｜ATM IV 64.6%｜历史 Rank 49%（近端代理）｜IV/RV 0.64×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 496,935 股

📆 01-08 Forward Structure
存量OI: C 25.1k / P 16.1k，今日变化ΔOI: C +2.1k / P +1.1k，平值价格ATM: C $5.70 / P $5.03 ｜ ATM IV 72.1%，净 delta 敞口 53k shares
Top ΔOI: C 110 +1,463 ｜ P 80 +377
仓位参考: Max Pain 90 ｜ Call Wall 90（-0.5%，弱）（OI 1.7k） ｜ Put Wall 85（-6.1%，弱）（OI 2.1k）
量化解读： 存量 Call 重｜ATM IV 72.1%｜历史 Rank 49%（近端代理）｜IV/RV 0.72×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 52,630 股

📆 01-15 Forward Structure
存量OI: C 909.4k / P 906.1k，今日变化ΔOI: C +2.5k / P -29.4k，平值价格ATM: C $7.16 / P $6.35 ｜ ATM IV 75.8%，净 delta 敞口 2.9M shares
Top ΔOI: P 142 -7,773 ｜ P 143 -4,801 ｜ P 140 -3,531
仓位参考: Max Pain 92 ｜ Call Wall 88.75（-1.9%，弱）（OI 23.3k） ｜ Put Wall 87.5（-3.3%，弱）（OI 23.3k）
量化解读： 存量两侧均衡｜ATM IV 75.8%｜历史 Rank 49%（近端代理）｜IV/RV 0.76×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 2,879,244 股

01-22（MEDIUM △）Top ΔOI: 100C +312
01-22（MEDIUM △）仓位参考: Max Pain 90 ｜ Call Wall 90（-0.5%，弱）（OI 1.2k） ｜ Put Wall 85（-6.1%，弱）（OI 0.7k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-24/SNDK_morning.json