# 期权晨报 2026-12-17（快照 10:20 ET）

📊 市场环境

SPY $712.07 ｜ QQQ $658.16
VIX 21.35 ↓10.2%（5D -18.6%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 30.5（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-11-23 15:59） —— 已自动降级 ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周四 12-17 08:30　【高】新屋开工　预测 1.254 ｜ 实际 1.191 ｜ 前值 1.282　✅ 今日已公布
- 周四 12-17 08:30　【高】建筑许可 Prel　预测 1.31 ｜ 实际 1.191 ｜ 前值 1.295　✅ 今日已公布

🔍 重点速览
🔴 **事件差分**: 12-18（1D）ATM IV 112.5% vs 12-24 93.8%（差 +18.8pp），覆盖 新屋开工、建筑许可 Prel
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 01-08 7P ΔOI +2（距现价 +0.0%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## NNE---YAHOO

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
NNE  昨收 6.48 → 今开 6.93（+6.9%） | 较昨收变动（含盘初走势） ｜ 今日高 7.05 ｜ 低 6.85

Options: P/C成交量 0.87 | OI比 0.49 | ATM IV 112.5% | Skew 27.4pp | Term 0.84 | ExpMove ±6.1%（近端） | Rank 63%
量化视角： IV 中性（Rank 63%）｜期限结构倒挂（Term 0.84，近月 IV 高于远月）｜保护溢价显著（Skew 27.4pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.49）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.87×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.49×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-18（1D）±6.1% ｜ 12-24（7D）±15.1% ｜ 12-31（14D）±15.9% ｜ 01-08（22D）±17.9%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) nan | GEX Change vs 上次快照 nan | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 待盘点 ｜ IV 有效性: VALID 142 / LOW 113 / INVALID 26
结构观察区: NO_CROSS
量化视角： 正 Gamma（nan万，无历史分位）｜GEX 变化（nan万）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 9（MaxPain，仅结算参考）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 8.0C — Vol 4 | 最新价 $0.20 | OI 224→502 (ΔOI +278张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增278张（+124.1% vs前日OI），值得跟踪（方向未知）
12-18 8.0P — Vol 7 | 最新价 $1.52 | OI 115→201 (ΔOI +86张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增86张（+74.8% vs前日OI），值得跟踪（方向未知）
12-18 7.0P — Vol 11 | 最新价 $0.70 | OI 5→57 (ΔOI +52张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增52张（+1040.0% vs前日OI），值得跟踪（方向未知）
01-08 8.5C — Vol 1 | 最新价 $0.20 | OI 0→45 (ΔOI +45张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: LOW | 完整度: HIGH
   ⇒ 净增45张（量数据缺失），以日内换手为主
12-31 7.5C — Vol 10 | 最新价 $0.18 | OI 0→26 (ΔOI +26张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: LOW | 完整度: HIGH
   ⇒ 净增26张（量数据缺失），以日内换手为主
量化视角： 5 个事件合计 ΔOI ≈ 487 张（Put 138 / Call 349），跨 4 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $0M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-18  C +25 / P +47 ｜ Activity MEDIUM △ ｜ 1D
12-24  C +0 / P -1 ｜ Activity LOW ｜ 7D
12-31  C +0 / P -2 ｜ Activity LOW ｜ 14D
01-08  C +0 / P +2 ｜ Activity MEDIUM △ ｜ 22D

📆 12-18 Forward Structure
存量OI: C 2.2k / P 1.1k，今日变化ΔOI: C +25 / P +47，平值价格ATM: C $0.18 / P $0.25 ｜ ATM IV 112.5%，净 delta 敞口 154 shares
Top ΔOI: P 7 +52
仓位参考: Max Pain 9
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 112.5%｜历史 Rank 63%（近端代理）｜IV/RV 1.29×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 154 股

12-24（Activity LOW）仓位参考: Max Pain 11

12-31（Activity LOW）仓位参考: Max Pain 9 ｜ Put Wall 6.5（-7.1%）（OI 77）

01-08（MEDIUM △）Top ΔOI: 7P +2
01-08（MEDIUM △）仓位参考: Max Pain 8 ｜ Put Wall 7（+0.0%，弱）（OI 7）

📅 事件差分（观察，非因果）: 12-18（1D）ATM IV 112.5% vs 12-24 93.8%（差 +18.8pp）——覆盖 新屋开工、建筑许可 Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-17/NNE_morning.json