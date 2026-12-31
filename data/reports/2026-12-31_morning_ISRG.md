# 期权晨报 2026-12-31（快照 10:20 ET）

📊 市场环境

SPY $725.20 ｜ QQQ $661.67
VIX 17.55 ↑4.3%（5D +11.9%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 41.7（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-11-23 15:15） —— 已自动降级 ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 01-15 422P ΔOI +14（距现价 -1.6%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## ISRG---YAHOO

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
ISRG  昨收 429.76 → 今开 429.95（+0.0%） | 较昨收变动（含盘初走势） ｜ 今日高 430.90 ｜ 低 426.43

Options: P/C成交量 0.95 | OI比 0.92 | ATM IV 32.8% | Skew 3.3pp | Term 1.46 | ExpMove ±3.5%（近端） | Rank 20%
量化视角： IV 历史低位（Rank 20%，期权偏便宜）｜期限结构正常偏陡（Term 1.46）｜保护溢价中性（Skew 3.3pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.95×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.92×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量接近均衡
   ExpMove 期限化（expmove_v1）: 01-08（8D）±3.5% ｜ 01-15（15D）±6.5% ｜ 01-22（22D）±10.1% ｜ 01-29（29D）±10.1%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) nan | GEX Change vs 上次快照 nan | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 待盘点 ｜ IV 有效性: VALID 293 / LOW 147 / INVALID 30
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: NO_CROSS
量化视角： 正 Gamma（nan万，无历史分位）｜GEX 变化（nan万）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 425（MaxPain，仅结算参考）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-22 410.0C — Vol 139 | 最新价 $33.03 | OI 26→163 (ΔOI +137张) | ΔOI/Volume 98.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增137张（+526.9% vs前日OI），连续性待观察（方向未知）
01-08 385.0P — Vol 80 | 最新价 $0.12 | OI 16→60 (ΔOI +44张) | ΔOI/Volume 55.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增44张（+275.0% vs前日OI），连续性待观察（方向未知）
01-22 385.0P — Vol 5 | 最新价 $5.80 | OI 116→140 (ΔOI +24张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增24张（+20.7% vs前日OI），值得跟踪（方向未知）
12-31 370.0C — Vol 28 | 最新价 $57.42 | OI 1→18 (ΔOI +17张) | ΔOI/Volume 60.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增17张（+1700.0% vs前日OI），连续性待观察（方向未知）
01-29 425.0P — Vol 32 | 最新价 $17.75 | OI 155→171 (ΔOI +16张) | ΔOI/Volume 50.0% | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增16张（+10.3% vs前日OI），值得跟踪（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 238 张（Put 84 / Call 154），跨 4 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $0M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 1.5k / P 1.4k，今日成交量: C 0.4k / P 0.4k，平值价格ATM: C $1.27 / P $2.90 ｜ ATM IV 32.8%，预期波动 ±1.0%，Max Pain 425
Top ΔOI: C 370 +17 ｜ C 425 -5 ｜ P 425 -1

📆 Forward Expiration Structure

01-08  C -6 / P +50 ｜ Activity MEDIUM △ ｜ 8D
01-15  C +10 / P +18 ｜ Activity LOW ｜ 15D
01-22  C +0.1k / P +28 ｜ Activity HIGH ｜ 22D
01-29  C +5 / P +29 ｜ Activity LOW ｜ 29D

📆 01-08 Forward Structure
存量OI: C 1.0k / P 0.5k，今日变化ΔOI: C -6 / P +50，平值价格ATM: C $7.00 / P $7.80 ｜ ATM IV 38.3%，净 delta 敞口 -655 shares
Top ΔOI: C 430 -7 ｜ P 400 +3
仓位参考: Max Pain 420 ｜ Call Wall 445（+3.7%，弱）（OI 0.1k） ｜ Put Wall 410（-4.5%，弱）（OI 60）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 38.3%｜历史 Rank 20%（近端代理）｜IV/RV 1.47×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 655 股

01-15（Activity LOW）仓位参考: Max Pain 430 ｜ Call Wall 430（+0.2%，弱）（OI 0.7k） ｜ Put Wall 395（-8.0%，弱）（OI 2.0k）

📆 01-22 Forward Structure
存量OI: C 2.1k / P 4.5k，今日变化ΔOI: C +0.1k / P +28，平值价格ATM: C $21.30 / P $21.83 ｜ ATM IV 50.4%，净 delta 敞口 9k shares
Top ΔOI: C 410 +137
仓位参考: Max Pain 440 ｜ Call Wall 440（+2.5%，弱）（OI 0.2k） ｜ Put Wall 440（+2.5%，弱）（OI 0.5k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 50.4%｜历史 Rank 20%（近端代理）｜IV/RV 1.93×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 8,754 股

01-29（Activity LOW）仓位参考: Max Pain 450 ｜ Call Wall 430（+0.2%，弱）（OI 0.1k） ｜ Put Wall 445（+3.7%，弱）（OI 0.4k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-31/ISRG_morning.json