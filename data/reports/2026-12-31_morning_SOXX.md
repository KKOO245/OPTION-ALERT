# 期权晨报 2026-12-31（快照 10:20 ET）

📊 市场环境

SPY $725.20 ｜ QQQ $661.98
VIX 17.55 ↑4.3%（5D +11.9%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 41.7（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-12-24 01:04） —— 已自动降级 ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览: 今日无重点项（机械检查 highlight_v1）


## SOXX---YAHOO

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SOXX  昨收 137.82 → 今开 136.91（-0.7%） | 较昨收变动（含盘初走势） ｜ 今日高 137.82 ｜ 低 135.85

Options: P/C成交量 0.52 | OI比 0.90 | ATM IV 31.1% | Skew 0.4pp | Term 1.51 | ExpMove ±5.2%（近端） | Rank 36%
量化视角： IV 中性（Rank 36%）｜期限结构正常偏陡（Term 1.51）｜保护溢价薄（Skew 0.4pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.52×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.90×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 01-08（8D）±5.2% ｜ 01-15（15D）±7.0% ｜ 01-22（22D）±18.7%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) nan | GEX Change vs 上次快照 nan | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 待盘点 ｜ IV 有效性: VALID 457 / LOW 412 / INVALID 155
结构观察区: NO_CROSS
Put Wall 140（弱结构｜现价低于该位 2.3%）
最近结构参考: Put Wall 140（现价低于该位 2.3%）
量化视角： 正 Gamma（nan万，无历史分位）｜GEX 变化（nan万）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 140（Put Wall，弱结构） / 140（MaxPain，仅结算参考）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-22 110.0P — Vol 222 | 最新价 $0.55 | OI 103→315 (ΔOI +212张) | ΔOI/Volume 95.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增212张（+205.8% vs前日OI），连续性待观察（方向未知）
12-31 140.0P — Vol 262 | 最新价 $2.33 | OI 1283→1454 (ΔOI +171张) | ΔOI/Volume 65.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增171张（+13.3% vs前日OI），连续性待观察（方向未知）
01-08 135.0P — Vol 563 | 最新价 $2.45 | OI 350→515 (ΔOI +165张) | ΔOI/Volume 29.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增165张（+47.1% vs前日OI），连续性待观察（方向未知）
01-08 124.0P — Vol 208 | 最新价 $0.45 | OI 221→381 (ΔOI +160张) | ΔOI/Volume 76.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增160张（+72.4% vs前日OI），连续性待观察（方向未知）
12-31 141.0C — Vol 200 | 最新价 $0.38 | OI 883→928 (ΔOI +45张) | ΔOI/Volume 22.5% | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增45张（+5.1% vs前日OI），值得跟踪（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 753 张（Put 708 / Call 45），跨 3 个期限｜近端保护（2 档，距现价 ≤5%，权利金合计约 $0M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 22.8k / P 20.5k，今日成交量: C 1.7k / P 0.9k，平值价格ATM: C $0.62 / P $0.98 ｜ ATM IV 31.1%，预期波动 ±1.2%，Max Pain 140
Top ΔOI: P 135 -281 ｜ P 144 -220 ｜ P 140 +171

📆 Forward Expiration Structure

01-08  C +3 / P +0.3k ｜ Activity MEDIUM △ ｜ 8D
01-15  C +9 / P -2.2k ｜ Activity HIGH ｜ 15D
01-22  C +48 / P +0.3k ｜ Activity MEDIUM △ ｜ 22D
01-29  C +37 / P +28 ｜ Activity LOW ｜ 29D

📆 01-08 Forward Structure
存量OI: C 6.9k / P 21.9k，今日变化ΔOI: C +3 / P +0.3k，平值价格ATM: C $3.50 / P $3.66 ｜ ATM IV 43.7%，净 delta 敞口 -8k shares
Top ΔOI: P 135 +165 ｜ P 124 +160
仓位参考: Max Pain 140 ｜ Call Wall 143（+4.6%，弱）（OI 0.5k） ｜ Put Wall 140（+2.4%，弱）（OI 2.1k）
量化解读： 存量 Put 重｜ATM IV 43.7%｜历史 Rank 36%（近端代理）｜IV/RV 0.66×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 8,087 股

📆 01-15 Forward Structure
存量OI: C 595.1k / P 398.5k，今日变化ΔOI: C +9 / P -2.2k，平值价格ATM: C $5.20 / P $4.40 ｜ ATM IV 46.5%，净 delta 敞口 189k shares
Top ΔOI: P 171 -2,161 ｜ C 142 +21
仓位参考: Max Pain 150 ｜ Call Wall 141.67（+3.6%，弱）（OI 72.2k） ｜ Put Wall 140（+2.4%，弱）（OI 32.3k）
量化解读： 存量 Call 重｜ATM IV 46.5%｜历史 Rank 36%（近端代理）｜IV/RV 0.70×（近似）｜净 delta 敞口 正 189,474 股

01-22（MEDIUM △）Top ΔOI: 138C +37
01-22（MEDIUM △）仓位参考: Max Pain 138 ｜ Call Wall 140（+2.4%，弱）（OI 0.5k）

01-29（Activity LOW）仓位参考: Max Pain 141 ｜ Call Wall 141（+3.1%，弱）（OI 0.3k） ｜ Put Wall 140（+2.4%，弱）（OI 0.3k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-31/SOXX_morning.json