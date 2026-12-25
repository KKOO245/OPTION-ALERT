# 期权晚报 2026-12-24（快照 21:01 ET）

📊 市场环境

SPY $740.23 ｜ QQQ $680.84
VIX 14.82 ↓5.5%（5D -27.3%） ｜ Vol Regime: LOW
CNN 恐惧贪婪 54.3（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-25 01:04） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🔵 **期限 OI 集中**: 01-08 5C ΔOI +2,561 占该期限总 OI 10.8%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## USAR---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
USAR: 今开 5.32 → 收盘 6.09（+14.5%） ｜ 今日高 6.18 ｜ 低 5.24 ｜ 昨收 5.82 → 收盘 6.09（+4.7%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.13 | OI比 0.36 | ATM IV 105.2% | Skew -18.1pp | Term 1.06 | ExpMove ±12.8%（近端） | Rank 35%
量化视角： IV 中性（Rank 35%）｜期限结构正常（Term 1.06）｜Put 保护异常便宜（Skew -18.1pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.36）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.13×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.36×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-31（7D）±12.8% ｜ 01-08（15D）±17.9% ｜ 01-15（22D）±20.7% ｜ 01-22（29D）±22.6%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 9,742,526 | GEX Change vs 上次快照 -4,166,563 | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 169 / LOW 75 / INVALID 58
结构观察区: NO_CROSS
量化视角： 正 Gamma（974万，无历史分位）｜正 Gamma 减弱（417万）｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 6（MaxPain，仅结算参考）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 5.0C — Vol 205 | 最新价 $1.28 | OI 4526→12431 (ΔOI +7905张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7905张（+174.7% vs前日OI），连续性待观察（方向未知）
01-15 12.0C — Vol 75 | 最新价 $0.03 | OI 5763→12763 (ΔOI +7000张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7000张（+121.5% vs前日OI），连续性待观察（方向未知）
01-08 5.5C — Vol 276 | 最新价 $0.87 | OI 1359→3920 (ΔOI +2561张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2561张（+188.4% vs前日OI），连续性待观察（方向未知）
12-31 8.0C — Vol 711 | 最新价 $0.08 | OI 372→2908 (ΔOI +2536张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2536张（+681.7% vs前日OI），连续性待观察（方向未知）
12-31 6.5C — Vol 3,106 | 最新价 $0.28 | OI 2415→4645 (ΔOI +2230张) | ΔOI/Volume 71.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2230张（+92.3% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 22,232 张（Put 0 / Call 22,232），跨 3 个期限——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-31  C +10.3k / P +5.1k ｜ Activity HIGH ｜ 7D
01-08  C +8.2k / P +0.8k ｜ Activity HIGH ｜ 15D
01-15  C +16.8k / P +2.2k ｜ Activity HIGH ｜ 22D
01-22  C +1.9k / P +0.6k ｜ Activity HIGH ｜ 29D

📆 12-31 Forward Structure
存量OI: C 30.0k / P 10.9k，今日变化ΔOI: C +10.3k / P +5.1k，平值价格ATM: C $0.43 / P $0.35 ｜ ATM IV 105.2%，净 delta 敞口 -79k shares
Top ΔOI: C 6 +2,230
仓位参考: Max Pain 6 ｜ Call Wall 6.5（+6.6%，弱）（OI 4.6k） ｜ Put Wall 6（-1.6%，弱）（OI 2.5k）
量化解读： 存量 Call 重｜ATM IV 105.2%｜历史 Rank 35%（近端代理）｜IV/RV 0.84×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 79,471 股

📆 01-08 Forward Structure
存量OI: C 20.4k / P 3.2k，今日变化ΔOI: C +8.2k / P +0.8k，平值价格ATM: C $0.58 / P $0.51 ｜ ATM IV 106.9%，净 delta 敞口 458k shares
Top ΔOI: C 5 +2,561 ｜ C 5 +1,657
仓位参考: Max Pain 5 ｜ Call Wall 5.5（-9.8%，弱）（OI 3.9k） ｜ Put Wall 5.5（-9.8%，弱）（OI 0.8k）
量化解读： 存量 Call 重｜ATM IV 106.9%｜历史 Rank 35%（近端代理）｜IV/RV 0.86×（近似）｜净 delta 敞口 正 458,071 股

📆 01-15 Forward Structure
存量OI: C 246.1k / P 116.1k，今日变化ΔOI: C +16.8k / P +2.2k，平值价格ATM: C $0.66 / P $0.60 ｜ ATM IV 106.0%，净 delta 敞口 607k shares
Top ΔOI: C 5 +7,905 ｜ C 6 +972
仓位参考: Max Pain 8
量化解读： 存量 Call 重｜ATM IV 106.0%｜历史 Rank 35%（近端代理）｜IV/RV 0.85×（近似）｜净 delta 敞口 正 607,286 股

📆 01-22 Forward Structure
存量OI: C 4.9k / P 1.2k，今日变化ΔOI: C +1.9k / P +0.6k，平值价格ATM: C $0.75 / P $0.63 ｜ ATM IV 111.1%，净 delta 敞口 15k shares
仓位参考: Max Pain 6 ｜ Call Wall 5.5（-9.8%，弱）（OI 0.8k） ｜ Put Wall 6.5（+6.6%，弱）（OI 0.2k）
量化解读： 存量 Call 重｜ATM IV 111.1%｜历史 Rank 35%（近端代理）｜IV/RV 0.89×（近似）｜净 delta 敞口 正 14,751 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-24/USAR_evening.json