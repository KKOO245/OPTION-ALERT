# 期权晨报 2026-12-22（快照 10:20 ET）

📊 市场环境

SPY $728.78 ｜ QQQ $669.19
VIX 17.99 ↑5.8%（5D -29.2%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 44.1（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-22 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-23 08:30　【高】Personal Spending MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】PCE 物价 Price Index MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】Personal Income MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.7
- 周三 12-23 08:30　【高】GDP 增速 Rate QoQ Final　预测 4.3 ｜ 实际 待公布 ｜ 前值 2.2
- 周三 12-23 08:30　【高】耐用品订单 Orders MoM　预测 -0.6 ｜ 实际 待公布 ｜ 前值 0.2

🔍 重点速览
🟡 **近现价集中开仓**: 12-24 140P ΔOI +606（距现价 +1.0%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SOXX---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SOXX  昨收 147.52 → 今开 140.49（-4.8%） | 较昨收变动（含盘初走势） ｜ 今日高 140.67 ｜ 低 138.11

Options: P/C成交量 3.50 | OI比 0.98 | ATM IV 54.1% | Skew 6.3pp | Term 0.86 | ExpMove ±3.3%（近端） | Rank 83%
量化视角： IV 历史高位（Rank 83%，期权偏贵）｜期限结构倒挂（Term 0.86，近月 IV 高于远月）｜保护溢价显著（Skew 6.3pp，Put 明显贵于 Call）｜当日成交偏 Put（P/C量 3.50）——观察点，非方向信号
   ⇒ Put/Call Volume: 3.50×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 0.98×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-24（2D）±3.3% ｜ 12-31（9D）±6.0% ｜ 01-08（17D）±9.1% ｜ 01-15（24D）±12.3%
   ⇒ IV–VIX Spread: +36.2pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 50,960,252 | GEX Change vs 上次快照 -7,989,343 | Flip: Primary Flip: 129.44（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 490 / LOW 270 / INVALID 362
结构观察区: Primary Flip 129.44（全链重定价，覆盖 99%）
最近结构参考: Flip 129（现价高于该位 7.1%）
量化视角： 正 Gamma（5096万，无历史分位）｜正 Gamma 减弱（799万）｜现价位于 Flip 上方 7.07%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 131（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 129（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 140.0P — Vol 13,125 | 最新价 $3.74 | OI 19995→32150 (ΔOI +12155张) | ΔOI/Volume 92.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增12155张（+60.8% vs前日OI），连续性待观察（方向未知）
01-15 135.0P — Vol 2,545 | 最新价 $2.50 | OI 4595→6494 (ΔOI +1899张) | ΔOI/Volume 74.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1899张（+41.3% vs前日OI），连续性待观察（方向未知）
01-15 160.0C — Vol 9,258 | 最新价 $2.25 | OI 92964→94047 (ΔOI +1083张) | ΔOI/Volume 11.7% | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增1083张（+1.2% vs前日OI），值得跟踪（方向未知）
12-24 130.0P — Vol 1,296 | 最新价 $0.10 | OI 934→1985 (ΔOI +1051张) | ΔOI/Volume 81.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1051张（+112.5% vs前日OI），连续性待观察（方向未知）
12-31 125.0P — Vol 1,174 | 最新价 $0.25 | OI 3911→4938 (ΔOI +1027张) | ΔOI/Volume 87.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1027张（+26.3% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 17,215 张（Put 16,132 / Call 1,083），跨 3 个期限｜近端保护（2 档，距现价 ≤5%，权利金合计约 $5M，买/卖方向不可观测）｜多期限 Put 集中加仓呈尾部对冲特征（买/卖方向不可观测）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-24  C +1.2k / P +2.9k ｜ Activity HIGH ｜ 2D
12-31  C +0.8k / P +2.4k ｜ Activity HIGH ｜ 9D
01-08  C +71 / P +0.2k ｜ Activity MEDIUM △ ｜ 17D
01-15  C -0.6k / P +12.2k ｜ Activity MEDIUM △ ｜ 24D

📆 12-24 Forward Structure
存量OI: C 39.7k / P 39.1k，今日变化ΔOI: C +1.2k / P +2.9k，平值价格ATM: C $2.05 / P $2.49 ｜ ATM IV 54.1%，净 delta 敞口 -121k shares
Top ΔOI: P 130 +1,051 ｜ C 150 +746 ｜ P 140 +606
仓位参考: Max Pain 131 ｜ Call Wall 139（+0.3%）（OI 15.0k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 54.1%｜历史 Rank 83%（近端代理）｜IV/RV 0.74×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 120,542 股

📆 12-31 Forward Structure
存量OI: C 21.1k / P 20.1k，今日变化ΔOI: C +0.8k / P +2.4k，平值价格ATM: C $3.95 / P $4.30 ｜ ATM IV 46.6%，净 delta 敞口 -57k shares
Top ΔOI: P 125 +1,027 ｜ P 140 +853
仓位参考: Max Pain 140 ｜ Call Wall 140（+1.0%，弱）（OI 3.2k） ｜ Put Wall 135（-2.6%，弱）（OI 4.2k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 46.6%｜历史 Rank 83%（近端代理）｜IV/RV 0.64×（近似）｜净 delta 敞口 负 56,695 股

01-08（MEDIUM △）Top ΔOI: 150C +129 ｜ 139P +98
01-08（MEDIUM △）仓位参考: Max Pain 140 ｜ Call Wall 145（+4.6%，弱）（OI 0.3k）

01-15（MEDIUM △）Top ΔOI: 140P +12,155 ｜ 135P +1,899
01-15（MEDIUM △）仓位参考: Max Pain 142 ｜ Call Wall 141.67（+2.2%，弱）（OI 72.2k） ｜ Put Wall 140（+1.0%，弱）（OI 32.1k）

📅 事件差分（观察，非因果）: 12-24（2D）ATM IV 54.1% vs 12-31 46.6%（差 +7.6pp）——覆盖 Personal Spending MoM、PCE 物价 Price Index MoM、Personal Income MoM、GDP 增速 Rate QoQ Final、耐用品订单 Orders MoM
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime DOWN | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-22/SOXX_morning.json