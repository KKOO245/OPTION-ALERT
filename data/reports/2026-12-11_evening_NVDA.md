# 期权晚报 2026-12-11（快照 21:00 ET）

📊 市场环境

SPY $705.29 ｜ QQQ $640.57
VIX 23.25 ↓11.4%（5D +7.3%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 24.5（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-12 01:04） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-14 124P ΔOI +7,555（距现价 -2.8%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）

📌 周末待办：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull


## NVDA---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
NVDA: 今开 125.33 → 收盘 127.53（+1.8%） ｜ 今日高 128.92 ｜ 低 123.88 ｜ 昨收 125.57 → 收盘 127.53（+1.6%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.49 | OI比 0.47 | ATM IV 48.9% | Skew 1.3pp | Term 1.52 | ExpMove ±3.6%（近端） | Rank 65%
量化视角： IV 中性（Rank 65%）｜期限结构正常偏陡（Term 1.52）｜保护溢价薄（Skew 1.3pp）｜存量 Call 偏重（OI比 0.47）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.49×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.47×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-14（3D）±3.6% ｜ 12-16（5D）±5.8% ｜ 12-18（7D）±0.0% ｜ 12-21（10D）±8.2%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -68,424,675 | GEX Change vs 上次快照 -18,981,611 | Flip: Primary Flip: 131.17（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 1164 / LOW 222 / INVALID 1218
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 131.17（全链重定价，覆盖 100%）
最近结构参考: Flip 131（现价低于该位 2.8%）
量化视角： 负 Gamma（6842万，无历史分位）｜负 Gamma 加深（1898万）｜现价位于 Flip 下方 2.78%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 130（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 131（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 110.0P — Vol 4,752 | 最新价 $3.15 | OI 33818→48957 (ΔOI +15139张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增15139张（+44.8% vs前日OI），连续性待观察（方向未知）
12-18 64.0P — Vol 19,627 | 最新价 $0.02 | OI 5156→18971 (ΔOI +13815张) | ΔOI/Volume 70.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增13815张（+267.9% vs前日OI），连续性待观察（方向未知）
12-18 136.0C — Vol 13,464 | 最新价 $1.66 | OI 3386→15070 (ΔOI +11684张) | ΔOI/Volume 86.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增11684张（+345.1% vs前日OI），连续性待观察（方向未知）
12-18 135.0C — Vol 46,743 | 最新价 $1.90 | OI 14437→24841 (ΔOI +10404张) | ΔOI/Volume 22.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增10404张（+72.1% vs前日OI），连续性待观察（方向未知）
01-15 85.0P — Vol 2,394 | 最新价 $0.58 | OI 14524→24682 (ΔOI +10158张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增10158张（+69.9% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 61,200 张（Put 39,112 / Call 22,088），跨 2 个期限｜有实质成本保护 1 档（权利金 >$1，买/卖方向不可观测）｜远端彩票/名义（3 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-14  C +47.5k / P +25.2k ｜ Activity HIGH ｜ 3D
12-16  C +15.7k / P +9.6k ｜ Activity HIGH ｜ 5D
12-18  C +77.7k / P -125.8k ｜ Activity HIGH ｜ 7D
12-21  C +3.5k / P +2.3k ｜ Activity HIGH ｜ 10D

📆 12-14 Forward Structure
存量OI: C 152.7k / P 71.8k，今日变化ΔOI: C +47.5k / P +25.2k，平值价格ATM: C $2.01 / P $2.54 ｜ ATM IV 48.9%，净 delta 敞口 338k shares
Top ΔOI: P 124 +7,555 ｜ C 127 +3,591 ｜ C 132 +3,536
仓位参考: Max Pain 130 ｜ Call Wall 140（+9.8%，弱）（OI 8.7k） ｜ Put Wall 124（-2.8%，弱）（OI 7.6k）
量化解读： 存量 Call 重｜ATM IV 48.9%｜历史 Rank 65%（近端代理）｜IV/RV 0.39×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 337,510 股

📆 12-16 Forward Structure
存量OI: C 54.1k / P 37.3k，今日变化ΔOI: C +15.7k / P +9.6k，平值价格ATM: C $3.45 / P $3.99 ｜ ATM IV 62.4%，净 delta 敞口 178k shares
Top ΔOI: P 128 +2,548 ｜ C 135 +2,339
仓位参考: Max Pain 130 ｜ Call Wall 135（+5.9%，弱）（OI 4.2k） ｜ Put Wall 125（-2.0%）（OI 6.1k）
量化解读： 存量 Call 重｜ATM IV 62.4%｜历史 Rank 65%（近端代理）｜IV/RV 0.50×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 177,816 股

📆 12-18 Forward Structure
存量OI: C 2052.2k / P 1498.4k，今日变化ΔOI: C +77.7k / P -125.8k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 28.8%，净 delta 敞口 18.9M shares
Top ΔOI: P 200 -37,489 ｜ P 190 -24,539 ｜ P 180 -24,275
仓位参考: Max Pain 147 ｜ Call Wall 130（+1.9%，弱）（OI 42.0k） ｜ Put Wall 120（-5.9%，弱）（OI 72.2k）
量化解读： 存量 Call 重｜ATM IV 28.8%｜历史 Rank 65%（近端代理）｜IV/RV 0.23×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 18,944,021 股

📆 12-21 Forward Structure
存量OI: C 17.9k / P 7.6k，今日变化ΔOI: C +3.5k / P +2.3k，平值价格ATM: C $5.35 / P $5.15 ｜ ATM IV 61.7%，净 delta 敞口 41k shares
Top ΔOI: C 135 +330
仓位参考: Max Pain 130 ｜ Put Wall 120（-5.9%，弱）（OI 1.4k）
量化解读： 存量 Call 重｜ATM IV 61.7%｜历史 Rank 65%（近端代理）｜IV/RV 0.49×（近似）｜净 delta 敞口 正 41,461 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-11/NVDA_evening.json