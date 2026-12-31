# 期权晨报 2026-12-31（快照 10:20 ET）

📊 市场环境

SPY $725.20 ｜ QQQ $661.47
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
🟡 **近现价集中开仓**: 01-04 400C ΔOI -1,406（距现价 +3.1%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 01-06 320P ΔOI +1,616 占该期限总 OI 10.5%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## TSLA---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
TSLA  昨收 387.54 → 今开 387.36（-0.0%） | 较昨收变动（含盘初走势） ｜ 今日高 391.66 ｜ 低 384.56

Options: P/C成交量 0.51 | OI比 0.97 | ATM IV 51.2% | Skew 0.5pp | Term 1.20 | ExpMove ±3.0%（近端） | Rank 47%
量化视角： IV 中性（Rank 47%）｜期限结构正常偏陡（Term 1.20）｜保护溢价薄（Skew 0.5pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.51×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.97×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 01-04（4D）±3.0% ｜ 01-06（6D）±4.1% ｜ 01-08（8D）±4.9% ｜ 01-11（11D）±5.4%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 118,638,702 | GEX Change vs 上次快照 29,427,645 | Flip: Primary Flip: 375.76（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 96%（带内） ｜ IV 有效性: VALID 920 / LOW 358 / INVALID 1464
结构观察区: Primary Flip 375.76（全链重定价，覆盖 96%）
最近结构参考: Flip 376（现价高于该位 3.2%）
量化视角： 正 Gamma（1.19亿，无历史分位）｜正 Gamma 增强（+2943万）｜现价位于 Flip 上方 3.24%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 382（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 376（全链重定价，覆盖 96%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 400.0C — Vol 29,363 | 最新价 $0.33 | OI 28213→33079 (ΔOI +4866张) | ΔOI/Volume 16.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4866张（+17.2% vs前日OI），连续性待观察（方向未知）
12-31 395.0C — Vol 22,301 | 最新价 $0.90 | OI 17754→20973 (ΔOI +3219张) | ΔOI/Volume 14.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3219张（+18.1% vs前日OI），连续性待观察（方向未知）
12-31 385.0C — Vol 17,221 | 最新价 $4.75 | OI 3375→6447 (ΔOI +3072张) | ΔOI/Volume 17.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3072张（+91.0% vs前日OI），连续性待观察（方向未知）
01-08 420.0C — Vol 4,080 | 最新价 $1.27 | OI 3291→5067 (ΔOI +1776张) | ΔOI/Volume 43.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1776张（+54.0% vs前日OI），连续性待观察（方向未知）
01-04 430.0C — Vol 1,847 | 最新价 $0.08 | OI 502→2187 (ΔOI +1685张) | ΔOI/Volume 91.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1685张（+335.7% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 14,618 张（Put 0 / Call 14,618），跨 3 个期限——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 192.6k / P 187.3k，今日成交量: C 173.3k / P 88.6k，平值价格ATM: C $2.38 / P $1.91 ｜ ATM IV 51.2%，预期波动 ±1.1%，Max Pain 382
Top ΔOI: C 400 +4,866 ｜ C 395 +3,219 ｜ C 385 +3,072

📆 Forward Expiration Structure

01-04  C +2.9k / P +3.1k ｜ Activity HIGH ｜ 4D
01-06  C +2.1k / P +2.9k ｜ Activity HIGH ｜ 6D
01-08  C +6.7k / P +7.0k ｜ Activity HIGH ｜ 8D
01-11  C +1.3k / P +0.5k ｜ Activity HIGH ｜ 11D

📆 01-04 Forward Structure
存量OI: C 28.6k / P 27.5k，今日变化ΔOI: C +2.9k / P +3.1k，平值价格ATM: C $6.05 / P $5.50 ｜ ATM IV 34.2%，净 delta 敞口 -34k shares
Top ΔOI: C 400 -1,406 ｜ P 375 +608
仓位参考: Max Pain 385 ｜ Call Wall 395（+1.8%）（OI 6.5k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 34.2%｜历史 Rank 47%（近端代理）｜IV/RV 1.19×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 33,940 股

📆 01-06 Forward Structure
存量OI: C 10.4k / P 5.0k，今日变化ΔOI: C +2.1k / P +2.9k，平值价格ATM: C $7.97 / P $7.87 ｜ ATM IV 38.8%，净 delta 敞口 48k shares
Top ΔOI: C 400 +574 ｜ C 385 +233
仓位参考: Max Pain 385 ｜ Call Wall 400（+3.1%）（OI 4.2k） ｜ Put Wall 350（-9.8%，弱）（OI 0.3k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 38.8%｜历史 Rank 47%（近端代理）｜IV/RV 1.35×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 47,596 股

📆 01-08 Forward Structure
存量OI: C 59.6k / P 61.9k，今日变化ΔOI: C +6.7k / P +7.0k，平值价格ATM: C $10.13 / P $9.00 ｜ ATM IV 41.2%，净 delta 敞口 20k shares
Top ΔOI: C 420 +1,776 ｜ P 380 +869 ｜ C 410 +854
仓位参考: Max Pain 385 ｜ Call Wall 400（+3.1%，弱）（OI 6.4k） ｜ Put Wall 350（-9.8%，弱）（OI 2.5k）
量化解读： 存量两侧均衡｜ATM IV 41.2%｜历史 Rank 47%（近端代理）｜IV/RV 1.43×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 19,666 股

📆 01-11 Forward Structure
存量OI: C 3.7k / P 2.3k，今日变化ΔOI: C +1.3k / P +0.5k，平值价格ATM: C $11.20 / P $9.83 ｜ ATM IV 38.4%，净 delta 敞口 47k shares
Top ΔOI: C 385 +709 ｜ C 405 +177
仓位参考: Max Pain 392 ｜ Call Wall 400（+3.1%）（OI 1.7k） ｜ Put Wall 392.5（+1.2%）（OI 1.6k）
量化解读： 存量 Call 重｜ATM IV 38.4%｜历史 Rank 47%（近端代理）｜IV/RV 1.33×（近似）｜净 delta 敞口 正 47,460 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-31/TSLA_morning.json