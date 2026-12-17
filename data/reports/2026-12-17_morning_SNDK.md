# 期权晨报 2026-12-17（快照 10:20 ET）

📊 市场环境

SPY $716.46 ｜ QQQ $662.97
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
🔴 **事件差分**: 12-18（1D）ATM IV 136.0% vs 12-24 100.4%（差 +35.6pp），覆盖 新屋开工、建筑许可 Prel
   ⇒ 覆盖【高】事件的期限隐含波动显著更高（美联储 IFDP 1376 实证；单日截面，需连续多日确认；观察，非预测）
🟡 **近现价集中开仓**: 12-18 95C ΔOI +2,619（距现价 -0.2%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SNDK---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SNDK  昨收 92.01 → 今开 96.13（+4.5%） | 较昨收变动（含盘初走势） ｜ 今日高 97.83 ｜ 低 93.10

Options: P/C成交量 0.52 | OI比 0.72 | ATM IV 136.0% | Skew 5.5pp | Term 0.68 | ExpMove ±6.4%（近端） | Rank 82%
量化视角： IV 历史高位（Rank 82%，期权偏贵）｜期限结构倒挂（Term 0.68，近月 IV 高于远月）｜保护溢价中性（Skew 5.5pp）｜存量 Call 偏重（OI比 0.72）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.52×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.72×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-18（1D）±6.4% ｜ 12-24（7D）±11.1% ｜ 12-31（14D）±14.8% ｜ 01-08（22D）±18.2%
   ⇒ IV–VIX Spread: +114.6pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 26,479,355 | GEX Change vs 上次快照 14,411,450 | Flip: Primary Flip: 89.64（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 891 / LOW 640 / INVALID 581
结构观察区: Primary Flip 89.64（全链重定价，覆盖 100%）
Call Wall 100（弱结构｜现价低于该位 4.8%）
最近结构参考: Call Wall 100（现价低于该位 4.8%）
量化视角： 正 Gamma（2648万，无历史分位）｜正 Gamma 增强（+1441万）｜现价位于 Flip 上方 6.19%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 90（MaxPain，仅结算参考）；上方 100（Call Wall，弱结构）。
• Gamma 区域：切换参考 90（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 95.0C — Vol 15,503 | 最新价 $2.60 | OI 9805→12424 (ΔOI +2619张) | ΔOI/Volume 16.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2619张（+26.7% vs前日OI），连续性待观察（方向未知）
12-18 100.0C — Vol 17,007 | 最新价 $1.25 | OI 16454→18981 (ΔOI +2527张) | ΔOI/Volume 14.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2527张（+15.4% vs前日OI），连续性待观察（方向未知）
12-18 88.75P — Vol 5,778 | 最新价 $2.44 | OI 3568→5715 (ΔOI +2147张) | ΔOI/Volume 37.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2147张（+60.2% vs前日OI），连续性待观察（方向未知）
01-15 115.0C — Vol 4,354 | 最新价 $3.38 | OI 3393→5105 (ΔOI +1712张) | ΔOI/Volume 39.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1712张（+50.5% vs前日OI），连续性待观察（方向未知）
12-18 75.0P — Vol 5,298 | 最新价 $0.18 | OI 45733→47207 (ΔOI +1474张) | ΔOI/Volume 27.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1474张（+3.2% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 10,479 张（Put 3,621 / Call 6,858），跨 2 个期限｜有实质成本保护 1 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-18  C +8.3k / P +0.9k ｜ Activity HIGH ｜ 1D
12-24  C +5.1k / P +3.4k ｜ Activity HIGH ｜ 7D
12-31  C +2.2k / P -0.1k ｜ Activity HIGH ｜ 14D
01-08  C +1.1k / P +0.4k ｜ Activity MEDIUM △ ｜ 22D

📆 12-18 Forward Structure
存量OI: C 662.1k / P 479.7k，今日变化ΔOI: C +8.3k / P +0.9k，平值价格ATM: C $3.04 / P $3.06 ｜ ATM IV 136.0%，净 delta 敞口 231k shares
Top ΔOI: C 95 +2,619 ｜ C 100 +2,527 ｜ P 88 +2,147
仓位参考: Max Pain 90 ｜ Call Wall 100（+5.1%，弱）（OI 19.0k） ｜ Put Wall 87.5（-8.1%，弱）（OI 17.5k）
量化解读： 存量 Call 重｜ATM IV 136.0%｜历史 Rank 82%（近端代理）｜IV/RV 1.15×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 230,862 股

📆 12-24 Forward Structure
存量OI: C 67.8k / P 43.3k，今日变化ΔOI: C +5.1k / P +3.4k，平值价格ATM: C $5.28 / P $5.25 ｜ ATM IV 100.4%，净 delta 敞口 130k shares
Top ΔOI: C 105 +934 ｜ C 92 +485 ｜ P 90 +452
仓位参考: Max Pain 91 ｜ Call Wall 95（-0.2%，弱）（OI 3.5k） ｜ Put Wall 87.5（-8.1%，弱）（OI 1.8k）
量化解读： 存量 Call 重｜ATM IV 100.4%｜历史 Rank 82%（近端代理）｜IV/RV 0.85×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 129,934 股

📆 12-31 Forward Structure
存量OI: C 60.2k / P 37.8k，今日变化ΔOI: C +2.2k / P -0.1k，平值价格ATM: C $7.14 / P $6.90 ｜ ATM IV 93.8%，净 delta 敞口 43k shares
Top ΔOI: P 80 -1,384 ｜ C 95 +703
仓位参考: Max Pain 91 ｜ Call Wall 100（+5.1%，弱）（OI 3.2k） ｜ Put Wall 90（-5.5%，弱）（OI 1.4k）
量化解读： 存量 Call 重｜ATM IV 93.8%｜历史 Rank 82%（近端代理）｜IV/RV 0.79×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 42,882 股

01-08（MEDIUM △）Top ΔOI: 115C +428 ｜ 105C +422
01-08（MEDIUM △）仓位参考: Max Pain 90 ｜ Call Wall 100（+5.1%，弱）（OI 3.2k） ｜ Put Wall 90（-5.5%，弱）（OI 1.4k）

📅 事件差分（观察，非因果）: 12-18（1D）ATM IV 136.0% vs 12-24 100.4%（差 +35.6pp）——覆盖 新屋开工、建筑许可 Prel
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 3 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-17/SNDK_morning.json