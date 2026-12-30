# 期权晨报 2026-12-30（快照 10:20 ET）

📊 市场环境

SPY $736.03 ｜ QQQ $672.75
VIX 15.56 ↑0.1%（5D -10.3%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 50.9（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-30 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-31 152P ΔOI +15,320（距现价 -1.4%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 01-04 160C ΔOI +2,658 占该期限总 OI 11.7%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## SPCX---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SPCX  昨收 154.50 → 今开 154.49（-0.0%） | 较昨收变动（含盘初走势） ｜ 今日高 155.24 ｜ 低 153.42

Options: P/C成交量 0.45 | OI比 0.61 | ATM IV 42.8% | Skew -1.0pp | Term 1.28 | ExpMove ±0.0%（近端） | Rank 10%
量化视角： IV 历史低位（Rank 10%，期权偏便宜）｜期限结构正常偏陡（Term 1.28）｜Put 保护异常便宜（Skew -1.0pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.61）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.45×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.61×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-31（1D）±0.0% ｜ 01-04（5D）±2.8% ｜ 01-06（7D）±3.8% ｜ 01-08（9D）±0.3%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 112,765,464 | GEX Change vs 上次快照 -25,888,584 | Flip: Primary Flip: 149.87（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 97%（带内） ｜ IV 有效性: VALID 519 / LOW 240 / INVALID 1627
结构观察区: Primary Flip 149.87（全链重定价，覆盖 97%）
Call Wall 160（弱结构｜现价低于该位 3.4%）
最近结构参考: Flip 150（现价高于该位 3.2%）
量化视角： 正 Gamma（1.13亿，无历史分位）｜正 Gamma 减弱（2589万）｜现价位于 Flip 上方 3.18%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 155（MaxPain，仅结算参考） / 160（Call Wall，弱结构）。
• Gamma 区域：切换参考 150（全链重定价，覆盖 97%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 152.5P — Vol 54,927 | 最新价 $1.06 | OI 4899→20219 (ΔOI +15320张) | ΔOI/Volume 27.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增15320张（+312.7% vs前日OI），连续性待观察（方向未知）
12-30 162.5C — Vol 37,528 | 最新价 $0.05 | OI 3003→8391 (ΔOI +5388张) | ΔOI/Volume 14.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5388张（+179.4% vs前日OI），连续性待观察（方向未知）
12-30 160.0C — Vol 112,383 | 最新价 $0.10 | OI 8032→13334 (ΔOI +5302张) | ΔOI/Volume 4.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5302张（+66.0% vs前日OI），连续性待观察（方向未知）
12-30 152.5P — Vol 45,502 | 最新价 $0.52 | OI 1605→6799 (ΔOI +5194张) | ΔOI/Volume 11.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5194张（+323.6% vs前日OI），连续性待观察（方向未知）
01-22 155.0C — Vol 6,998 | 最新价 $6.20 | OI 864→5734 (ΔOI +4870张) | ΔOI/Volume 69.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4870张（+563.7% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 36,074 张（Put 20,514 / Call 15,560），跨 3 个期限｜近端保护（2 档，距现价 ≤5%，权利金合计约 $2M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 57.4k / P 34.9k，今日成交量: C 38.5k / P 17.3k，平值价格ATM: C $0.46 / P $1.02 ｜ ATM IV 42.8%，预期波动 ±1.0%，Max Pain 155
Top ΔOI: C 162 +5,388 ｜ C 160 +5,302 ｜ P 152 +5,194

📆 Forward Expiration Structure

12-31  C -1.5k / P +20.4k ｜ Activity MEDIUM △ ｜ 1D
01-04  C +7.4k / P +3.2k ｜ Activity HIGH ｜ 5D
01-06  C +2.7k / P +1.1k ｜ Activity HIGH ｜ 7D
01-08  C +7.5k / P +2.1k ｜ Activity MEDIUM △ ｜ 9D

📆 12-31 Forward Structure
存量OI: C 189.6k / P 150.9k，今日变化ΔOI: C -1.5k / P +20.4k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 39.7%，净 delta 敞口 -1.8M shares
Top ΔOI: P 152 +15,320 ｜ C 162 +3,801 ｜ C 120 -3,712
仓位参考: Max Pain 152 ｜ Call Wall 165（+6.7%，弱）（OI 39.0k） ｜ Put Wall 152.5（-1.4%，弱）（OI 20.2k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 39.7%｜历史 Rank 10%（近端代理）｜IV/RV 1.49×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 1,770,299 股

📆 01-04 Forward Structure
存量OI: C 15.3k / P 7.4k，今日变化ΔOI: C +7.4k / P +3.2k，平值价格ATM: C $2.00 / P $2.37 ｜ ATM IV 29.4%，净 delta 敞口 2k shares
Top ΔOI: C 160 +2,658 ｜ C 157 +1,206 ｜ C 162 +814
仓位参考: Max Pain 155 ｜ Call Wall 160（+3.5%）（OI 4.1k） ｜ Put Wall 155（+0.2%，弱）（OI 1.5k）
量化解读： 存量 Call 重｜ATM IV 29.4%｜历史 Rank 10%（近端代理）｜IV/RV 1.11×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 1,588 股

📆 01-06 Forward Structure
存量OI: C 6.5k / P 3.0k，今日变化ΔOI: C +2.7k / P +1.1k，平值价格ATM: C $2.80 / P $3.14 ｜ ATM IV 34.2%，净 delta 敞口 17k shares
Top ΔOI: C 160 +1,659 ｜ P 152 +529 ｜ C 165 +521
仓位参考: Max Pain 155 ｜ Call Wall 160（+3.5%）（OI 2.5k） ｜ Put Wall 155（+0.2%，弱）（OI 0.6k）
量化解读： 存量 Call 重｜ATM IV 34.2%｜历史 Rank 10%（近端代理）｜IV/RV 1.29×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 16,783 股

01-08（MEDIUM △）Top ΔOI: 160C +1,463 ｜ 150P +1,062
01-08（MEDIUM △）仓位参考: Max Pain 145 ｜ Call Wall 160（+3.5%，弱）（OI 15.3k） ｜ Put Wall 145（-6.2%，弱）（OI 4.1k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-30/SPCX_morning.json