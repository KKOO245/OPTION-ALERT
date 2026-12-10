# 期权晨报 2026-12-10（快照 10:20 ET）

📊 市场环境

SPY $702.34 ｜ QQQ $632.60
VIX 21.64 ↑4.4%（5D +17.2%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 24.1（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-12-10 01:04） —— 已自动降级 ｜ ΔOI 口径：跨源衔接（LOW，仅作参考，不进 Activity）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周四 12-10 08:30　【高】Core Inflation Rate MoM　预测 0.2 ｜ 实际 0.2 ｜ 前值 0.3　✅ 今日已公布
- 周四 12-10 08:30　【高】Core Inflation Rate YoY　预测 2.9 ｜ 实际 2.9 ｜ 前值 2.6　✅ 今日已公布
- 周四 12-10 08:30　【高】Inflation Rate MoM　预测 -0.1 ｜ 实际 -0.1 ｜ 前值 0.4　✅ 今日已公布
- 周四 12-10 08:30　【高】Inflation Rate YoY　预测 3.7 ｜ 实际 3.7 ｜ 前值 3.7　✅ 今日已公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-11 7P ΔOI -825（距现价 +1.1%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## USAR---YAHOO

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
USAR  昨收 7.07 → 今开 6.94（-1.8%） | 较昨收变动（含盘初走势） ｜ 今日高 7.13 ｜ 低 6.77

Options: P/C成交量 1.65 | OI比 0.18 | ATM IV 102.3% | Skew -9.8pp | Term 1.14 | ExpMove ±6.6%（近端） | Rank 31%
量化视角： IV 中性（Rank 31%）｜期限结构正常（Term 1.14）｜Put 保护异常便宜（Skew -9.8pp，Put IV < Call IV）｜⚠️ 重点观察：存量 Call 重（OI比 0.18）+ 当日成交偏 Put（P/C量 1.65）——结构背离，买/卖方向不可观测——观察点，非方向信号
   ⇒ Put/Call Volume: 1.65×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 0.18×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-11（1D）±6.6% ｜ 12-18（8D）±11.8% ｜ 12-24（14D）±13.3% ｜ 12-31（21D）±15.4%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 2,539,228 | GEX Change vs 上次快照 249,453 | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 219 / LOW 104 / INVALID 43
结构观察区: NO_CROSS
量化视角： 正 Gamma（254万，无历史分位）｜正 Gamma 增强（+25万）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 7（MaxPain，仅结算参考）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 10.0P — Vol 11 | 最新价 $2.42 | OI 9094→19613 (ΔOI +10519张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增10519张（+115.7% vs前日OI），连续性待观察（方向未知）
12-18 9.0P — Vol 10 | 最新价 $1.65 | OI 8076→14352 (ΔOI +6276张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6276张（+77.7% vs前日OI），连续性待观察（方向未知）
12-11 10.0C — Vol 220 | 最新价 $0.03 | OI 1354→1400 (ΔOI +46张) | ΔOI/Volume 20.9% | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增46张（+3.4% vs前日OI），值得跟踪（方向未知）
12-24 7.5C — Vol 45 | 最新价 $0.31 | OI 198→237 (ΔOI +39张) | ΔOI/Volume 86.7% | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增39张（+19.7% vs前日OI），值得跟踪（方向未知）
12-18 12.0P — Vol 1 | 最新价 $4.48 | OI 4136→4170 (ΔOI +34张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: LOW | 完整度: HIGH
   ⇒ 净增34张（量数据缺失），以日内换手为主
量化视角： 5 个事件合计 ΔOI ≈ 16,914 张（Put 16,829 / Call 85），跨 3 个期限｜有实质成本保护 3 档（权利金 >$1，买/卖方向不可观测）｜多期限 Put 集中加仓呈尾部对冲特征（买/卖方向不可观测）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-11  C +50 / P -3.3k ｜ Activity HIGH ｜ 1D
12-18  C -0.1k / P +14.2k ｜ Activity HIGH ｜ 8D
12-24  C +53 / P -0.1k ｜ Activity HIGH ｜ 14D
12-31  C -22 / P -0.5k ｜ Activity HIGH ｜ 21D
※ ΔOI 口径：跨源衔接（LOW，仅作参考，不进 Activity） —— 跨源衔接（CBOE → YFINANCE，隔 1 个交易日）：口径同源但含少量合约噪声，仅作参考

📆 12-11 Forward Structure
存量OI: C 20.1k / P 3.7k，今日变化ΔOI: C +50 / P -3.3k，平值价格ATM: C $0.24 / P $0.22 ｜ ATM IV 102.3%，净 delta 敞口 80k shares
Top ΔOI: P 7 -825 ｜ P 6 -588
仓位参考: Max Pain 7 ｜ Call Wall 7（+1.1%，弱）（OI 3.0k） ｜ Put Wall 7（+1.1%，弱）（OI 0.9k）
量化解读： 存量 Call 重｜ATM IV 102.3%｜历史 Rank 31%（近端代理）｜IV/RV 0.99×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 80,397 股

📆 12-18 Forward Structure
存量OI: C 98.6k / P 74.4k，今日变化ΔOI: C -0.1k / P +14.2k，平值价格ATM: C $0.51 / P $0.31 ｜ ATM IV 105.5%，净 delta 敞口 -1.6M shares
Top ΔOI: P 10 +10,519 ｜ P 9 +6,276
仓位参考: Max Pain 10 ｜ Call Wall 7（+1.1%，弱）（OI 2.4k） ｜ Put Wall 7（+1.1%，弱）（OI 4.3k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 105.5%｜历史 Rank 31%（近端代理）｜IV/RV 1.02×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 1,620,222 股

📆 12-24 Forward Structure
存量OI: C 4.8k / P 1.0k，今日变化ΔOI: C +53 / P -0.1k，平值价格ATM: C $0.52 / P $0.40 ｜ ATM IV 96.9%，净 delta 敞口 4k shares
Top ΔOI: C 7 +39 ｜ P 7 -34
仓位参考: Max Pain 7 ｜ Call Wall 6.5（-6.1%，弱）（OI 0.4k） ｜ Put Wall 7（+1.1%）（OI 0.2k）
量化解读： 存量 Call 重｜ATM IV 96.9%｜历史 Rank 31%（近端代理）｜IV/RV 0.94×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 3,853 股

📆 12-31 Forward Structure
存量OI: C 5.7k / P 1.1k，今日变化ΔOI: C -22 / P -0.5k，平值价格ATM: C $0.52 / P $0.55 ｜ ATM IV 95.1%，净 delta 敞口 23k shares
Top ΔOI: P 6 -138
仓位参考: Max Pain 7 ｜ Call Wall 7.5（+8.3%，弱）（OI 0.6k） ｜ Put Wall 6.5（-6.1%，弱）（OI 0.1k）
量化解读： 存量 Call 重｜ATM IV 95.1%｜历史 Rank 31%（近端代理）｜IV/RV 0.92×（近似）｜净 delta 敞口 正 23,419 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-10/USAR_morning.json