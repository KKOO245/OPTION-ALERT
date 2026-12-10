# 期权晨报 2026-12-10（快照 10:20 ET）

📊 市场环境

SPY $702.34 ｜ QQQ $632.60
VIX 21.64 ↑4.4%（5D +17.2%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 24.1（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-10 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周四 12-10 08:30　【高】Core Inflation Rate MoM　预测 0.2 ｜ 实际 0.2 ｜ 前值 0.3　✅ 今日已公布
- 周四 12-10 08:30　【高】Core Inflation Rate YoY　预测 2.9 ｜ 实际 2.9 ｜ 前值 2.6　✅ 今日已公布
- 周四 12-10 08:30　【高】Inflation Rate MoM　预测 -0.1 ｜ 实际 -0.1 ｜ 前值 0.4　✅ 今日已公布
- 周四 12-10 08:30　【高】Inflation Rate YoY　预测 3.7 ｜ 实际 3.7 ｜ 前值 3.7　✅ 今日已公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-11 142C ΔOI +41,646（距现价 +0.0%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-14 55P ΔOI +5,000 占该期限总 OI 17.0%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## SPCX---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SPCX  昨收 137.98 → 今开 138.60（+0.5%） | 较昨收变动（含盘初走势） ｜ 今日高 143.29 ｜ 低 138.12

Options: P/C成交量 0.37 | OI比 0.67 | ATM IV 50.5% | Skew 2.9pp | Term 1.18 | ExpMove ±0.2%（近端） | Rank 26%
量化视角： IV 中性（Rank 26%）｜期限结构正常偏陡（Term 1.18）｜保护溢价中性（Skew 2.9pp）｜存量 Call 偏重（OI比 0.67）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.37×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.67×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-11（1D）±0.2% ｜ 12-14（4D）±4.4% ｜ 12-16（6D）±6.0% ｜ 12-18（8D）±0.0%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 199,188,651 | GEX Change vs 上次快照 129,348,086 | Flip: Primary Flip: 133.68（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 802 / LOW 216 / INVALID 1452
结构观察区: Primary Flip 133.68（全链重定价，覆盖 100%）
最近结构参考: Flip 134（现价高于该位 6.2%）
量化视角： 正 Gamma（1.99亿，无历史分位）｜正 Gamma 增强（+1.29亿）｜现价位于 Flip 上方 6.21%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 134（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 134（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 142.0C — Vol 48,527 | 最新价 $1.47 | OI 3474→45120 (ΔOI +41646张) | ΔOI/Volume 85.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增41646张（+1198.8% vs前日OI），连续性待观察（方向未知）
12-18 138.0P — Vol 10,093 | 最新价 $5.54 | OI 437→9613 (ΔOI +9176张) | ΔOI/Volume 90.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9176张（+2099.8% vs前日OI），连续性待观察（方向未知）
12-18 150.0C — Vol 19,366 | 最新价 $1.45 | OI 37218→46230 (ΔOI +9012张) | ΔOI/Volume 46.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9012张（+24.2% vs前日OI），连续性待观察（方向未知）
12-11 70.0P — Vol 8,000 | 最新价 $0.01 | OI 39→8039 (ΔOI +8000张) | ΔOI/Volume 100.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8000张（+20512.8% vs前日OI），连续性待观察（方向未知）
12-18 124.0P — Vol 9,896 | 最新价 $1.25 | OI 5369→11702 (ΔOI +6333张) | ΔOI/Volume 64.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6333张（+118.0% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 74,167 张（Put 23,509 / Call 50,658），跨 2 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $6M，买/卖方向不可观测）｜远端彩票/名义（2 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-11  C +61.2k / P +43.6k ｜ Activity HIGH ｜ 1D
12-14  C +2.0k / P +6.6k ｜ Activity HIGH ｜ 4D
12-16  C +1.3k / P +1.2k ｜ Activity HIGH ｜ 6D
12-18  C +19.5k / P +7.6k ｜ Activity HIGH ｜ 8D

📆 12-11 Forward Structure
存量OI: C 272.2k / P 181.9k，今日变化ΔOI: C +61.2k / P +43.6k，平值价格ATM: C $0.35 / P $0.00 ｜ ATM IV 29.0%，净 delta 敞口 2.7M shares
Top ΔOI: C 142 +41,646
仓位参考: Max Pain 134 ｜ Call Wall 145（+2.1%，弱）（OI 48.1k） ｜ Put Wall 130（-8.4%，弱）（OI 11.6k）
量化解读： 存量 Call 重｜ATM IV 29.0%｜历史 Rank 26%（近端代理）｜IV/RV 0.61×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 2,661,820 股

📆 12-14 Forward Structure
存量OI: C 13.2k / P 16.3k，今日变化ΔOI: C +2.0k / P +6.6k，平值价格ATM: C $2.99 / P $3.26 ｜ ATM IV 52.5%，净 delta 敞口 79k shares
Top ΔOI: P 130 -627
仓位参考: Max Pain 133 ｜ Call Wall 150（+5.6%，弱）（OI 1.8k） ｜ Put Wall 130（-8.4%，弱）（OI 1.5k）
量化解读： 存量 Put 重｜ATM IV 52.5%｜历史 Rank 26%（近端代理）｜IV/RV 1.09×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 79,003 股

📆 12-16 Forward Structure
存量OI: C 7.5k / P 4.9k，今日变化ΔOI: C +1.3k / P +1.2k，平值价格ATM: C $4.10 / P $4.36 ｜ ATM IV 56.3%，净 delta 敞口 31k shares
Top ΔOI: P 135 +274 ｜ C 145 +273
仓位参考: Max Pain 135 ｜ Call Wall 150（+5.6%，弱）（OI 0.8k） ｜ Put Wall 135（-4.9%，弱）（OI 0.5k）
量化解读： 存量 Call 重｜ATM IV 56.3%｜历史 Rank 26%（近端代理）｜IV/RV 1.17×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 30,644 股

📆 12-18 Forward Structure
存量OI: C 557.5k / P 525.9k，今日变化ΔOI: C +19.5k / P +7.6k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 82.9%，净 delta 敞口 968k shares
Top ΔOI: P 138 +9,176 ｜ C 150 +9,012 ｜ P 124 +6,333
仓位参考: Max Pain 140 ｜ Call Wall 150（+5.6%，弱）（OI 46.2k） ｜ Put Wall 134（-5.6%，弱）（OI 37.3k）
量化解读： 存量两侧均衡｜ATM IV 82.9%｜历史 Rank 26%（近端代理）｜IV/RV 1.73×（近似）｜净 delta 敞口 正 967,662 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-10/SPCX_morning.json