# 期权晨报 2026-12-23（快照 10:21 ET）

📊 市场环境

SPY $735.38 ｜ QQQ $677.26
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
🟡 **事件差分**: 12-24 ATM IV 94.2% vs 12-31 80.7%（差 +13.4pp）
   ⇒ 覆盖事件的期限隐含波动相对相邻期限偏高（观察，非因果）
🟡 **近现价集中开仓**: 12-24 92P ΔOI +983（距现价 -1.1%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## NBIS---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
NBIS  昨收 93.03 → 今开 91.80（-1.3%） | 较昨收变动（含盘初走势） ｜ 今日高 94.43 ｜ 低 90.71

Options: P/C成交量 0.37 | OI比 0.63 | ATM IV 94.2% | Skew -4.4pp | Term 0.95 | ExpMove ±4.0%（近端） | Rank 30%
量化视角： IV 中性（Rank 30%）｜期限结构正常（Term 0.95）｜Put 保护异常便宜（Skew -4.4pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.63）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.37×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.63×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-24（1D）±4.0% ｜ 12-31（8D）±9.9% ｜ 01-08（16D）±15.5% ｜ 01-15（23D）±18.9%
   ⇒ IV–VIX Spread: +77.4pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -580,101 | GEX Change vs 上次快照 3,827,993 | Flip: Primary Flip: 93.37（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 471 / LOW 131 / INVALID 194
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 93.37（全链重定价，覆盖 99%）
最近结构参考: Flip 93（现价低于该位 0.4%）
量化视角： 负 Gamma（58万，无历史分位）｜负 Gamma 缓解（+383万）｜现价位于 Flip 下方 0.37%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 100（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 93（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 105.0C — Vol 4,798 | 最新价 $1.40 | OI 2400→5817 (ΔOI +3417张) | ΔOI/Volume 71.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3417张（+142.4% vs前日OI），连续性待观察（方向未知）
12-24 100.0C — Vol 6,047 | 最新价 $0.58 | OI 2608→4015 (ΔOI +1407张) | ΔOI/Volume 23.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1407张（+54.0% vs前日OI），连续性待观察（方向未知）
12-31 95.0C — Vol 1,943 | 最新价 $4.00 | OI 621→2010 (ΔOI +1389张) | ΔOI/Volume 71.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1389张（+223.7% vs前日OI），连续性待观察（方向未知）
12-24 92.0P — Vol 3,211 | 最新价 $2.04 | OI 443→1426 (ΔOI +983张) | ΔOI/Volume 30.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增983张（+221.9% vs前日OI），连续性待观察（方向未知）
12-24 90.0P — Vol 2,203 | 最新价 $1.29 | OI 1661→2562 (ΔOI +901张) | ΔOI/Volume 40.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增901张（+54.2% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 8,097 张（Put 1,884 / Call 6,213），跨 2 个期限｜近端保护（2 档，距现价 ≤5%，权利金合计约 $0M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +4.1k / P +2.7k ｜ Activity HIGH ｜ 1D
12-31  C +8.1k / P +2.3k ｜ Activity HIGH ｜ 8D
01-08  C +0.6k / P +0.9k ｜ Activity MEDIUM △ ｜ 16D
01-15  C +2.5k / P -1.6k ｜ Activity MEDIUM △ ｜ 23D

📆 12-24 Forward Structure
存量OI: C 49.9k / P 31.4k，今日变化ΔOI: C +4.1k / P +2.7k，平值价格ATM: C $2.00 / P $1.77 ｜ ATM IV 94.2%，净 delta 敞口 173k shares
Top ΔOI: P 100 -1,529 ｜ C 100 +1,407 ｜ P 92 +983
仓位参考: Max Pain 100 ｜ Call Wall 100（+7.5%，弱）（OI 4.0k） ｜ Put Wall 100（+7.5%）（OI 5.8k）
量化解读： 存量 Call 重｜ATM IV 94.2%｜历史 Rank 30%（近端代理）｜IV/RV 0.79×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 172,980 股

📆 12-31 Forward Structure
存量OI: C 37.6k / P 22.9k，今日变化ΔOI: C +8.1k / P +2.3k，平值价格ATM: C $5.03 / P $4.15 ｜ ATM IV 80.7%，净 delta 敞口 194k shares
Top ΔOI: C 105 +3,417 ｜ C 95 +1,389 ｜ C 100 +767
仓位参考: Max Pain 95 ｜ Call Wall 100（+7.5%，弱）（OI 5.2k） ｜ Put Wall 95（+2.1%，弱）（OI 2.2k）
量化解读： 存量 Call 重｜ATM IV 80.7%｜历史 Rank 30%（近端代理）｜IV/RV 0.68×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 193,544 股

01-08（MEDIUM △）Top ΔOI: 80P +582
01-08（MEDIUM △）仓位参考: Max Pain 96 ｜ Put Wall 90（-3.3%，弱）（OI 1.1k）

01-15（MEDIUM △）Top ΔOI: 170P -1,197 ｜ 175P -950
01-15（MEDIUM △）仓位参考: Max Pain 100 ｜ Call Wall 100（+7.5%，弱）（OI 10.3k） ｜ Put Wall 100（+7.5%，弱）（OI 9.8k）

📅 事件差分（观察，非因果）: 12-24（1D）ATM IV 94.2% vs 12-31 80.7%（差 +13.4pp）——覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 3 ｜ ? 1（? put_buy_confirmation）
验证状态: N=126 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=126）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-23/NBIS_morning.json