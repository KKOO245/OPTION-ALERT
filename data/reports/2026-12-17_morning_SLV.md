# 期权晨报 2026-12-17（快照 10:20 ET）

📊 市场环境

SPY $712.07 ｜ QQQ $658.38
VIX 21.35 ↓10.2%（5D -18.6%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 30.5（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-17 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周四 12-17 08:30　【高】新屋开工　预测 1.254 ｜ 实际 1.191 ｜ 前值 1.282　✅ 今日已公布
- 周四 12-17 08:30　【高】建筑许可 Prel　预测 1.31 ｜ 实际 1.191 ｜ 前值 1.295　✅ 今日已公布

🔍 重点速览
🔴 **事件差分**: 12-18（1D）ATM IV 91.2% vs 12-21 42.8%（差 +48.4pp），覆盖 新屋开工、建筑许可 Prel
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-21 40C ΔOI +1,503（距现价 +2.6%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SLV---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SLV  昨收 38.25 → 今开 38.96（+1.9%） | 较昨收变动（含盘初走势） ｜ 今日高 39.21 ｜ 低 38.92

Options: P/C成交量 0.88 | OI比 0.38 | ATM IV 73.6% | Skew 4.0pp | Term 0.66 | ExpMove ±0.0%（近端） | Rank 95%
量化视角： IV 历史高位（Rank 95%，期权偏贵）｜期限结构倒挂（Term 0.66，近月 IV 高于远月）｜保护溢价中性（Skew 4.0pp）｜存量 Call 偏重（OI比 0.38）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.88×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.38×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-18（1D）±0.0% ｜ 12-21（4D）±3.8% ｜ 12-23（6D）±4.8% ｜ 12-24（7D）±0.0%
   ⇒ IV–VIX Spread: +52.2pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 67,233,975 | GEX Change vs 上次快照 38,808,473 | Flip: Primary Flip: 37.38（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 94%（带内） ｜ IV 有效性: VALID 794 / LOW 283 / INVALID 777
结构观察区: Primary Flip 37.38（全链重定价，覆盖 94%）
最近结构参考: Flip 37（现价高于该位 4.3%）
量化视角： 正 Gamma（6723万，无历史分位）｜正 Gamma 增强（+3881万）｜现价位于 Flip 上方 4.33%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 42（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 37（全链重定价，覆盖 94%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 43.0C — Vol 5,347 | 最新价 $0.70 | OI 21764→26357 (ΔOI +4593张) | ΔOI/Volume 85.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4593张（+21.1% vs前日OI），连续性待观察（方向未知）
12-31 44.5C — Vol 3,202 | 最新价 $0.14 | OI 5879→8240 (ΔOI +2361张) | ΔOI/Volume 73.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2361张（+40.2% vs前日OI），连续性待观察（方向未知）
12-21 40.0C — Vol 1,903 | 最新价 $0.27 | OI 1211→2714 (ΔOI +1503张) | ΔOI/Volume 79.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1503张（+124.1% vs前日OI），连续性待观察（方向未知）
12-24 44.0C — Vol 33 | 最新价 $0.05 | OI 6333→7821 (ΔOI +1488张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1488张（+23.5% vs前日OI），连续性待观察（方向未知）
12-24 43.5C — Vol 184 | 最新价 $0.07 | OI 401→1886 (ΔOI +1485张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1485张（+370.3% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 11,430 张（Put 0 / Call 11,430），跨 4 个期限——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-18  C +5.1k / P -1.4k ｜ Activity HIGH ｜ 1D
12-21  C +2.0k / P +0.6k ｜ Activity HIGH ｜ 4D
12-23  C +0.7k / P +0.9k ｜ Activity HIGH ｜ 6D
12-24  C +6.6k / P -0.1k ｜ Activity MEDIUM △ ｜ 7D

📆 12-18 Forward Structure
存量OI: C 593.9k / P 227.5k，今日变化ΔOI: C +5.1k / P -1.4k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 91.2%，净 delta 敞口 244k shares
Top ΔOI: C 39 +1,318 ｜ P 36 -1,294
仓位参考: Max Pain 42 ｜ Call Wall 40（+2.6%，弱）（OI 17.8k） ｜ Put Wall 42（+7.7%，弱）（OI 11.0k）
量化解读： 存量 Call 重｜ATM IV 91.2%｜历史 Rank 95%（近端代理）｜IV/RV 1.81×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 244,204 股

📆 12-21 Forward Structure
存量OI: C 12.8k / P 6.8k，今日变化ΔOI: C +2.0k / P +0.6k，平值价格ATM: C $0.73 / P $0.75 ｜ ATM IV 42.8%，净 delta 敞口 62k shares
Top ΔOI: C 40 +1,503 ｜ C 39 +147
仓位参考: Max Pain 40 ｜ Call Wall 40（+2.6%，弱）（OI 2.7k） ｜ Put Wall 35.5（-9.0%，弱）（OI 1.6k）
量化解读： 存量 Call 重｜ATM IV 42.8%｜历史 Rank 95%（近端代理）｜IV/RV 0.85×（近似）｜净 delta 敞口 正 61,627 股

📆 12-23 Forward Structure
存量OI: C 4.9k / P 2.5k，今日变化ΔOI: C +0.7k / P +0.9k，平值价格ATM: C $0.98 / P $0.89 ｜ ATM IV 47.9%，净 delta 敞口 18k shares
Top ΔOI: C 40 +344 ｜ P 36 +209 ｜ P 36 +199
仓位参考: Max Pain 38 ｜ Call Wall 40（+2.6%）（OI 2.4k） ｜ Put Wall 38.5（-1.3%）（OI 0.5k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 47.9%｜历史 Rank 95%（近端代理）｜IV/RV 0.95×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 17,836 股

12-24（MEDIUM △）仓位参考: Max Pain 40 ｜ Call Wall 42（+7.7%，弱）（OI 3.8k）

📅 事件差分（观察，非因果）: 12-18（1D）ATM IV 91.2% vs 12-21 42.8%（差 +48.4pp）——覆盖 新屋开工、建筑许可 Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-17/SLV_morning.json