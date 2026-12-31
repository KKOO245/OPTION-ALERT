# 期权晨报 2026-12-31（快照 10:20 ET）

📊 市场环境

SPY $725.20 ｜ QQQ $661.80
VIX 17.55 ↑4.3%（5D +11.9%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 41.7（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-12-31 01:04） —— 已自动降级 ｜ ΔOI 口径：跨源衔接（LOW，仅作参考，不进 Activity）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览: 今日无重点项（机械检查 highlight_v1）


## MP---YAHOO

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
MP  昨收 42.05 → 今开 42.71（+1.6%） | 较昨收变动（含盘初走势） ｜ 今日高 43.85 ｜ 低 41.90

Options: P/C成交量 0.45 | OI比 0.49 | ATM IV 61.7% | Skew -2.6pp | Term 1.11 | ExpMove ±8.8%（近端） | Rank 38%
量化视角： IV 中性（Rank 38%）｜期限结构正常（Term 1.11）｜Put 保护异常便宜（Skew -2.6pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.49）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.45×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.49×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 01-08（8D）±8.8% ｜ 01-15（15D）±12.5% ｜ 01-22（22D）±14.3% ｜ 01-29（29D）±16.8%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) nan | GEX Change vs 上次快照 nan | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 待盘点 ｜ IV 有效性: VALID 295 / LOW 101 / INVALID 20
结构观察区: NO_CROSS
Put Wall 40（弱结构｜现价高于该位 5.8%） | Call Wall 45（弱结构｜现价低于该位 5.9%）
最近结构参考: Put Wall 40（现价高于该位 5.8%）
量化视角： 正 Gamma（nan万，无历史分位）｜GEX 变化（nan万）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 40（Put Wall，弱结构） / 40（MaxPain，仅结算参考）；上方 45（Call Wall，弱结构）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-08 50.0C — Vol 239 | 最新价 $0.22 | OI 6100→8004 (ΔOI +1904张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1904张（+31.2% vs前日OI），连续性待观察（方向未知）
01-08 45.0C — Vol 424 | 最新价 $0.89 | OI 5520→6080 (ΔOI +560张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增560张（+10.1% vs前日OI），值得跟踪（方向未知）
01-15 50.0P — Vol 22 | 最新价 $8.47 | OI 7485→7768 (ΔOI +283张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: LOW | 完整度: HIGH
   ⇒ 净增283张（量数据缺失），以日内换手为主
01-15 65.0C — Vol 35 | 最新价 $0.04 | OI 5799→5994 (ΔOI +195张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: LOW | 完整度: HIGH
   ⇒ 净增195张（量数据缺失），以日内换手为主
01-08 39.0C — Vol 202 | 最新价 $3.80 | OI 201→375 (ΔOI +174张) | ΔOI/Volume 86.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增174张（+86.6% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 3,116 张（Put 283 / Call 2,833），跨 2 个期限｜有实质成本保护 1 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 22.7k / P 11.2k，今日成交量: C 2.3k / P 1.0k，平值价格ATM: C $0.59 / P $0.41 ｜ ATM IV 61.7%，预期波动 ±2.4%，Max Pain 40
Top ΔOI: C 43 -1,063 ｜ C 40 -884 ｜ C 42 -662

📆 Forward Expiration Structure

01-08  C +1.2k / P -1.0k ｜ Activity HIGH ｜ 8D
01-15  C -2.3k / P -4.4k ｜ Activity MEDIUM △ ｜ 15D
01-22  C -0.2k / P -0.1k ｜ Activity HIGH ｜ 22D
01-29  C -0.3k / P -0.1k ｜ Activity HIGH ｜ 29D
※ ΔOI 口径：跨源衔接（LOW，仅作参考，不进 Activity） —— 跨源衔接（CBOE → YFINANCE，隔 1 个交易日）：口径同源但含少量合约噪声，仅作参考

📆 01-08 Forward Structure
存量OI: C 18.9k / P 3.5k，今日变化ΔOI: C +1.2k / P -1.0k，平值价格ATM: C $2.05 / P $1.68 ｜ ATM IV 70.6%，净 delta 敞口 18k shares
Top ΔOI: C 46 -647 ｜ C 45 +560
仓位参考: Max Pain 38 ｜ Call Wall 45（+6.3%，弱）（OI 6.1k） ｜ Put Wall 42（-0.8%，弱）（OI 0.3k）
量化解读： 存量 Call 重｜ATM IV 70.6%｜历史 Rank 38%（近端代理）｜IV/RV 1.00×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 18,233 股

01-15（MEDIUM △）Top ΔOI: 47C -784
01-15（MEDIUM △）仓位参考: Max Pain 40 ｜ Call Wall 45（+6.3%，弱）（OI 11.1k） ｜ Put Wall 40（-5.5%，弱）（OI 9.9k）

📆 01-22 Forward Structure
存量OI: C 3.5k / P 0.9k，今日变化ΔOI: C -0.2k / P -0.1k，平值价格ATM: C $3.05 / P $3.01 ｜ ATM IV 68.3%，净 delta 敞口 -7k shares
Top ΔOI: C 45 -164 ｜ C 41 -37
仓位参考: Max Pain 38 ｜ Call Wall 39（-7.9%，弱）（OI 0.5k） ｜ Put Wall 39（-7.9%）（OI 0.1k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 68.3%｜历史 Rank 38%（近端代理）｜IV/RV 0.97×（近似）｜净 delta 敞口 负 6,667 股

📆 01-29 Forward Structure
存量OI: C 3.2k / P 1.2k，今日变化ΔOI: C -0.3k / P -0.1k，平值价格ATM: C $3.67 / P $3.42 ｜ ATM IV 68.3%，净 delta 敞口 -13k shares
Top ΔOI: C 42 -282
仓位参考: Max Pain 36 ｜ Call Wall 45（+6.3%，弱）（OI 0.4k） ｜ Put Wall 40（-5.5%，弱）（OI 0.1k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 68.3%｜历史 Rank 38%（近端代理）｜IV/RV 0.97×（近似）｜净 delta 敞口 负 12,848 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-31/MP_morning.json