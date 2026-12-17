# 期权晨报 2026-12-17（快照 10:20 ET）

📊 市场环境

SPY $717.75 ｜ QQQ $667.39
VIX 21.35 ↓10.2%（5D -18.6%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 32.0（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-17 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周四 12-17 08:30　【高】新屋开工　预测 1.254 ｜ 实际 1.191 ｜ 前值 1.282　✅ 今日已公布
- 周四 12-17 08:30　【高】建筑许可 Prel　预测 1.31 ｜ 实际 1.191 ｜ 前值 1.295　✅ 今日已公布

🔍 重点速览
🔴 **事件差分**: 12-18（1D）ATM IV 111.2% vs 12-24 86.2%（差 +25.0pp），覆盖 新屋开工、建筑许可 Prel
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）


## BE---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
BE  昨收 192.02 → 今开 203.32（+5.9%） | 较昨收变动（含盘初走势） ｜ 今日高 215.75 ｜ 低 202.25

Options: P/C成交量 0.53 | OI比 0.87 | ATM IV 111.2% | Skew 5.0pp | Term 0.74 | ExpMove ±5.3%（近端） | Rank 68%
量化视角： IV 中性（Rank 68%）｜期限结构倒挂（Term 0.74，近月 IV 高于远月）｜保护溢价中性（Skew 5.0pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.53×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.87×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-18（1D）±5.3% ｜ 12-24（7D）±9.4% ｜ 12-31（14D）±6.4% ｜ 01-08（22D）±16.1%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 12,704,521 | GEX Change vs 上次快照 11,004,154 | Flip: Primary Flip: 193.36（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 463 / LOW 170 / INVALID 325
结构观察区: Primary Flip 193.36（全链重定价，覆盖 100%）
Call Wall 200（弱结构｜现价高于该位 6.6%）
最近结构参考: Call Wall 200（现价高于该位 6.6%）
量化视角： 正 Gamma（1270万，无历史分位）｜正 Gamma 增强（+1100万）｜现价位于 Flip 上方 10.26%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 190（MaxPain，仅结算参考） / 200（Call Wall，弱结构）。
• Gamma 区域：切换参考 193（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 345.0C — Vol 2,213 | 最新价 $0.03 | OI 15→2214 (ΔOI +2199张) | ΔOI/Volume 99.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2199张（+14660.0% vs前日OI），连续性待观察（方向未知）
12-18 170.0P — Vol 4,382 | 最新价 $0.76 | OI 4435→5696 (ΔOI +1261张) | ΔOI/Volume 28.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1261张（+28.4% vs前日OI），连续性待观察（方向未知）
01-15 290.0C — Vol 1,037 | 最新价 $1.03 | OI 2999→3771 (ΔOI +772张) | ΔOI/Volume 74.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增772张（+25.7% vs前日OI），连续性待观察（方向未知）
12-24 170.0P — Vol 959 | 最新价 $2.88 | OI 638→1177 (ΔOI +539张) | ΔOI/Volume 56.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增539张（+84.5% vs前日OI），连续性待观察（方向未知）
12-18 210.0C — Vol 3,231 | 最新价 $1.23 | OI 4115→4463 (ΔOI +348张) | ΔOI/Volume 10.8% | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增348张（+8.5% vs前日OI），值得跟踪（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 5,119 张（Put 1,800 / Call 3,319），跨 4 个期限｜有实质成本保护 1 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-18  C +1.8k / P +0.3k ｜ Activity MEDIUM △ ｜ 1D
12-24  C +1.7k / P +2.0k ｜ Activity HIGH ｜ 7D
12-31  C +2.4k / P +0.2k ｜ Activity HIGH ｜ 14D
01-08  C +0.2k / P +0.1k ｜ Activity HIGH ｜ 22D

📆 12-18 Forward Structure
存量OI: C 102.3k / P 88.6k，今日变化ΔOI: C +1.8k / P +0.3k，平值价格ATM: C $5.97 / P $5.40 ｜ ATM IV 111.2%，净 delta 敞口 125k shares
Top ΔOI: C 210 +348
仓位参考: Max Pain 190 ｜ Call Wall 200（-6.2%，弱）（OI 8.5k） ｜ Put Wall 200（-6.2%，弱）（OI 6.7k）
量化解读： 存量两侧均衡｜ATM IV 111.2%｜历史 Rank 68%（近端代理）｜IV/RV 0.97×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 124,595 股

📆 12-24 Forward Structure
存量OI: C 14.1k / P 14.4k，今日变化ΔOI: C +1.7k / P +2.0k，平值价格ATM: C $10.34 / P $9.70 ｜ ATM IV 86.2%，净 delta 敞口 48k shares
Top ΔOI: P 200 +315 ｜ C 225 +248
仓位参考: Max Pain 185 ｜ Call Wall 220（+3.2%）（OI 1.6k） ｜ Put Wall 200（-6.2%，弱）（OI 0.8k）
量化解读： 存量两侧均衡｜ATM IV 86.2%｜历史 Rank 68%（近端代理）｜IV/RV 0.75×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 47,947 股

📆 12-31 Forward Structure
存量OI: C 14.7k / P 8.3k，今日变化ΔOI: C +2.4k / P +0.2k，平值价格ATM: C $13.60 / P $0.00 ｜ ATM IV 80.6%，净 delta 敞口 5k shares
Top ΔOI: C 190 -136
仓位参考: Max Pain 190 ｜ Call Wall 200（-6.2%，弱）（OI 1.0k） ｜ Put Wall 200（-6.2%，弱）（OI 0.4k）
量化解读： 存量 Call 重｜ATM IV 80.6%｜历史 Rank 68%（近端代理）｜IV/RV 0.70×（近似）｜净 delta 敞口 正 5,346 股

📆 01-08 Forward Structure
存量OI: C 3.9k / P 3.1k，今日变化ΔOI: C +0.2k / P +0.1k，平值价格ATM: C $16.12 / P $18.15 ｜ ATM IV 81.5%，净 delta 敞口 9k shares
Top ΔOI: C 205 +34
仓位参考: Max Pain 195 ｜ Call Wall 210（-1.5%，弱）（OI 0.5k） ｜ Put Wall 205（-3.8%，弱）（OI 0.2k）
量化解读： 存量 Call 重｜ATM IV 81.5%｜历史 Rank 68%（近端代理）｜IV/RV 0.71×（近似）｜净 delta 敞口 正 9,274 股

📅 事件差分（观察，非因果）: 12-18（1D）ATM IV 111.2% vs 12-24 86.2%（差 +25.0pp）——覆盖 新屋开工、建筑许可 Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-17/BE_morning.json