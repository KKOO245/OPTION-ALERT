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
🟡 **近现价集中开仓**: 12-31 91C ΔOI +751（距现价 -4.4%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## NBIS---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
NBIS: 今开 95.04 → 收盘 95.17（+0.1%） ｜ 今日高 97.60 ｜ 低 94.52 ｜ 昨收 95.31 → 收盘 95.17（-0.1%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 1.06 | OI比 0.57 | ATM IV 70.3% | Skew 1.1pp | Term 1.19 | ExpMove ±7.8%（近端） | Rank 3%
量化视角： IV 历史低位（Rank 3%，期权偏便宜）｜期限结构正常偏陡（Term 1.19）｜保护溢价薄（Skew 1.1pp）｜存量 Call 偏重（OI比 0.57）——观察点，非方向信号
   ⇒ Put/Call Volume: 1.06×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.57×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-31（7D）±7.8% ｜ 01-08（15D）±12.3% ｜ 01-15（22D）±16.3% ｜ 01-22（29D）±19.4%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 5,574,205 | GEX Change vs 上次快照 -6,110,702 | Flip: Primary Flip: 90.60（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 393 / LOW 80 / INVALID 137
结构观察区: Primary Flip 90.60（全链重定价，覆盖 100%）
最近结构参考: Flip 91（现价高于该位 5.0%）
量化视角： 正 Gamma（557万，无历史分位）｜正 Gamma 减弱（611万）｜现价位于 Flip 上方 5.04%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 95（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 91（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 110.0C — Vol 1,281 | 最新价 $0.36 | OI 2293→5129 (ΔOI +2836张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2836张（+123.7% vs前日OI），连续性待观察（方向未知）
01-15 103.0C — Vol 18 | 最新价 $5.30 | OI 479→2039 (ΔOI +1560张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1560张（+325.7% vs前日OI），连续性待观察（方向未知）
01-15 104.0C — Vol 232 | 最新价 $5.20 | OI 204→1412 (ΔOI +1208张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1208张（+592.2% vs前日OI），连续性待观察（方向未知）
01-15 95.0C — Vol 675 | 最新价 $7.87 | OI 4142→5077 (ΔOI +935张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增935张（+22.6% vs前日OI），连续性待观察（方向未知）
12-31 91.0C — Vol 766 | 最新价 $6.05 | OI 16→767 (ΔOI +751张) | ΔOI/Volume 98.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增751张（+4693.8% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 7,290 张（Put 0 / Call 7,290），跨 2 个期限——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-31  C +5.8k / P +1.9k ｜ Activity HIGH ｜ 7D
01-08  C +1.2k / P +0.2k ｜ Activity HIGH ｜ 15D
01-15  C +5.6k / P -1.3k ｜ Activity HIGH ｜ 22D
01-22  C +0.3k / P +1.3k ｜ Activity HIGH ｜ 29D

📆 12-31 Forward Structure
存量OI: C 43.4k / P 24.8k，今日变化ΔOI: C +5.8k / P +1.9k，平值价格ATM: C $3.75 / P $3.65 ｜ ATM IV 70.3%，净 delta 敞口 131k shares
Top ΔOI: C 110 +2,836 ｜ C 105 -762 ｜ C 91 +751
仓位参考: Max Pain 95 ｜ Call Wall 100（+5.1%，弱）（OI 5.4k） ｜ Put Wall 95（-0.2%，弱）（OI 2.2k）
量化解读： 存量 Call 重｜ATM IV 70.3%｜历史 Rank 3%（近端代理）｜IV/RV 0.59×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 130,755 股

📆 01-08 Forward Structure
存量OI: C 13.3k / P 6.1k，今日变化ΔOI: C +1.2k / P +0.2k，平值价格ATM: C $6.24 / P $5.49 ｜ ATM IV 77.9%，净 delta 敞口 26k shares
Top ΔOI: C 100 +243 ｜ C 101 +232
仓位参考: Max Pain 96 ｜ Call Wall 100（+5.1%，弱）（OI 0.7k） ｜ Put Wall 90（-5.4%，弱）（OI 1.1k）
量化解读： 存量 Call 重｜ATM IV 77.9%｜历史 Rank 3%（近端代理）｜IV/RV 0.65×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 26,289 股

📆 01-15 Forward Structure
存量OI: C 279.1k / P 238.1k，今日变化ΔOI: C +5.6k / P -1.3k，平值价格ATM: C $7.87 / P $7.60 ｜ ATM IV 83.3%，净 delta 敞口 390k shares
Top ΔOI: C 103 +1,560 ｜ C 104 +1,208 ｜ P 165 -1,067
仓位参考: Max Pain 100 ｜ Call Wall 100（+5.1%，弱）（OI 10.8k） ｜ Put Wall 100（+5.1%，弱）（OI 10.2k）
量化解读： 存量两侧均衡｜ATM IV 83.3%｜历史 Rank 3%（近端代理）｜IV/RV 0.70×（近似）｜净 delta 敞口 正 389,778 股

📆 01-22 Forward Structure
存量OI: C 2.8k / P 4.9k，今日变化ΔOI: C +0.3k / P +1.3k，平值价格ATM: C $10.25 / P $8.24 ｜ ATM IV 84.0%，净 delta 敞口 -16k shares
Top ΔOI: P 75 +586 ｜ P 80 +492
仓位参考: Max Pain 100 ｜ Call Wall 100（+5.1%，弱）（OI 0.3k） ｜ Put Wall 100（+5.1%，弱）（OI 0.4k）
量化解读： 存量 Put 重｜ATM IV 84.0%｜历史 Rank 3%（近端代理）｜IV/RV 0.71×（近似）｜净 delta 敞口 负 16,257 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-24/NBIS_evening.json