# 期权晨报 2026-12-17（快照 10:20 ET）

📊 市场环境

SPY $716.39 ｜ QQQ $662.87
VIX 21.35 ↓10.2%（5D -18.6%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 31.6（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-17 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周四 12-17 08:30　【高】新屋开工　预测 1.254 ｜ 实际 1.191 ｜ 前值 1.282　✅ 今日已公布
- 周四 12-17 08:30　【高】建筑许可 Prel　预测 1.31 ｜ 实际 1.191 ｜ 前值 1.295　✅ 今日已公布

🔍 重点速览
🔴 **事件差分**: 12-18（1D）ATM IV 98.2% vs 12-24 81.7%（差 +16.6pp），覆盖 新屋开工、建筑许可 Prel
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-24 88C ΔOI +4,149（距现价 -4.6%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## COIN---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
COIN  昨收 86.57 → 今开 89.77（+3.7%） | 较昨收变动（含盘初走势） ｜ 今日高 92.50 ｜ 低 88.88

Options: P/C成交量 0.22 | OI比 0.38 | ATM IV 98.2% | Skew 1.2pp | Term 0.82 | ExpMove ±4.6%（近端） | Rank 85%
量化视角： IV 历史高位（Rank 85%，期权偏贵）｜期限结构倒挂（Term 0.82，近月 IV 高于远月）｜保护溢价薄（Skew 1.2pp）｜存量 Call 偏重（OI比 0.38）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.22×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.38×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-18（1D）±4.6% ｜ 12-24（7D）±9.7% ｜ 12-31（14D）±16.1% ｜ 01-08（22D）±15.6%
   ⇒ IV–VIX Spread: +76.9pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -8,495,837 | GEX Change vs 上次快照 4,392,259 | Flip: Primary Flip: 95.05（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 397 / LOW 234 / INVALID 429
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 95.05（全链重定价，覆盖 99%）
最近结构参考: Flip 95（现价低于该位 3.0%）
量化视角： 负 Gamma（850万，无历史分位）｜负 Gamma 缓解（+439万）｜现价位于 Flip 下方 2.97%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 100（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 95（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-24 88.0C — Vol 4,323 | 最新价 $3.70 | OI 7→4156 (ΔOI +4149张) | ΔOI/Volume 96.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4149张（+59271.4% vs前日OI），连续性待观察（方向未知）
12-24 92.0C — Vol 4,260 | 最新价 $2.07 | OI 29→4100 (ΔOI +4071张) | ΔOI/Volume 95.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4071张（+14037.9% vs前日OI），连续性待观察（方向未知）
12-24 80.0P — Vol 3,002 | 最新价 $1.77 | OI 977→2681 (ΔOI +1704张) | ΔOI/Volume 56.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1704张（+174.4% vs前日OI），连续性待观察（方向未知）
01-15 135.0C — Vol 1,563 | 最新价 $0.29 | OI 3020→4489 (ΔOI +1469张) | ΔOI/Volume 94.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1469张（+48.6% vs前日OI），连续性待观察（方向未知）
12-24 83.0P — Vol 1,132 | 最新价 $2.73 | OI 12→1137 (ΔOI +1125张) | ΔOI/Volume 99.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1125张（+9375.0% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 12,518 张（Put 2,829 / Call 9,689），跨 2 个期限｜有实质成本保护 2 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-18  C -12.9k / P -3.8k ｜ Activity MEDIUM △ ｜ 1D
12-24  C +10.6k / P +7.1k ｜ Activity HIGH ｜ 7D
12-31  C +1.3k / P +0.6k ｜ Activity HIGH ｜ 14D
01-08  C +0.6k / P +0.3k ｜ Activity MEDIUM △ ｜ 22D

📆 12-18 Forward Structure
存量OI: C 187.0k / P 71.5k，今日变化ΔOI: C -12.9k / P -3.8k，平值价格ATM: C $2.20 / P $2.06 ｜ ATM IV 98.2%，净 delta 敞口 619k shares
Top ΔOI: C 101 -5,037 ｜ P 110 -3,588
仓位参考: Max Pain 100 ｜ Call Wall 100（+8.4%，弱）（OI 4.8k） ｜ Put Wall 85（-7.8%，弱）（OI 4.6k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 98.2%｜历史 Rank 85%（近端代理）｜IV/RV 1.28×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 618,563 股

📆 12-24 Forward Structure
存量OI: C 23.9k / P 18.1k，今日变化ΔOI: C +10.6k / P +7.1k，平值价格ATM: C $4.40 / P $4.53 ｜ ATM IV 81.7%，净 delta 敞口 491k shares
Top ΔOI: C 88 +4,149 ｜ C 92 +4,071 ｜ P 80 +1,704
仓位参考: Max Pain 90 ｜ Call Wall 88（-4.6%，弱）（OI 4.2k） ｜ Put Wall 83（-10.0%，弱）（OI 1.1k）
量化解读： 存量 Call 重｜ATM IV 81.7%｜历史 Rank 85%（近端代理）｜IV/RV 1.07×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 490,784 股

📆 12-31 Forward Structure
存量OI: C 10.9k / P 9.7k，今日变化ΔOI: C +1.3k / P +0.6k，平值价格ATM: C $5.85 / P $9.02 ｜ ATM IV 83.5%，净 delta 敞口 40k shares
Top ΔOI: P 80 +407 ｜ C 90 +93
仓位参考: Max Pain 100 ｜ Call Wall 95（+3.0%，弱）（OI 0.6k） ｜ Put Wall 100（+8.4%，弱）（OI 1.1k）
量化解读： 存量两侧均衡｜ATM IV 83.5%｜历史 Rank 85%（近端代理）｜IV/RV 1.09×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 40,015 股

01-08（MEDIUM △）仓位参考: Max Pain 95 ｜ Call Wall 95（+3.0%）（OI 1.3k） ｜ Put Wall 90（-2.4%，弱）（OI 0.5k）

📅 事件差分（观察，非因果）: 12-18（1D）ATM IV 98.2% vs 12-24 81.7%（差 +16.6pp）——覆盖 新屋开工、建筑许可 Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 3 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-17/COIN_morning.json