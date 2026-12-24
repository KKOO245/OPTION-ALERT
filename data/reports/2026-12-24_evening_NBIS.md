# 期权晚报 2026-12-24（快照 16:40 ET）

📊 市场环境

SPY $740.23 ｜ QQQ $680.84
VIX 14.82 ↓5.5%（5D -27.3%） ｜ Vol Regime: LOW
CNN 恐惧贪婪 54.3（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-24 21:40） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-31 91C ΔOI +751（距现价 -4.4%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## NBIS---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
NBIS: 今开 95.04 → 收盘 95.17（+0.1%） ｜ 今日高 97.60 ｜ 低 94.52 ｜ 昨收 95.31 → 收盘 95.17（-0.1%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.52 | OI比 0.57 | ATM IV 62.6% | Skew 20.2pp | Term 1.34 | ExpMove ±7.8%（近端） | Rank 1%
量化视角： IV 历史低位（Rank 1%，期权偏便宜）｜期限结构正常偏陡（Term 1.34）｜保护溢价显著（Skew 20.2pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.57）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.52×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.57×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-31（7D）±7.8% ｜ 01-08（15D）±12.3% ｜ 01-15（22D）±16.3% ｜ 01-22（29D）±19.4%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 8,378,847 | GEX Change vs 上次快照 -3,306,060 | Flip: Primary Flip: 90.06（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 88%（带内） ｜ IV 有效性: VALID 407 / LOW 113 / INVALID 294
结构观察区: Primary Flip 90.06（全链重定价，覆盖 88%）
Call Wall 100（弱结构｜现价低于该位 4.8%）
最近结构参考: Call Wall 100（现价低于该位 4.8%）
量化视角： 正 Gamma（838万，无历史分位）｜正 Gamma 减弱（331万）｜现价位于 Flip 上方 5.68%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 97（MaxPain，仅结算参考） / 100（Call Wall，弱结构）。
• Gamma 区域：切换参考 90（全链重定价，覆盖 88%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 105.0C — Vol 1,902 | 最新价 $1.27 | OI 2400→5817 (ΔOI +3417张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3417张（+142.4% vs前日OI），连续性待观察（方向未知）
12-31 95.0C — Vol 2,878 | 最新价 $4.51 | OI 621→2010 (ΔOI +1389张) | ΔOI/Volume 48.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1389张（+223.7% vs前日OI），连续性待观察（方向未知）
量化视角： 2 个事件合计 ΔOI ≈ 4,806 张（Put 0 / Call 4,806），跨 1 个期限——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-31  C +5.8k / P +1.9k ｜ Activity HIGH ｜ 7D
01-08  C +1.2k / P +0.2k ｜ Activity HIGH ｜ 15D
01-15  C +5.6k / P -1.3k ｜ Activity HIGH ｜ 22D
01-22  C +0.3k / P +1.3k ｜ Activity HIGH ｜ 29D

📆 12-31 Forward Structure
存量OI: C 43.4k / P 24.8k，今日变化ΔOI: C +5.8k / P +1.9k，平值价格ATM: C $3.75 / P $3.65 ｜ ATM IV 70.3%，净 delta 敞口 131k shares
Top ΔOI: C 110 +2,836 ｜ C 105 -762 ｜ C 91 +751
仓位参考: Max Pain 95 ｜ Call Wall 100（+5.1%，弱）（OI 5.4k） ｜ Put Wall 95（-0.2%，弱）（OI 2.2k）
量化解读： 存量 Call 重｜ATM IV 70.3%｜历史 Rank 1%（近端代理）｜IV/RV 0.59×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 130,755 股

📆 01-08 Forward Structure
存量OI: C 13.3k / P 6.1k，今日变化ΔOI: C +1.2k / P +0.2k，平值价格ATM: C $6.24 / P $5.49 ｜ ATM IV 77.9%，净 delta 敞口 26k shares
Top ΔOI: C 100 +243 ｜ C 101 +232
仓位参考: Max Pain 96 ｜ Call Wall 100（+5.1%，弱）（OI 0.7k） ｜ Put Wall 90（-5.4%，弱）（OI 1.1k）
量化解读： 存量 Call 重｜ATM IV 77.9%｜历史 Rank 1%（近端代理）｜IV/RV 0.65×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 26,289 股

📆 01-15 Forward Structure
存量OI: C 279.1k / P 238.1k，今日变化ΔOI: C +5.6k / P -1.3k，平值价格ATM: C $7.87 / P $7.60 ｜ ATM IV 83.3%，净 delta 敞口 390k shares
Top ΔOI: C 103 +1,560 ｜ C 104 +1,208 ｜ P 165 -1,067
仓位参考: Max Pain 100 ｜ Call Wall 100（+5.1%，弱）（OI 10.8k） ｜ Put Wall 100（+5.1%，弱）（OI 10.2k）
量化解读： 存量两侧均衡｜ATM IV 83.3%｜历史 Rank 1%（近端代理）｜IV/RV 0.70×（近似）｜净 delta 敞口 正 389,778 股

📆 01-22 Forward Structure
存量OI: C 2.8k / P 4.9k，今日变化ΔOI: C +0.3k / P +1.3k，平值价格ATM: C $10.25 / P $8.24 ｜ ATM IV 84.0%，净 delta 敞口 -16k shares
Top ΔOI: P 75 +586 ｜ P 80 +492
仓位参考: Max Pain 100 ｜ Call Wall 100（+5.1%，弱）（OI 0.3k） ｜ Put Wall 100（+5.1%，弱）（OI 0.4k）
量化解读： 存量 Put 重｜ATM IV 84.0%｜历史 Rank 1%（近端代理）｜IV/RV 0.71×（近似）｜净 delta 敞口 负 16,257 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-24/NBIS_evening.json