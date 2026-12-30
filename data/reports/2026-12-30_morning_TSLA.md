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
🟡 **近现价集中开仓**: 12-31 400C ΔOI +6,250（距现价 +3.4%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## TSLA---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
TSLA  昨收 384.24 → 今开 388.00（+1.0%） | 较昨收变动（含盘初走势） ｜ 今日高 390.50 ｜ 低 385.62

Options: P/C成交量 0.56 | OI比 0.64 | ATM IV 36.9% | Skew -0.3pp | Term 1.47 | ExpMove ±1.8%（近端） | Rank 8%
量化视角： IV 历史低位（Rank 8%，期权偏便宜）｜期限结构正常偏陡（Term 1.47）｜Put 保护异常便宜（Skew -0.3pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.64）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.56×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.64×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-31（1D）±1.8% ｜ 01-04（5D）±3.0% ｜ 01-06（7D）±4.2% ｜ 01-08（9D）±4.8%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 114,625,856 | GEX Change vs 上次快照 69,209,278 | Flip: Primary Flip: 379.56（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 96%（带内） ｜ IV 有效性: VALID 833 / LOW 408 / INVALID 1709
结构观察区: Primary Flip 379.56（全链重定价，覆盖 96%）
最近结构参考: Flip 380（现价高于该位 2.0%）
量化视角： 正 Gamma（1.15亿，无历史分位）｜正 Gamma 增强（+6921万）｜现价位于 Flip 上方 1.97%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 385（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 380（全链重定价，覆盖 96%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-30 390.0C — Vol 100,231 | 最新价 $0.71 | OI 1763→11516 (ΔOI +9753张) | ΔOI/Volume 9.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9753张（+553.2% vs前日OI），连续性待观察（方向未知）
12-31 400.0C — Vol 21,405 | 最新价 $0.32 | OI 21963→28213 (ΔOI +6250张) | ΔOI/Volume 29.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6250张（+28.5% vs前日OI），连续性待观察（方向未知）
12-30 400.0C — Vol 28,595 | 最新价 $0.06 | OI 4371→7975 (ΔOI +3604张) | ΔOI/Volume 12.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3604张（+82.5% vs前日OI），连续性待观察（方向未知）
12-30 387.5C — Vol 36,101 | 最新价 $1.32 | OI 948→4023 (ΔOI +3075张) | ΔOI/Volume 8.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3075张（+324.4% vs前日OI），连续性待观察（方向未知）
01-29 325.0P — Vol 2,834 | 最新价 $3.40 | OI 285→3062 (ΔOI +2777张) | ΔOI/Volume 98.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2777张（+974.4% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 25,459 张（Put 2,777 / Call 22,682），跨 3 个期限｜有实质成本保护 1 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 60.6k / P 39.0k，今日成交量: C 157.8k / P 88.3k，平值价格ATM: C $1.77 / P $1.35 ｜ ATM IV 36.9%，预期波动 ±0.8%，Max Pain 385
Top ΔOI: C 390 +9,753 ｜ C 400 +3,604 ｜ C 387 +3,075

📆 Forward Expiration Structure

12-31  C +15.6k / P +2.7k ｜ Activity HIGH ｜ 1D
01-04  C +6.2k / P +3.3k ｜ Activity HIGH ｜ 5D
01-06  C +2.8k / P +0.7k ｜ Activity HIGH ｜ 7D
01-08  C +5.8k / P +3.8k ｜ Activity HIGH ｜ 9D

📆 12-31 Forward Structure
存量OI: C 178.5k / P 180.0k，今日变化ΔOI: C +15.6k / P +2.7k，平值价格ATM: C $3.75 / P $3.10 ｜ ATM IV 37.4%，净 delta 敞口 414k shares
Top ΔOI: C 400 +6,250 ｜ C 402 +2,143 ｜ P 362 +1,789
仓位参考: Max Pain 385 ｜ Call Wall 400（+3.4%）（OI 28.2k） ｜ Put Wall 350（-9.6%，弱）（OI 10.3k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 37.4%｜历史 Rank 8%（近端代理）｜IV/RV 1.30×（近似）｜净 delta 敞口 正 413,762 股

📆 01-04 Forward Structure
存量OI: C 25.7k / P 24.4k，今日变化ΔOI: C +6.2k / P +3.3k，平值价格ATM: C $6.16 / P $5.60 ｜ ATM IV 31.7%，净 delta 敞口 129k shares
Top ΔOI: C 400 +2,351 ｜ C 395 +944 ｜ P 367 +793
仓位参考: Max Pain 385 ｜ Call Wall 395（+2.1%，弱）（OI 6.6k）
量化解读： 存量两侧均衡｜ATM IV 31.7%｜历史 Rank 8%（近端代理）｜IV/RV 1.10×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 129,052 股

📆 01-06 Forward Structure
存量OI: C 8.4k / P 2.1k，今日变化ΔOI: C +2.8k / P +0.7k，平值价格ATM: C $8.02 / P $8.08 ｜ ATM IV 35.4%，净 delta 敞口 54k shares
Top ΔOI: C 400 +952 ｜ C 410 +834 ｜ C 395 +167
仓位参考: Max Pain 382 ｜ Call Wall 400（+3.4%）（OI 3.6k） ｜ Put Wall 350（-9.6%）（OI 0.3k）
量化解读： 存量 Call 重｜ATM IV 35.4%｜历史 Rank 8%（近端代理）｜IV/RV 1.23×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 54,394 股

📆 01-08 Forward Structure
存量OI: C 52.9k / P 54.9k，今日变化ΔOI: C +5.8k / P +3.8k，平值价格ATM: C $9.83 / P $8.90 ｜ ATM IV 37.8%，净 delta 敞口 79k shares
Top ΔOI: C 400 +1,367 ｜ C 390 +637
仓位参考: Max Pain 385 ｜ Call Wall 400（+3.4%）（OI 6.3k） ｜ Put Wall 350（-9.6%，弱）（OI 2.5k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 37.8%｜历史 Rank 8%（近端代理）｜IV/RV 1.32×（近似）｜净 delta 敞口 正 79,182 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-30/TSLA_morning.json