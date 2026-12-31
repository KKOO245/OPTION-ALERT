# 期权晨报 2026-12-31（快照 10:20 ET）

📊 市场环境

SPY $725.20 ｜ QQQ $661.67
VIX 17.55 ↑4.3%（5D +11.9%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 41.7（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-11-23 15:59） —— 已自动降级 ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览: 今日无重点项（机械检查 highlight_v1）


## NNE---YAHOO

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
NNE  昨收 7.53 → 今开 7.39（-1.9%） | 较昨收变动（含盘初走势） ｜ 今日高 7.74 ｜ 低 7.31

Options: P/C成交量 0.63 | OI比 0.30 | ATM IV 103.1% | Skew 44.8pp | Term 0.81 | ExpMove ±13.5%（近端） | Rank 48%
量化视角： IV 中性（Rank 48%）｜期限结构倒挂（Term 0.81，近月 IV 高于远月）｜保护溢价显著（Skew 44.8pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.30）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.63×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.30×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 01-08（8D）±13.5% ｜ 01-15（15D）±15.9% ｜ 01-22（22D）±21.9%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) nan | GEX Change vs 上次快照 nan | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 待盘点 ｜ IV 有效性: VALID 118 / LOW 96 / INVALID 31
结构观察区: NO_CROSS
量化视角： 正 Gamma（nan万，无历史分位）｜GEX 变化（nan万）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 8（MaxPain，仅结算参考）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 7.5P — Vol 50 | 最新价 $0.50 | OI 35→85 (ΔOI +50张) | ΔOI/Volume 100.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增50张（+142.9% vs前日OI），连续性待观察（方向未知）
01-29 8.5C — Vol 1 | 最新价 $0.45 | OI 26→57 (ΔOI +31张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增31张（+119.2% vs前日OI），值得跟踪（方向未知）
01-15 8.0P — Vol 16 | 最新价 $0.89 | OI 133→158 (ΔOI +25张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: LOW | 完整度: HIGH
   ⇒ 净增25张（量数据缺失），以日内换手为主
01-22 8.5C — Vol 23 | 最新价 $0.49 | OI 54→78 (ΔOI +24张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增24张（+44.4% vs前日OI），值得跟踪（方向未知）
01-08 8.5P — Vol 13 | 最新价 $1.02 | OI 6→17 (ΔOI +11张) | ΔOI/Volume 84.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增11张（+183.3% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 141 张（Put 86 / Call 55），跨 4 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $0M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 1.6k / P 0.5k，今日成交量: C 0.3k / P 0.2k，平值价格ATM: C $0.12 / P $0.20 ｜ ATM IV 103.1%，预期波动 ±4.4%，Max Pain 8
Top ΔOI: P 8 -13 ｜ P 9 +3 ｜ C 3 +2

📆 Forward Expiration Structure

01-08  C +0 / P +12 ｜ Activity LOW ｜ 8D
01-15  C -2 / P +35 ｜ Activity LOW ｜ 15D
01-22  C +24 / P +4 ｜ Activity MEDIUM △ ｜ 22D
01-29  C +34 / P +0 ｜ Activity MEDIUM △ ｜ 29D

📆 01-08 Forward Structure
存量OI: C 0.9k / P 0.1k，今日变化ΔOI: C +0 / P +12，平值价格ATM: C $0.55 / P $0.44 ｜ ATM IV 82.8%，净 delta 敞口 -846 shares
仓位参考: Max Pain 7 ｜ Call Wall 7（-4.6%，弱）（OI 0.3k） ｜ Put Wall 7.5（+2.2%，弱）（OI 15）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 82.8%｜历史 Rank 48%（近端代理）｜IV/RV 0.88×（近似）｜净 delta 敞口 负 846 股

01-15（Activity LOW）仓位参考: Max Pain 12

01-22（MEDIUM △）Top ΔOI: 7P +2
01-22（MEDIUM △）仓位参考: Max Pain 8 ｜ Call Wall 8（+9.1%，弱）（OI 36） ｜ Put Wall 8（+9.1%）（OI 95）

01-29（MEDIUM △）仓位参考: Max Pain 8 ｜ Put Wall 7（-4.6%）（OI 53）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-31/NNE_morning.json