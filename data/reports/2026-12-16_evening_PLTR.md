# 期权晚报 2026-12-16（快照 16:40 ET）

📊 市场环境

SPY $696.15 ｜ QQQ $638.94
VIX 23.77 ↓6.4%（5D +14.7%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 22.6（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-16 21:40） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-16 08:30　【高】零售销售 MoM　预测 0 ｜ 实际 0 ｜ 前值 0.3　✅ 今日已公布
- 周四 12-17 08:30　【高】新屋开工　预测 1.254 ｜ 实际 待公布 ｜ 前值 1.309
- 周四 12-17 08:30　【高】建筑许可 Prel　预测 1.31 ｜ 实际 待公布 ｜ 前值 1.295

🔍 重点速览
🟡 **事件差分**: 12-18 ATM IV 70.9% vs 12-24 57.6%（差 +13.3pp）
   ⇒ 覆盖事件的期限隐含波动相对相邻期限偏高（观察，非因果）
🟡 **近现价集中开仓**: 12-18 175C ΔOI -1,776（距现价 -4.4%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## PLTR---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
PLTR: 今开 179.81 → 收盘 182.96（+1.8%） ｜ 今日高 184.04 ｜ 低 177.23 ｜ 昨收 177.96 → 收盘 182.96（+2.8%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.71 | OI比 0.93 | ATM IV 70.9% | Skew 7.8pp | Term 0.75 | ExpMove ±4.2%（近端） | Rank 78%
量化视角： IV 历史高位（Rank 78%，期权偏贵）｜期限结构倒挂（Term 0.75，近月 IV 高于远月）｜保护溢价显著（Skew 7.8pp，Put 明显贵于 Call）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.71×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.93×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-18（2D）±4.2% ｜ 12-24（8D）±6.8% ｜ 12-31（15D）±8.8% ｜ 01-08（23D）±10.6%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 74,520,710 | GEX Change vs 上次快照 22,017,339 | Flip: Primary Flip: 167.34（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 439 / LOW 139 / INVALID 150
结构观察区: Primary Flip 167.34（全链重定价，覆盖 99%）
Call Wall 200（弱结构｜现价低于该位 8.5%）
最近结构参考: Call Wall 200（现价低于该位 8.5%）
量化视角： 正 Gamma（7452万，无历史分位）｜正 Gamma 增强（+2202万）｜现价位于 Flip 上方 9.34%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 145（MaxPain，仅结算参考）；上方 200（Call Wall，弱结构）。
• Gamma 区域：切换参考 167（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 197.5C — Vol 1,965 | 最新价 $0.21 | OI 1726→9043 (ΔOI +7317张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7317张（+423.9% vs前日OI），连续性待观察（方向未知）
12-18 200.0C — Vol 3,759 | 最新价 $0.15 | OI 13780→17855 (ΔOI +4075张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4075张（+29.6% vs前日OI），连续性待观察（方向未知）
12-24 180.0C — Vol 740 | 最新价 $5.60 | OI 990→4816 (ΔOI +3826张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3826张（+386.5% vs前日OI），连续性待观察（方向未知）
12-24 190.0C — Vol 2,237 | 最新价 $2.10 | OI 1672→4651 (ΔOI +2979张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2979张（+178.2% vs前日OI），连续性待观察（方向未知）
12-24 187.5C — Vol 331 | 最新价 $2.81 | OI 305→2538 (ΔOI +2233张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2233张（+732.1% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 20,430 张（Put 0 / Call 20,430），跨 2 个期限——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-18  C +3.5k / P +1.6k ｜ Activity MEDIUM △ ｜ 2D
12-24  C +3.9k / P +0.9k ｜ Activity HIGH ｜ 8D
12-31  C +0.9k / P +0.3k ｜ Activity HIGH ｜ 15D
01-08  C +0.5k / P +0.2k ｜ Activity HIGH ｜ 23D

📆 12-18 Forward Structure
存量OI: C 322.1k / P 299.2k，今日变化ΔOI: C +3.5k / P +1.6k，平值价格ATM: C $4.05 / P $3.60 ｜ ATM IV 70.9%，净 delta 敞口 -75k shares
Top ΔOI: C 175 -1,776 ｜ C 190 +1,549 ｜ C 185 +1,461
仓位参考: Max Pain 145 ｜ Call Wall 190（+3.8%，弱）（OI 18.8k） ｜ Put Wall 170（-7.1%，弱）（OI 7.9k）
量化解读： 存量两侧均衡｜ATM IV 70.9%｜历史 Rank 78%（近端代理）｜IV/RV 1.72×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 74,660 股

📆 12-24 Forward Structure
存量OI: C 32.4k / P 17.4k，今日变化ΔOI: C +3.9k / P +0.9k，平值价格ATM: C $6.81 / P $5.70 ｜ ATM IV 57.6%，净 delta 敞口 78k shares
Top ΔOI: C 190 +1,740 ｜ C 195 +725 ｜ C 200 +533
仓位参考: Max Pain 172 ｜ Call Wall 190（+3.8%，弱）（OI 6.4k） ｜ Put Wall 170（-7.1%，弱）（OI 1.4k）
量化解读： 存量 Call 重｜ATM IV 57.6%｜历史 Rank 78%（近端代理）｜IV/RV 1.39×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 78,121 股

📆 12-31 Forward Structure
存量OI: C 17.9k / P 11.6k，今日变化ΔOI: C +0.9k / P +0.3k，平值价格ATM: C $8.62 / P $7.45 ｜ ATM IV 53.8%，净 delta 敞口 15k shares
Top ΔOI: C 190 +206 ｜ C 200 +124
仓位参考: Max Pain 175 ｜ Call Wall 200（+9.3%，弱）（OI 2.6k） ｜ Put Wall 170（-7.1%，弱）（OI 1.4k）
量化解读： 存量 Call 重｜ATM IV 53.8%｜历史 Rank 78%（近端代理）｜IV/RV 1.30×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 15,491 股

📆 01-08 Forward Structure
存量OI: C 10.6k / P 4.2k，今日变化ΔOI: C +0.5k / P +0.2k，平值价格ATM: C $9.00 / P $10.30 ｜ ATM IV 53.3%，净 delta 敞口 10k shares
Top ΔOI: C 200 +84
仓位参考: Max Pain 175 ｜ Call Wall 180（-1.6%）（OI 2.5k） ｜ Put Wall 180（-1.6%，弱）（OI 0.4k）
量化解读： 存量 Call 重｜ATM IV 53.3%｜历史 Rank 78%（近端代理）｜IV/RV 1.29×（近似）｜净 delta 敞口 正 10,459 股

📅 事件差分（观察，非因果）: 12-18（2D）ATM IV 70.9% vs 12-24 57.6%（差 +13.3pp）——覆盖 零售销售 MoM、新屋开工、建筑许可 Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-16/PLTR_evening.json