# 期权晚报 2026-12-30（快照 18:03 ET）

📊 市场环境

SPY $729.61 ｜ QQQ $669.63
VIX 16.82 ↑8.2%（5D -3.0%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 44.4（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-30 23:03） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-31 400C ΔOI +6,250（距现价 +3.2%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## TSLA---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
TSLA: 今开 388.00 → 收盘 387.54（-0.1%） ｜ 今日高 390.50 ｜ 低 382.33 ｜ 昨收 384.24 → 收盘 387.54（+0.9%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.76 | OI比 0.64 | ATM IV 32.3% | Skew 3.8pp | Term 1.98 | ExpMove ±1.7%（近端） | Rank 5%
量化视角： IV 历史低位（Rank 5%，期权偏便宜）｜期限结构正常偏陡（Term 1.98）｜保护溢价中性（Skew 3.8pp）｜存量 Call 偏重（OI比 0.64）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.76×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.64×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-31（1D）±1.7% ｜ 01-04（5D）±3.3% ｜ 01-06（7D）±4.3% ｜ 01-08（9D）±5.1%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 122,155,375 | GEX Change vs 上次快照 7,529,519 | Flip: Primary Flip: 377.39（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 92%（带内） ｜ IV 有效性: VALID 863 / LOW 364 / INVALID 1723
结构观察区: Primary Flip 377.39（全链重定价，覆盖 92%）
最近结构参考: Flip 377（现价高于该位 2.7%）
量化视角： 正 Gamma（1.22亿，无历史分位）｜正 Gamma 增强（+753万）｜现价位于 Flip 上方 2.69%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 385（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 377（全链重定价，覆盖 92%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 400.0C — Vol 21,405 | 最新价 $0.32 | OI 13616→21963 (ΔOI +8347张) | ΔOI/Volume 39.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8347张（+61.3% vs前日OI），连续性待观察（方向未知）
12-31 405.0C — Vol 4,784 | 最新价 $0.13 | OI 3013→5989 (ΔOI +2976张) | ΔOI/Volume 62.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2976张（+98.8% vs前日OI），连续性待观察（方向未知）
01-04 400.0C — Vol 5,512 | 最新价 $1.38 | OI 661→2994 (ΔOI +2333张) | ΔOI/Volume 42.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2333张（+352.9% vs前日OI），连续性待观察（方向未知）
量化视角： 3 个事件合计 ΔOI ≈ 13,656 张（Put 0 / Call 13,656），跨 2 个期限——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-31  C +15.6k / P +2.7k ｜ Activity HIGH ｜ 1D
01-04  C +6.2k / P +3.3k ｜ Activity HIGH ｜ 5D
01-06  C +2.8k / P +0.7k ｜ Activity HIGH ｜ 7D
01-08  C +5.8k / P +3.8k ｜ Activity HIGH ｜ 9D

📆 12-31 Forward Structure
存量OI: C 178.5k / P 180.0k，今日变化ΔOI: C +15.6k / P +2.7k，平值价格ATM: C $3.41 / P $3.15 ｜ ATM IV 41.2%，净 delta 敞口 392k shares
Top ΔOI: C 400 +6,250 ｜ C 402 +2,143 ｜ P 362 +1,789
仓位参考: Max Pain 385 ｜ Call Wall 400（+3.2%）（OI 28.2k） ｜ Put Wall 350（-9.7%，弱）（OI 10.3k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 41.2%｜历史 Rank 5%（近端代理）｜IV/RV 1.44×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 392,220 股

📆 01-04 Forward Structure
存量OI: C 25.7k / P 24.4k，今日变化ΔOI: C +6.2k / P +3.3k，平值价格ATM: C $6.55 / P $6.25 ｜ ATM IV 35.3%，净 delta 敞口 127k shares
Top ΔOI: C 400 +2,351 ｜ C 395 +944 ｜ P 367 +793
仓位参考: Max Pain 385 ｜ Call Wall 395（+1.9%，弱）（OI 6.6k）
量化解读： 存量两侧均衡｜ATM IV 35.3%｜历史 Rank 5%（近端代理）｜IV/RV 1.23×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 127,007 股

📆 01-06 Forward Structure
存量OI: C 8.4k / P 2.1k，今日变化ΔOI: C +2.8k / P +0.7k，平值价格ATM: C $8.49 / P $8.15 ｜ ATM IV 38.8%，净 delta 敞口 56k shares
Top ΔOI: C 400 +952 ｜ C 410 +834 ｜ C 395 +167
仓位参考: Max Pain 382 ｜ Call Wall 400（+3.2%）（OI 3.6k） ｜ Put Wall 350（-9.7%）（OI 0.3k）
量化解读： 存量 Call 重｜ATM IV 38.8%｜历史 Rank 5%（近端代理）｜IV/RV 1.35×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 55,600 股

📆 01-08 Forward Structure
存量OI: C 52.9k / P 54.9k，今日变化ΔOI: C +5.8k / P +3.8k，平值价格ATM: C $10.15 / P $9.75 ｜ ATM IV 41.1%，净 delta 敞口 80k shares
Top ΔOI: C 400 +1,367 ｜ C 390 +637
仓位参考: Max Pain 385 ｜ Call Wall 400（+3.2%）（OI 6.3k） ｜ Put Wall 350（-9.7%，弱）（OI 2.5k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 41.1%｜历史 Rank 5%（近端代理）｜IV/RV 1.43×（近似）｜净 delta 敞口 正 80,496 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-30/TSLA_evening.json