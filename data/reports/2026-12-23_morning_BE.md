# 期权晨报 2026-12-23（快照 10:21 ET）

📊 市场环境

SPY $734.46 ｜ QQQ $677.26
VIX 16.75 ↓1.5%（5D -34.1%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 48.7（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-23 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-23 08:30　【高】Personal Spending MoM　预测 0.3 ｜ 实际 0.4 ｜ 前值 0.2　✅ 今日已公布
- 周三 12-23 08:30　【高】PCE 物价 Price Index MoM　预测 0.2 ｜ 实际 0.2 ｜ 前值 0.3　✅ 今日已公布
- 周三 12-23 08:30　【高】Personal Income MoM　预测 0.3 ｜ 实际 0.3 ｜ 前值 0.8　✅ 今日已公布
- 周三 12-23 08:30　【高】GDP 增速 Rate QoQ Final　预测 4.3 ｜ 实际 4.3 ｜ 前值 2.2　✅ 今日已公布
- 周三 12-23 08:30　【高】耐用品订单 Orders MoM　预测 -0.6 ｜ 实际 -1.6 ｜ 前值 0.2　✅ 今日已公布

🔍 重点速览
🟡 **事件差分**: 12-24 ATM IV 78.8% vs 12-31 64.7%（差 +14.2pp）
   ⇒ 覆盖事件的期限隐含波动相对相邻期限偏高（观察，非因果）
🟡 **近现价集中开仓**: 12-24 217C ΔOI +531（距现价 +4.0%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## BE---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
BE  昨收 207.01 → 今开 204.16（-1.4%） | 较昨收变动（含盘初走势） ｜ 今日高 210.91 ｜ 低 201.08

Options: P/C成交量 0.75 | OI比 0.90 | ATM IV 78.8% | Skew 0.5pp | Term 0.93 | ExpMove ±3.5%（近端） | Rank 33%
量化视角： IV 中性（Rank 33%）｜期限结构正常（Term 0.93）｜保护溢价薄（Skew 0.5pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.75×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.90×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-24（1D）±3.5% ｜ 12-31（8D）±8.2% ｜ 01-08（16D）±12.0% ｜ 01-15（23D）±15.2%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 7,593,197 | GEX Change vs 上次快照 3,502,338 | Flip: Primary Flip: 200.04（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 523 / LOW 176 / INVALID 175
结构观察区: Primary Flip 200.04（全链重定价，覆盖 99%）
Call Wall 220（弱结构｜现价低于该位 4.9%）
最近结构参考: Flip 200（现价高于该位 4.6%）
量化视角： 正 Gamma（759万，无历史分位）｜正 Gamma 增强（+350万）｜现价位于 Flip 上方 4.55%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 200（MaxPain，仅结算参考）；上方 220（Call Wall，弱结构）。
• Gamma 区域：切换参考 200（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 200.0P — Vol 2,242 | 最新价 $12.20 | OI 3631→4771 (ΔOI +1140张) | ΔOI/Volume 50.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1140张（+31.4% vs前日OI），连续性待观察（方向未知）
12-24 217.5C — Vol 1,968 | 最新价 $1.30 | OI 404→935 (ΔOI +531张) | ΔOI/Volume 27.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增531张（+131.4% vs前日OI），连续性待观察（方向未知）
01-15 140.0P — Vol 522 | 最新价 $0.69 | OI 2745→3248 (ΔOI +503张) | ΔOI/Volume 96.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增503张（+18.3% vs前日OI），连续性待观察（方向未知）
12-24 212.5C — Vol 781 | 最新价 $2.46 | OI 504→952 (ΔOI +448张) | ΔOI/Volume 57.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增448张（+88.9% vs前日OI），连续性待观察（方向未知）
12-24 202.5P — Vol 742 | 最新价 $2.72 | OI 199→570 (ΔOI +371张) | ΔOI/Volume 50.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增371张（+186.4% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 2,993 张（Put 2,014 / Call 979），跨 2 个期限｜近端保护（2 档，距现价 ≤5%，权利金合计约 $1M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +1.1k / P +0.9k ｜ Activity HIGH ｜ 1D
12-31  C +1.2k / P +0.8k ｜ Activity HIGH ｜ 8D
01-08  C +0.4k / P +0.4k ｜ Activity MEDIUM △ ｜ 16D
01-15  C +0.9k / P +2.4k ｜ Activity HIGH ｜ 23D

📆 12-24 Forward Structure
存量OI: C 26.8k / P 24.2k，今日变化ΔOI: C +1.1k / P +0.9k，平值价格ATM: C $3.10 / P $4.20 ｜ ATM IV 78.8%，净 delta 敞口 57k shares
Top ΔOI: C 217 +531 ｜ C 212 +448 ｜ P 202 +371
仓位参考: Max Pain 200 ｜ Call Wall 220（+5.2%，弱）（OI 2.7k） ｜ Put Wall 210（+0.4%，弱）（OI 1.6k）
量化解读： 存量两侧均衡｜ATM IV 78.8%｜历史 Rank 33%（近端代理）｜IV/RV 0.77×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 56,946 股

📆 12-31 Forward Structure
存量OI: C 20.9k / P 10.2k，今日变化ΔOI: C +1.2k / P +0.8k，平值价格ATM: C $8.85 / P $8.31 ｜ ATM IV 64.7%，净 delta 敞口 20k shares
Top ΔOI: C 210 +279 ｜ C 220 +253
仓位参考: Max Pain 195 ｜ Call Wall 220（+5.2%，弱）（OI 1.7k） ｜ Put Wall 200（-4.4%，弱）（OI 0.7k）
量化解读： 存量 Call 重｜ATM IV 64.7%｜历史 Rank 33%（近端代理）｜IV/RV 0.63×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 20,327 股

01-08（MEDIUM △）Top ΔOI: 210C +156 ｜ 200P +107
01-08（MEDIUM △）仓位参考: Max Pain 200 ｜ Call Wall 210（+0.4%，弱）（OI 0.7k） ｜ Put Wall 190（-9.2%）（OI 0.4k）

📆 01-15 Forward Structure
存量OI: C 168.7k / P 181.7k，今日变化ΔOI: C +0.9k / P +2.4k，平值价格ATM: C $16.10 / P $15.80 ｜ ATM IV 73.8%，净 delta 敞口 -15k shares
Top ΔOI: P 200 +1,140 ｜ P 170 +340
仓位参考: Max Pain 170 ｜ Call Wall 200（-4.4%，弱）（OI 8.9k） ｜ Put Wall 200（-4.4%，弱）（OI 4.8k）
量化解读： 存量两侧均衡｜ATM IV 73.8%｜历史 Rank 33%（近端代理）｜IV/RV 0.72×（近似）｜净 delta 敞口 负 15,174 股

📅 事件差分（观察，非因果）: 12-24（1D）ATM IV 78.8% vs 12-31 64.7%（差 +14.2pp）——覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-23/BE_morning.json