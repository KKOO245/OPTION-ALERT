# 期权晨报 2026-12-24（快照 10:20 ET）

📊 市场环境

SPY $740.23 ｜ QQQ $680.84
VIX 15.22 ↓2.9%（5D -25.3%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 54.3（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-24 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-28 405C ΔOI +1,410（距现价 +2.3%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 01-04 250P ΔOI +8,001 占该期限总 OI 40.0%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## TSLA---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
TSLA  昨收 394.02 → 今开 399.00（+1.3%） | 较昨收变动（含盘初走势） ｜ 今日高 399.41 ｜ 低 394.20

Options: P/C成交量 0.34 | OI比 1.21 | ATM IV 40.9% | Skew -2.3pp | Term 1.07 | ExpMove ±1.8%（近端） | Rank 13%
量化视角： IV 历史低位（Rank 13%，期权偏便宜）｜期限结构正常（Term 1.07）｜Put 保护异常便宜（Skew -2.3pp，Put IV < Call IV）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.34×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 1.21×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 12-28（4D）±1.8% ｜ 12-30（6D）±2.9% ｜ 12-31（7D）±0.0% ｜ 01-04（11D）±4.3%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 163,385,116 | GEX Change vs 上次快照 24,727,363 | Flip: Primary Flip: 379.10（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 94%（带内） ｜ IV 有效性: VALID 908 / LOW 432 / INVALID 1562
结构观察区: Primary Flip 379.10（全链重定价，覆盖 94%）
最近结构参考: Flip 379（现价高于该位 4.5%）
量化视角： 正 Gamma（1.63亿，无历史分位）｜正 Gamma 增强（+2473万）｜现价位于 Flip 上方 4.45%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 380（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 379（全链重定价，覆盖 94%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-04 250.0P — Vol 11,064 | 最新价 $0.06 | OI 0→8001 (ΔOI +8001张) | ΔOI/Volume 72.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8001张（前日OI缺失），连续性待观察（方向未知）
01-15 150.0P — Vol 10,347 | 最新价 $0.02 | OI 14817→21666 (ΔOI +6849张) | ΔOI/Volume 66.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6849张（+46.2% vs前日OI），连续性待观察（方向未知）
01-15 195.0P — Vol 4,227 | 最新价 $0.07 | OI 3427→7028 (ΔOI +3601张) | ΔOI/Volume 85.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3601张（+105.1% vs前日OI），连续性待观察（方向未知）
12-31 400.0C — Vol 8,604 | 最新价 $4.86 | OI 8966→12389 (ΔOI +3423张) | ΔOI/Volume 39.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3423张（+38.2% vs前日OI），连续性待观察（方向未知）
12-31 402.5C — Vol 3,809 | 最新价 $3.95 | OI 806→3628 (ΔOI +2822张) | ΔOI/Volume 74.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2822张（+350.1% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 24,696 张（Put 18,451 / Call 6,245），跨 3 个期限｜远端彩票/名义（3 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 162.0k / P 196.0k，今日成交量: C 180.1k / P 61.2k，平值价格ATM: C $0.66 / P $0.34 ｜ ATM IV 40.9%，预期波动 ±0.3%，Max Pain 380
Top ΔOI: C 380 -6,530 ｜ C 405 +2,358 ｜ P 375 +2,350

📆 Forward Expiration Structure

12-28  C +6.8k / P +3.7k ｜ Activity HIGH ｜ 4D
12-30  C +4.2k / P +6.9k ｜ Activity HIGH ｜ 6D
12-31  C +17.9k / P +3.4k ｜ Activity MEDIUM △ ｜ 7D
01-04  C +2.6k / P +11.9k ｜ Activity HIGH ｜ 11D

📆 12-28 Forward Structure
存量OI: C 23.3k / P 13.2k，今日变化ΔOI: C +6.8k / P +3.7k，平值价格ATM: C $4.20 / P $2.89 ｜ ATM IV 20.8%，净 delta 敞口 124k shares
Top ΔOI: C 405 +1,410 ｜ C 402 +920 ｜ P 385 +691
仓位参考: Max Pain 388 ｜ Call Wall 400（+1.0%，弱）（OI 2.8k） ｜ Put Wall 385（-2.8%，弱）（OI 1.2k）
量化解读： 存量 Call 重｜ATM IV 20.8%｜历史 Rank 13%（近端代理）｜IV/RV 0.41×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 123,913 股

📆 12-30 Forward Structure
存量OI: C 15.6k / P 10.4k，今日变化ΔOI: C +4.2k / P +6.9k，平值价格ATM: C $6.45 / P $5.21 ｜ ATM IV 27.7%，净 delta 敞口 -96k shares
Top ΔOI: P 400 +2,575
仓位参考: Max Pain 398 ｜ Call Wall 397.5（+0.4%）（OI 5.3k） ｜ Put Wall 400（+1.0%）（OI 2.7k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 27.7%｜历史 Rank 13%（近端代理）｜IV/RV 0.54×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 95,858 股

12-31（MEDIUM △）Top ΔOI: 400C +3,423 ｜ 402C +2,822
12-31（MEDIUM △）仓位参考: Max Pain 380 ｜ Call Wall 400（+1.0%，弱）（OI 12.4k） ｜ Put Wall 390（-1.5%，弱）（OI 5.1k）

📆 01-04 Forward Structure
存量OI: C 6.0k / P 14.0k，今日变化ΔOI: C +2.6k / P +11.9k，平值价格ATM: C $9.00 / P $8.10 ｜ ATM IV 30.0%，净 delta 敞口 78k shares
仓位参考: Max Pain 385 ｜ Call Wall 390（-1.5%）（OI 1.3k）
量化解读： 存量 Put 重｜ATM IV 30.0%｜历史 Rank 13%（近端代理）｜IV/RV 0.59×（近似）｜净 delta 敞口 正 78,193 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-24/TSLA_morning.json