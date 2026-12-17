# 期权晨报 2026-12-17（快照 10:20 ET）

📊 市场环境

SPY $712.07 ｜ QQQ $658.17
VIX 21.35 ↓10.2%（5D -18.6%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 30.5（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-11-23 17:05） —— 已自动降级 ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周四 12-17 08:30　【高】新屋开工　预测 1.254 ｜ 实际 1.191 ｜ 前值 1.282　✅ 今日已公布
- 周四 12-17 08:30　【高】建筑许可 Prel　预测 1.31 ｜ 实际 1.191 ｜ 前值 1.295　✅ 今日已公布

🔍 重点速览
🟡 **事件差分**: 12-18 ATM IV 77.5% vs 12-24 67.1%（差 +10.4pp）
   ⇒ 覆盖事件的期限隐含波动相对相邻期限偏高（观察，非因果）


## MP---YAHOO

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
MP  昨收 32.52 → 今开 33.70（+3.6%） | 较昨收变动（含盘初走势） ｜ 今日高 34.23 ｜ 低 33.62

Options: P/C成交量 0.95 | OI比 0.38 | ATM IV 77.5% | Skew -23.0pp | Term 0.87 | ExpMove ±4.0%（近端） | Rank 68%
量化视角： IV 中性（Rank 68%）｜期限结构倒挂（Term 0.87，近月 IV 高于远月）｜Put 保护异常便宜（Skew -23.0pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.38）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.95×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.38×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-18（1D）±4.0% ｜ 12-24（7D）±10.2% ｜ 12-31（14D）±12.9% ｜ 01-08（22D）±12.7%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) nan | GEX Change vs 上次快照 nan | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 待盘点 ｜ IV 有效性: VALID 277 / LOW 92 / INVALID 22
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: NO_CROSS
量化视角： 正 Gamma（nan万，无历史分位）｜GEX 变化（nan万）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 40（MaxPain，仅结算参考）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 30.0P — Vol 365 | 最新价 $0.12 | OI 3462→3733 (ΔOI +271张) | ΔOI/Volume 74.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增271张（+7.8% vs前日OI），连续性待观察（方向未知）
12-18 35.5C — Vol 306 | 最新价 $0.13 | OI 401→531 (ΔOI +130张) | ΔOI/Volume 42.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增130张（+32.4% vs前日OI），连续性待观察（方向未知）
12-24 39.5C — Vol 32 | 最新价 $0.06 | OI 0→111 (ΔOI +111张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: LOW | 完整度: HIGH
   ⇒ 净增111张（量数据缺失），以日内换手为主
12-18 32.5P — Vol 210 | 最新价 $0.77 | OI 92→182 (ΔOI +90张) | ΔOI/Volume 42.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增90张（+97.8% vs前日OI），连续性待观察（方向未知）
12-18 38.0C — Vol 42 | 最新价 $0.03 | OI 1132→1194 (ΔOI +62张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增62张（+5.5% vs前日OI），值得跟踪（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 664 张（Put 361 / Call 303），跨 2 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-18  C +0.2k / P -0.9k ｜ Activity MEDIUM △ ｜ 1D
12-24  C +3 / P +11 ｜ Activity LOW ｜ 7D
12-31  C +0 / P +12 ｜ Activity LOW ｜ 14D
01-08  C +37 / P +0 ｜ Activity MEDIUM △ ｜ 22D

📆 12-18 Forward Structure
存量OI: C 78.4k / P 29.9k，今日变化ΔOI: C +0.2k / P -0.9k，平值价格ATM: C $0.71 / P $0.65 ｜ ATM IV 77.5%，净 delta 敞口 126k shares
Top ΔOI: P 50 -1,240 ｜ C 35 +130
仓位参考: Max Pain 40 ｜ Put Wall 35（+2.4%）（OI 6.9k）
量化解读： 存量 Call 重｜ATM IV 77.5%｜历史 Rank 68%（近端代理）｜IV/RV 1.37×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 125,725 股

12-24（Activity LOW）仓位参考: Max Pain 40 ｜ Put Wall 31（-9.3%）（OI 2.1k）

12-31（Activity LOW）仓位参考: Max Pain 40 ｜ Put Wall 35（+2.4%）（OI 0.1k）

01-08（MEDIUM △）仓位参考: Max Pain 40 ｜ Put Wall 35（+2.4%，弱）（OI 85）

📅 事件差分（观察，非因果）: 12-18（1D）ATM IV 77.5% vs 12-24 67.1%（差 +10.4pp）——覆盖 新屋开工、建筑许可 Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-17/MP_morning.json