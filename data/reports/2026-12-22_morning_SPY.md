# 期权晨报 2026-12-22（快照 10:20 ET）

📊 市场环境

SPY $728.78 ｜ QQQ $669.19
VIX 17.99 ↑5.8%（5D -29.2%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 44.1（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-22 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-23 08:30　【高】Personal Spending MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】PCE 物价 Price Index MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】Personal Income MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.7
- 周三 12-23 08:30　【高】GDP 增速 Rate QoQ Final　预测 4.3 ｜ 实际 待公布 ｜ 前值 2.2
- 周三 12-23 08:30　【高】耐用品订单 Orders MoM　预测 -0.6 ｜ 实际 待公布 ｜ 前值 0.2

🔍 重点速览
🟡 **近现价集中开仓**: 12-23 740C ΔOI +10,779（距现价 +1.9%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SPY---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SPY  昨收 731.48 → 今开 728.90（-0.4%） | 较昨收变动（含盘初走势） ｜ 今日高 728.94 ｜ 低 725.87

Options: P/C成交量 1.80 | OI比 0.85 | ATM IV 19.4% | Skew 3.3pp | Term 0.74 | ExpMove ±0.8%（近端） | Rank 78%
量化视角： IV 历史高位（Rank 78%，期权偏贵）｜期限结构倒挂（Term 0.74，近月 IV 高于远月）｜保护溢价中性（Skew 3.3pp）｜当日成交偏 Put（P/C量 1.80）——观察点，非方向信号
   ⇒ Put/Call Volume: 1.80×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 0.85×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量接近均衡
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 66% ｜ P/C OI(近端) 1%
量化视角的组合解读： Gamma 处于历史中位（GEX 分位 66%）｜近端持仓极端 Call 重（P/C OI 分位 1%，历史极低区）——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-23（1D）±0.8% ｜ 12-24（2D）±0.9% ｜ 12-28（6D）±1.2% ｜ 12-29（7D）±1.4%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 486,437,176 | GEX Change vs 上次快照 -282,411,154 | Flip: Primary Flip: 722.67（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 96%（带内） ｜ IV 有效性: VALID 2804 / LOW 581 / INVALID 2831
结构观察区: Primary Flip 722.67（全链重定价，覆盖 96%）
最近结构参考: Flip 723（现价高于该位 0.5%）
量化视角： 正 Gamma（4.86亿，历史分位 66%，中性区）｜正 Gamma 减弱（2.82亿）｜现价位于 Flip 上方 0.54%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 726（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 723（全链重定价，覆盖 96%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-08 765.0C — Vol 87,762 | 最新价 $0.27 | OI 29345→112210 (ΔOI +82865张) | ΔOI/Volume 94.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增82865张（+282.4% vs前日OI），连续性待观察（方向未知）
01-08 750.0C — Vol 85,939 | 最新价 $1.85 | OI 52932→134711 (ΔOI +81779张) | ΔOI/Volume 95.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增81779张（+154.5% vs前日OI），连续性待观察（方向未知）
12-31 755.0C — Vol 61,085 | 最新价 $0.24 | OI 5512→60676 (ΔOI +55164张) | ΔOI/Volume 90.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增55164张（+1000.8% vs前日OI），连续性待观察（方向未知）
12-31 745.0C — Vol 67,137 | 最新价 $1.41 | OI 13723→66615 (ΔOI +52892张) | ΔOI/Volume 78.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增52892张（+385.4% vs前日OI），连续性待观察（方向未知）
01-15 755.0C — Vol 30,044 | 最新价 $2.03 | OI 16000→42446 (ΔOI +26446张) | ΔOI/Volume 88.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增26446张（+165.3% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 299,146 张（Put 0 / Call 299,146），跨 3 个期限——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 242.6k / P 207.3k，今日成交量: C 474.6k / P 855.0k，平值价格ATM: C $1.13 / P $1.98 ｜ ATM IV 19.4%，预期波动 ±0.4%，Max Pain 726
Top ΔOI: C 740 +16,964 ｜ C 733 +10,348 ｜ P 730 +9,238

📆 Forward Expiration Structure

12-23  C +65.6k / P +36.6k ｜ Activity HIGH ｜ 1D
12-24  C +39.7k / P +36.8k ｜ Activity HIGH ｜ 2D
12-28  C +10.9k / P +12.1k ｜ Activity HIGH ｜ 6D
12-29  C +8.0k / P +6.4k ｜ Activity HIGH ｜ 7D

📆 12-23 Forward Structure
存量OI: C 161.6k / P 114.6k，今日变化ΔOI: C +65.6k / P +36.6k，平值价格ATM: C $2.38 / P $3.13 ｜ ATM IV 16.1%，净 delta 敞口 -1.2M shares
Top ΔOI: C 740 +10,779 ｜ C 742 +8,473 ｜ C 750 +6,807
仓位参考: Max Pain 726 ｜ Call Wall 740（+1.9%，弱）（OI 13.3k） ｜ Put Wall 730（+0.5%，弱）（OI 5.5k）
量化解读： 存量 Call 重｜ATM IV 16.1%｜历史 Rank 78%（近端代理）｜IV/RV 0.71×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 1,158,278 股

📆 12-24 Forward Structure
存量OI: C 324.3k / P 307.3k，今日变化ΔOI: C +39.7k / P +36.8k，平值价格ATM: C $3.08 / P $3.56 ｜ ATM IV 14.8%，净 delta 敞口 -818k shares
Top ΔOI: P 710 +3,870 ｜ P 730 +3,571 ｜ P 667 +3,569
仓位参考: Max Pain 720 ｜ Call Wall 740（+1.9%，弱）（OI 12.4k） ｜ Put Wall 710（-2.3%，弱）（OI 17.1k）
量化解读： 存量两侧均衡｜ATM IV 14.8%｜历史 Rank 78%（近端代理）｜IV/RV 0.66×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 817,711 股

📆 12-28 Forward Structure
存量OI: C 76.5k / P 55.4k，今日变化ΔOI: C +10.9k / P +12.1k，平值价格ATM: C $4.18 / P $4.45 ｜ ATM IV 11.3%，净 delta 敞口 -469k shares
Top ΔOI: P 725 +3,272 ｜ C 725 -2,944 ｜ P 730 +1,719
仓位参考: Max Pain 721 ｜ Call Wall 725（-0.2%）（OI 6.6k） ｜ Put Wall 725（-0.2%，弱）（OI 3.6k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 11.3%｜历史 Rank 78%（近端代理）｜IV/RV 0.50×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 468,798 股

📆 12-29 Forward Structure
存量OI: C 40.8k / P 23.1k，今日变化ΔOI: C +8.0k / P +6.4k，平值价格ATM: C $5.07 / P $5.10 ｜ ATM IV 12.2%，净 delta 敞口 -71k shares
Top ΔOI: C 746 +851 ｜ P 730 +754 ｜ C 780 +695
仓位参考: Max Pain 715 ｜ Call Wall 715（-1.6%，弱）（OI 3.5k） ｜ Put Wall 710（-2.3%，弱）（OI 1.0k）
量化解读： 存量 Call 重｜ATM IV 12.2%｜历史 Rank 78%（近端代理）｜IV/RV 0.54×（近似）｜净 delta 敞口 负 70,780 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-22/SPY_morning.json