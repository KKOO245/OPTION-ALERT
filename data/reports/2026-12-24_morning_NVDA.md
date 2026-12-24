# 期权晨报 2026-12-24（快照 10:20 ET）

📊 市场环境

SPY $739.47 ｜ QQQ $682.58
VIX 15.22 ↓2.9%（5D -25.3%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 54.1（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-24 15:21） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-28 137C ΔOI -5,001（距现价 -4.2%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 01-04 140C ΔOI +2,773 占该期限总 OI 10.1%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## NVDA---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
NVDA  昨收 140.81 → 今开 140.03（-0.6%） | 较昨收变动（含盘初走势） ｜ 今日高 143.35 ｜ 低 139.88

Options: P/C成交量 0.29 | OI比 0.53 | ATM IV 44.7% | Skew -20.9pp | Term 1.35 | ExpMove ±2.3%（近端） | Rank 53%
量化视角： IV 中性（Rank 53%）｜期限结构正常偏陡（Term 1.35）｜Put 保护异常便宜（Skew -20.9pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.53）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.29×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.53×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-28（4D）±2.3% ｜ 12-30（6D）±3.8% ｜ 12-31（7D）±0.0% ｜ 01-04（11D）±5.0%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 423,643,943 | GEX Change vs 上次快照 68,527,170 | Flip: Primary Flip: 133.18（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 94%（带内） ｜ IV 有效性: VALID 827 / LOW 339 / INVALID 1572
结构观察区: Primary Flip 133.18（全链重定价，覆盖 94%）
最近结构参考: Flip 133（现价高于该位 7.3%）
量化视角： 正 Gamma（4.24亿，无历史分位）｜正 Gamma 增强（+6853万）｜现价位于 Flip 上方 7.33%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 135（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 133（全链重定价，覆盖 94%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 138.0C — Vol 21,187 | 最新价 $5.20 | OI 3689→19623 (ΔOI +15934张) | ΔOI/Volume 75.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增15934张（+431.9% vs前日OI），连续性待观察（方向未知）
12-31 144.0C — Vol 18,355 | 最新价 $2.26 | OI 1936→17302 (ΔOI +15366张) | ΔOI/Volume 83.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增15366张（+793.7% vs前日OI），连续性待观察（方向未知）
01-08 70.0P — Vol 9,852 | 最新价 $0.02 | OI 1051→10661 (ΔOI +9610张) | ΔOI/Volume 97.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9610张（+914.4% vs前日OI），连续性待观察（方向未知）
12-24 135.0P — Vol 38,690 | 最新价 $0.06 | OI 8969→18435 (ΔOI +9466张) | ΔOI/Volume 24.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9466张（+105.5% vs前日OI），连续性待观察（方向未知）
12-31 140.0C — Vol 28,702 | 最新价 $4.00 | OI 26908→34777 (ΔOI +7869张) | ΔOI/Volume 27.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7869张（+29.2% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 58,245 张（Put 19,076 / Call 39,169），跨 3 个期限｜远端彩票/名义（1 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 573.2k / P 302.2k，今日成交量: C 413.9k / P 119.9k，平值价格ATM: C $0.41 / P $0.59 ｜ ATM IV 44.7%，预期波动 ±0.7%，Max Pain 135
Top ΔOI: C 145 -13,269 ｜ C 139 -12,500 ｜ P 135 +9,466

📆 Forward Expiration Structure

12-28  C +17.0k / P +14.3k ｜ Activity HIGH ｜ 4D
12-30  C +12.1k / P +9.5k ｜ Activity HIGH ｜ 6D
12-31  C +86.4k / P +45.1k ｜ Activity HIGH ｜ 7D
01-04  C +7.2k / P +2.5k ｜ Activity HIGH ｜ 11D

📆 12-28 Forward Structure
存量OI: C 72.5k / P 43.3k，今日变化ΔOI: C +17.0k / P +14.3k，平值价格ATM: C $1.57 / P $1.72 ｜ ATM IV 27.2%，净 delta 敞口 332k shares
Top ΔOI: C 137 -5,001 ｜ C 145 +4,190 ｜ P 135 +3,169
仓位参考: Max Pain 135 ｜ Call Wall 140（-2.1%，弱）（OI 8.9k） ｜ Put Wall 135（-5.6%，弱）（OI 4.8k）
量化解读： 存量 Call 重｜ATM IV 27.2%｜历史 Rank 53%（近端代理）｜IV/RV 0.36×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 332,188 股

📆 12-30 Forward Structure
存量OI: C 45.4k / P 39.2k，今日变化ΔOI: C +12.1k / P +9.5k，平值价格ATM: C $2.61 / P $2.78 ｜ ATM IV 35.8%，净 delta 敞口 400k shares
Top ΔOI: P 138 +2,040 ｜ P 137 +1,723 ｜ C 150 +1,590
仓位参考: Max Pain 136 ｜ Call Wall 140（-2.1%，弱）（OI 5.7k） ｜ Put Wall 137（-4.2%，弱）（OI 4.1k）
量化解读： 存量两侧均衡｜ATM IV 35.8%｜历史 Rank 53%（近端代理）｜IV/RV 0.47×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 399,698 股

📆 12-31 Forward Structure
存量OI: C 541.2k / P 273.4k，今日变化ΔOI: C +86.4k / P +45.1k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 77.0%，净 delta 敞口 4.1M shares
Top ΔOI: C 138 +15,934 ｜ C 144 +15,366 ｜ C 140 +7,869
仓位参考: Max Pain 135 ｜ Call Wall 150（+4.9%，弱）（OI 37.6k） ｜ Put Wall 130（-9.1%，弱）（OI 17.0k）
量化解读： 存量 Call 重｜ATM IV 77.0%｜历史 Rank 53%（近端代理）｜IV/RV 1.01×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 4,125,906 股

📆 01-04 Forward Structure
存量OI: C 20.2k / P 7.3k，今日变化ΔOI: C +7.2k / P +2.5k，平值价格ATM: C $3.60 / P $3.60 ｜ ATM IV 35.5%，净 delta 敞口 298k shares
Top ΔOI: C 140 +2,773 ｜ C 150 +1,308 ｜ C 145 +625
仓位参考: Max Pain 135 ｜ Call Wall 140（-2.1%，弱）（OI 4.1k） ｜ Put Wall 130（-9.1%）（OI 1.8k）
量化解读： 存量 Call 重｜ATM IV 35.5%｜历史 Rank 53%（近端代理）｜IV/RV 0.47×（近似）｜净 delta 敞口 正 297,855 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-24/NVDA_morning.json