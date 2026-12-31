# 期权晨报 2026-12-31（快照 10:20 ET）

📊 市场环境

SPY $725.20 ｜ QQQ $661.73
VIX 17.55 ↑4.3%（5D +11.9%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 41.7（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-31 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🔴 **Gamma Regime 切换**: NEGATIVE → POSITIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）
🟡 **近现价集中开仓**: 01-08 96C ΔOI +8,928（距现价 -1.4%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 01-08 96C ΔOI +8,928 占该期限总 OI 18.5%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## COIN---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
COIN  昨收 93.30 → 今开 96.50（+3.4%） | 较昨收变动（含盘初走势） ｜ 今日高 98.71 ｜ 低 95.67

Options: P/C成交量 1.20 | OI比 0.46 | ATM IV 92.9% | Skew 3.0pp | Term 0.75 | ExpMove ±8.4%（近端） | Rank 81%
量化视角： IV 历史高位（Rank 81%，期权偏贵）｜期限结构倒挂（Term 0.75，近月 IV 高于远月）｜保护溢价中性（Skew 3.0pp）｜⚠️ 重点观察：存量 Call 重（OI比 0.46）+ 当日成交偏 Put（P/C量 1.20）——结构背离，买/卖方向不可观测——观察点，非方向信号
   ⇒ Put/Call Volume: 1.20×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 0.46×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 01-08（8D）±8.4% ｜ 01-15（15D）±14.5% ｜ 01-22（22D）±15.7% ｜ 01-29（29D）±16.5%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 28,394,657 | GEX Change vs 上次快照 32,809,886 | Flip: Primary Flip: 91.36（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 96%（带内） ｜ IV 有效性: VALID 358 / LOW 179 / INVALID 271
结构观察区: Primary Flip 91.36（全链重定价，覆盖 96%）
Call Wall 100（现价低于该位 2.6%）
最近结构参考: Call Wall 100（现价低于该位 2.6%）
量化视角： 正 Gamma（2839万，无历史分位）｜由负转正（+3281万）｜现价位于 Flip 上方 6.61%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 95（MaxPain，仅结算参考）；上方 100（Call Wall）。
• Gamma 区域：切换参考 91（全链重定价，覆盖 96%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-08 96.0C — Vol 9,088 | 最新价 $2.85 | OI 90→9018 (ΔOI +8928张) | ΔOI/Volume 98.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8928张（+9920.0% vs前日OI），连续性待观察（方向未知）
01-08 100.0C — Vol 8,984 | 最新价 $1.65 | OI 804→9334 (ΔOI +8530张) | ΔOI/Volume 95.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8530张（+1061.0% vs前日OI），连续性待观察（方向未知）
12-31 100.0C — Vol 11,579 | 最新价 $0.08 | OI 7461→10122 (ΔOI +2661张) | ΔOI/Volume 23.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2661张（+35.7% vs前日OI），连续性待观察（方向未知）
12-31 101.0C — Vol 13,570 | 最新价 $0.06 | OI 4524→6899 (ΔOI +2375张) | ΔOI/Volume 17.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2375张（+52.5% vs前日OI），连续性待观察（方向未知）
01-15 100.0C — Vol 2,507 | 最新价 $2.96 | OI 4067→5353 (ΔOI +1286张) | ΔOI/Volume 51.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1286张（+31.6% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 23,780 张（Put 0 / Call 23,780），跨 3 个期限——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 69.8k / P 32.1k，今日成交量: C 7.2k / P 8.6k，平值价格ATM: C $0.90 / P $1.06 ｜ ATM IV 92.9%，预期波动 ±2.0%，Max Pain 95
Top ΔOI: C 100 +2,661 ｜ C 101 +2,375 ｜ C 103 -1,694

📆 Forward Expiration Structure

01-08  C +18.9k / P +4.1k ｜ Activity HIGH ｜ 8D
01-15  C +1.4k / P -1.9k ｜ Activity HIGH ｜ 15D
01-22  C +0.2k / P +54 ｜ Activity MEDIUM △ ｜ 22D
01-29  C +0.5k / P +0.9k ｜ Activity MEDIUM △ ｜ 29D

📆 01-08 Forward Structure
存量OI: C 29.8k / P 18.5k，今日变化ΔOI: C +18.9k / P +4.1k，平值价格ATM: C $4.15 / P $4.00 ｜ ATM IV 72.1%，净 delta 敞口 845k shares
Top ΔOI: C 96 +8,928 ｜ C 100 +8,530 ｜ P 86 +1,028
仓位参考: Max Pain 95 ｜ Call Wall 100（+2.7%，弱）（OI 9.3k） ｜ Put Wall 90（-7.6%，弱）（OI 1.5k）
量化解读： 存量 Call 重｜ATM IV 72.1%｜历史 Rank 81%（近端代理）｜IV/RV 1.30×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 845,259 股

📆 01-15 Forward Structure
存量OI: C 188.0k / P 77.2k，今日变化ΔOI: C +1.4k / P -1.9k，平值价格ATM: C $6.05 / P $8.05 ｜ ATM IV 72.4%，净 delta 敞口 486k shares
Top ΔOI: P 130 -2,306 ｜ C 100 +1,286 ｜ P 92 +1,069
仓位参考: Max Pain 104 ｜ Call Wall 100（+2.7%，弱）（OI 5.4k） ｜ Put Wall 90（-7.6%，弱）（OI 4.8k）
量化解读： 存量 Call 重｜ATM IV 72.4%｜历史 Rank 81%（近端代理）｜IV/RV 1.30×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 486,182 股

01-22（MEDIUM △）Top ΔOI: 135P -83
01-22（MEDIUM △）仓位参考: Max Pain 100 ｜ Call Wall 105（+7.8%，弱）（OI 1.2k） ｜ Put Wall 90（-7.6%，弱）（OI 0.8k）

01-29（MEDIUM △）Top ΔOI: 90P +638 ｜ 95C +239
01-29（MEDIUM △）仓位参考: Max Pain 95 ｜ Call Wall 105（+7.8%，弱）（OI 0.7k） ｜ Put Wall 90（-7.6%，弱）（OI 1.1k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-31/COIN_morning.json