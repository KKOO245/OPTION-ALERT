# 期权晨报 2026-12-31（快照 10:20 ET）

📊 市场环境

SPY $725.20 ｜ QQQ $661.71
VIX 17.55 ↑4.3%（5D +11.9%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 41.7（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-31 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览: 今日无重点项（机械检查 highlight_v1）


## BE---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
BE  昨收 210.36 → 今开 207.76（-1.2%） | 较昨收变动（含盘初走势） ｜ 今日高 210.97 ｜ 低 204.16

Options: P/C成交量 0.72 | OI比 0.56 | ATM IV 85.7% | Skew 2.3pp | Term 0.92 | ExpMove ±8.6%（近端） | Rank 44%
量化视角： IV 中性（Rank 44%）｜期限结构正常（Term 0.92）｜保护溢价中性（Skew 2.3pp）｜存量 Call 偏重（OI比 0.56）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.72×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.56×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 01-08（8D）±8.6% ｜ 01-15（15D）±12.8% ｜ 01-22（22D）±14.1% ｜ 01-29（29D）±17.4%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 5,603,299 | GEX Change vs 上次快照 682,116 | Flip: Primary Flip: 200.56（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 97%（带内） ｜ IV 有效性: VALID 464 / LOW 125 / INVALID 185
结构观察区: Primary Flip 200.56（全链重定价，覆盖 97%）
Call Wall 220（弱结构｜现价低于该位 5.9%）
最近结构参考: Flip 201（现价高于该位 3.2%）
量化视角： 正 Gamma（560万，无历史分位）｜正 Gamma 增强（+68万）｜现价位于 Flip 上方 3.20%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 205（MaxPain，仅结算参考）；上方 220（Call Wall，弱结构）。
• Gamma 区域：切换参考 201（全链重定价，覆盖 97%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 160.0P — Vol 1,411 | 最新价 $0.01 | OI 369→1764 (ΔOI +1395张) | ΔOI/Volume 98.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1395张（+378.1% vs前日OI），连续性待观察（方向未知）
12-31 210.0C — Vol 2,460 | 最新价 $3.68 | OI 1700→2340 (ΔOI +640张) | ΔOI/Volume 26.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增640张（+37.6% vs前日OI），连续性待观察（方向未知）
12-31 172.5P — Vol 585 | 最新价 $0.02 | OI 515→1019 (ΔOI +504张) | ΔOI/Volume 86.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增504张（+97.9% vs前日OI），连续性待观察（方向未知）
12-31 215.0C — Vol 3,233 | 最新价 $1.68 | OI 1472→1746 (ΔOI +274张) | ΔOI/Volume 8.5% | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增274张（+18.6% vs前日OI），值得跟踪（方向未知）
01-15 155.0P — Vol 313 | 最新价 $0.75 | OI 1014→1288 (ΔOI +274张) | ΔOI/Volume 87.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增274张（+27.0% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 3,087 张（Put 2,173 / Call 914），跨 2 个期限｜远端彩票/名义（3 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 38.7k / P 21.5k，今日成交量: C 4.2k / P 4.5k，平值价格ATM: C $1.56 / P $2.29 ｜ ATM IV 85.7%，预期波动 ±1.9%，Max Pain 205
Top ΔOI: P 160 +1,395 ｜ C 210 +640 ｜ P 172 +504

📆 Forward Expiration Structure

01-08  C +1.5k / P +1.2k ｜ Activity MEDIUM △ ｜ 8D
01-15  C -15 / P +0.5k ｜ Activity MEDIUM △ ｜ 15D
01-22  C +0.1k / P +91 ｜ Activity LOW ｜ 22D
01-29  C +0.3k / P +0.3k ｜ Activity MEDIUM △ ｜ 29D

📆 01-08 Forward Structure
存量OI: C 10.6k / P 8.4k，今日变化ΔOI: C +1.5k / P +1.2k，平值价格ATM: C $8.85 / P $8.96 ｜ ATM IV 71.1%，净 delta 敞口 14k shares
Top ΔOI: C 220 +221 ｜ P 200 +188
仓位参考: Max Pain 205 ｜ Call Wall 225（+8.7%，弱）（OI 0.9k） ｜ Put Wall 190（-8.2%，弱）（OI 1.0k）
量化解读： 存量 Call 重｜ATM IV 71.1%｜历史 Rank 44%（近端代理）｜IV/RV 0.92×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 14,107 股

01-15（MEDIUM △）Top ΔOI: 220C -393
01-15（MEDIUM △）仓位参考: Max Pain 170 ｜ Call Wall 200（-3.4%，弱）（OI 8.8k） ｜ Put Wall 200（-3.4%，弱）（OI 4.6k）

01-22（Activity LOW）仓位参考: Max Pain 205 ｜ Call Wall 220（+6.3%，弱）（OI 0.3k） ｜ Put Wall 190（-8.2%，弱）（OI 0.2k）

01-29（MEDIUM △）Top ΔOI: 220C +52 ｜ 215C +45
01-29（MEDIUM △）仓位参考: Max Pain 210 ｜ Call Wall 210（+1.5%，弱）（OI 0.2k） ｜ Put Wall 195（-5.8%，弱）（OI 0.2k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-31/BE_morning.json