# 期权晨报 2026-12-31（快照 10:20 ET）

📊 市场环境

SPY $724.77 ｜ QQQ $661.41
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
🟡 **近现价集中开仓**: 01-04 140C ΔOI +4,032（距现价 +2.8%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## NVDA---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
NVDA  昨收 136.67 → 今开 135.46（-0.9%） | 较昨收变动（含盘初走势） ｜ 今日高 136.64 ｜ 低 135.18

Options: P/C成交量 0.78 | OI比 0.52 | ATM IV 60.5% | Skew 3.1pp | Term 1.10 | ExpMove ±2.7%（近端） | Rank 80%
量化视角： IV 历史高位（Rank 80%，期权偏贵）｜期限结构正常（Term 1.10）｜保护溢价中性（Skew 3.1pp）｜存量 Call 偏重（OI比 0.52）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.78×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.52×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 01-04（4D）±2.7% ｜ 01-06（6D）±4.8% ｜ 01-08（8D）±0.0% ｜ 01-11（11D）±6.6%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 135,226,591 | GEX Change vs 上次快照 49,708,038 | Flip: Primary Flip: 133.47（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 92%（带内） ｜ IV 有效性: VALID 803 / LOW 268 / INVALID 1485
结构观察区: Primary Flip 133.47（全链重定价，覆盖 92%）
最近结构参考: Flip 133（现价高于该位 2.1%）
量化视角： 正 Gamma（1.35亿，无历史分位）｜正 Gamma 增强（+4971万）｜现价位于 Flip 上方 2.06%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 135（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 133（全链重定价，覆盖 92%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-08 145.0C — Vol 24,340 | 最新价 $1.39 | OI 11484→24527 (ΔOI +13043张) | ΔOI/Volume 53.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增13043张（+113.6% vs前日OI），连续性待观察（方向未知）
01-08 141.0C — Vol 12,103 | 最新价 $2.43 | OI 1424→11814 (ΔOI +10390张) | ΔOI/Volume 85.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增10390张（+729.6% vs前日OI），连续性待观察（方向未知）
12-31 137.0C — Vol 60,361 | 最新价 $1.16 | OI 18552→28287 (ΔOI +9735张) | ΔOI/Volume 16.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9735张（+52.5% vs前日OI），连续性待观察（方向未知）
01-08 70.0P — Vol 9,501 | 最新价 $0.01 | OI 14181→23208 (ΔOI +9027张) | ΔOI/Volume 95.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9027张（+63.7% vs前日OI），连续性待观察（方向未知）
01-08 140.0C — Vol 22,363 | 最新价 $2.81 | OI 14416→23436 (ΔOI +9020张) | ΔOI/Volume 40.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9020张（+62.6% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 51,215 张（Put 9,027 / Call 42,188），跨 2 个期限｜远端彩票/名义（1 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 669.2k / P 345.1k，今日成交量: C 165.1k / P 128.1k，平值价格ATM: C $0.54 / P $0.45 ｜ ATM IV 60.5%，预期波动 ±0.7%，Max Pain 135
Top ΔOI: C 145 -24,174 ｜ C 150 -11,689 ｜ C 137 +9,735

📆 Forward Expiration Structure

01-04  C +23.3k / P +9.0k ｜ Activity HIGH ｜ 4D
01-06  C +14.2k / P +7.3k ｜ Activity HIGH ｜ 6D
01-08  C +43.4k / P +27.3k ｜ Activity HIGH ｜ 8D
01-11  C +2.2k / P +1.2k ｜ Activity HIGH ｜ 11D

📆 01-04 Forward Structure
存量OI: C 76.8k / P 36.2k，今日变化ΔOI: C +23.3k / P +9.0k，平值价格ATM: C $1.97 / P $1.71 ｜ ATM IV 31.1%，净 delta 敞口 203k shares
Top ΔOI: C 140 +4,032 ｜ C 143 +1,977 ｜ C 142 +1,856
仓位参考: Max Pain 137 ｜ Call Wall 140（+2.8%，弱）（OI 11.1k） ｜ Put Wall 135（-0.9%，弱）（OI 3.6k）
量化解读： 存量 Call 重｜ATM IV 31.1%｜历史 Rank 80%（近端代理）｜IV/RV 0.47×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 202,554 股

📆 01-06 Forward Structure
存量OI: C 34.2k / P 17.4k，今日变化ΔOI: C +14.2k / P +7.3k，平值价格ATM: C $3.37 / P $3.14 ｜ ATM IV 45.2%，净 delta 敞口 144k shares
Top ΔOI: C 140 +3,029 ｜ C 145 +1,841 ｜ C 144 +1,191
仓位参考: Max Pain 138 ｜ Call Wall 145（+6.4%，弱）（OI 4.5k） ｜ Put Wall 135（-0.9%）（OI 3.0k）
量化解读： 存量 Call 重｜ATM IV 45.2%｜历史 Rank 80%（近端代理）｜IV/RV 0.68×（近似）｜净 delta 敞口 正 143,991 股

📆 01-08 Forward Structure
存量OI: C 229.4k / P 165.6k，今日变化ΔOI: C +43.4k / P +27.3k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 58.6%，净 delta 敞口 897k shares
Top ΔOI: C 145 +13,043 ｜ C 141 +10,390
仓位参考: Max Pain 135 ｜ Call Wall 145（+6.4%，弱）（OI 24.5k） ｜ Put Wall 130（-4.6%，弱）（OI 7.6k）
量化解读： 存量 Call 重｜ATM IV 58.6%｜历史 Rank 80%（近端代理）｜IV/RV 0.88×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 897,311 股

📆 01-11 Forward Structure
存量OI: C 5.6k / P 2.8k，今日变化ΔOI: C +2.2k / P +1.2k，平值价格ATM: C $4.70 / P $4.32 ｜ ATM IV 46.6%，净 delta 敞口 23k shares
Top ΔOI: P 130 +386 ｜ C 140 +252
仓位参考: Max Pain 135 ｜ Call Wall 140（+2.8%，弱）（OI 0.6k） ｜ Put Wall 130（-4.6%）（OI 0.9k）
量化解读： 存量 Call 重｜ATM IV 46.6%｜历史 Rank 80%（近端代理）｜IV/RV 0.70×（近似）｜净 delta 敞口 正 22,696 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-31/NVDA_morning.json