# 期权晚报 2026-12-17（快照 16:40 ET）

📊 市场环境

SPY $719.14 ｜ QQQ $667.39
VIX 20.38 ↓14.3%（5D -22.3%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 32.0（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-11-23 15:59） —— 已自动降级 ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周四 12-17 08:30　【高】新屋开工　预测 1.254 ｜ 实际 1.191 ｜ 前值 1.282　✅ 今日已公布
- 周四 12-17 08:30　【高】建筑许可 Prel　预测 1.31 ｜ 实际 1.191 ｜ 前值 1.295　✅ 今日已公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-18 7P ΔOI +52（距现价 -0.6%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## NNE---YAHOO

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
NNE: 今开 6.93 → 收盘 7.04（+1.6%） ｜ 今日高 7.10 ｜ 低 6.82 ｜ 昨收 6.48 → 收盘 7.04（+8.6%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.59 | OI比 0.49 | ATM IV 96.1% | Skew 62.5pp | Term 0.92 | ExpMove ±4.3%（近端） | Rank 37%
量化视角： IV 中性（Rank 37%）｜期限结构正常（Term 0.92）｜保护溢价显著（Skew 62.5pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.49）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.59×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.49×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-18（1D）±4.3% ｜ 12-24（7D）±10.4% ｜ 12-31（14D）±15.8% ｜ 01-08（22D）±21.3%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) nan | GEX Change vs 上次快照 nan | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 待盘点 ｜ IV 有效性: VALID 138 / LOW 116 / INVALID 27
结构观察区: NO_CROSS
量化视角： 正 Gamma（nan万，无历史分位）｜GEX 变化（nan万）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 9（MaxPain，仅结算参考）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 8.0C — Vol 27 | 最新价 $0.36 | OI 224→502 (ΔOI +278张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增278张（+124.1% vs前日OI），值得跟踪（方向未知）
12-18 8.0P — Vol 37 | 最新价 $1.05 | OI 115→201 (ΔOI +86张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增86张（+74.8% vs前日OI），值得跟踪（方向未知）
12-18 7.0P — Vol 253 | 最新价 $0.15 | OI 5→57 (ΔOI +52张) | ΔOI/Volume 20.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增52张（+1040.0% vs前日OI），连续性待观察（方向未知）
01-08 8.5C — Vol 3 | 最新价 $0.20 | OI 0→45 (ΔOI +45张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: LOW | 完整度: HIGH
   ⇒ 净增45张（量数据缺失），以日内换手为主
12-31 7.5C — Vol 6 | 最新价 $0.25 | OI 0→26 (ΔOI +26张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: LOW | 完整度: HIGH
   ⇒ 净增26张（量数据缺失），以日内换手为主
量化视角： 5 个事件合计 ΔOI ≈ 487 张（Put 138 / Call 349），跨 4 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $0M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-18  C +25 / P +47 ｜ Activity LOW ｜ 1D
12-24  C +0 / P -1 ｜ Activity LOW ｜ 7D
12-31  C +0 / P -2 ｜ Activity LOW ｜ 14D
01-08  C +0 / P +2 ｜ Activity MEDIUM △ ｜ 22D

📆 12-18 Forward Structure
存量OI: C 2.2k / P 1.1k，今日变化ΔOI: C +25 / P +47，平值价格ATM: C $0.15 / P $0.15 ｜ ATM IV 96.1%，净 delta 敞口 954 shares
Top ΔOI: P 7 +52
仓位参考: Max Pain 9
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 96.1%｜历史 Rank 37%（近端代理）｜IV/RV 1.10×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 954 股

12-24（Activity LOW）仓位参考: Max Pain 11

12-31（Activity LOW）仓位参考: Max Pain 9 ｜ Put Wall 6.5（-7.7%）（OI 77）

01-08（MEDIUM △）Top ΔOI: 7P +2
01-08（MEDIUM △）仓位参考: Max Pain 8 ｜ Put Wall 7（-0.6%，弱）（OI 7）

📅 事件差分（观察，非因果）: 12-18（1D）ATM IV 96.1% vs 12-24 90.4%（差 +5.7pp）——覆盖 新屋开工、建筑许可 Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-17/NNE_evening.json