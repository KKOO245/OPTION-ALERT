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
🔴 **Gamma Regime 切换**: NEGATIVE → POSITIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）
🟡 **近现价集中开仓**: 12-14 40C ΔOI +2,408（距现价 +1.7%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-21 35P ΔOI +1,514 占该期限总 OI 14.3%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）

📌 周末待办：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull


## SLV---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SLV: 今开 39.31 → 收盘 39.32（+0.0%） ｜ 今日高 39.49 ｜ 低 38.51 ｜ 昨收 39.27 → 收盘 39.32（+0.1%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.83 | OI比 0.72 | ATM IV 37.2% | Skew 2.8pp | Term 1.29 | ExpMove ±2.7%（近端） | Rank 57%
量化视角： IV 中性（Rank 57%）｜期限结构正常偏陡（Term 1.29）｜保护溢价中性（Skew 2.8pp）｜存量 Call 偏重（OI比 0.72）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.83×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.72×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-14（3D）±2.7% ｜ 12-16（5D）±4.5% ｜ 12-18（7D）±5.8% ｜ 12-21（10D）±6.5%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 22,475,491 | GEX Change vs 上次快照 4,620,884 | Flip: Primary Flip: 38.33（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 833 / LOW 290 / INVALID 585
结构观察区: Primary Flip 38.33（全链重定价，覆盖 100%）
最近结构参考: Flip 38（现价高于该位 2.6%）
量化视角： 正 Gamma（2248万，无历史分位）｜正 Gamma 增强（+462万）｜现价位于 Flip 上方 2.57%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 40（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 38（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 43.5C — Vol 12,175 | 最新价 $0.95 | OI 25156→37160 (ΔOI +12004张) | ΔOI/Volume 98.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增12004张（+47.7% vs前日OI），连续性待观察（方向未知）
01-15 30.0P — Vol 11,342 | 最新价 $0.19 | OI 23984→33444 (ΔOI +9460张) | ΔOI/Volume 83.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9460张（+39.4% vs前日OI），连续性待观察（方向未知）
12-18 45.0C — Vol 2,428 | 最新价 $0.05 | OI 24414→30405 (ΔOI +5991张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5991张（+24.5% vs前日OI），连续性待观察（方向未知）
12-18 44.5C — Vol 185 | 最新价 $0.07 | OI 931→4360 (ΔOI +3429张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3429张（+368.3% vs前日OI），连续性待观察（方向未知）
12-31 38.5C — Vol 6 | 最新价 $2.26 | OI 64→2973 (ΔOI +2909张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2909张（+4545.3% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 33,793 张（Put 9,460 / Call 24,333），跨 3 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-14  C +3.7k / P +1.8k ｜ Activity HIGH ｜ 3D
12-16  C +1.8k / P +1.9k ｜ Activity HIGH ｜ 5D
12-18  C +10.6k / P -14.5k ｜ Activity HIGH ｜ 7D
12-21  C +3.3k / P +3.4k ｜ Activity HIGH ｜ 10D

📆 12-14 Forward Structure
存量OI: C 14.2k / P 10.3k，今日变化ΔOI: C +3.7k / P +1.8k，平值价格ATM: C $0.47 / P $0.60 ｜ ATM IV 37.2%，净 delta 敞口 55k shares
Top ΔOI: C 40 +2,408
仓位参考: Max Pain 40 ｜ Call Wall 40（+1.7%，弱）（OI 2.8k） ｜ Put Wall 40（+1.7%，弱）（OI 0.9k）
量化解读： 存量 Call 重｜ATM IV 37.2%｜历史 Rank 57%（近端代理）｜IV/RV 0.62×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 54,822 股

📆 12-16 Forward Structure
存量OI: C 7.5k / P 7.4k，今日变化ΔOI: C +1.8k / P +1.9k，平值价格ATM: C $0.83 / P $0.93 ｜ ATM IV 47.9%，净 delta 敞口 532 shares
Top ΔOI: P 37 +998 ｜ C 42 +669 ｜ C 43 +499
仓位参考: Max Pain 40 ｜ Call Wall 42（+6.8%，弱）（OI 1.3k） ｜ Put Wall 37（-5.9%，弱）（OI 1.5k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 47.9%｜历史 Rank 57%（近端代理）｜IV/RV 0.79×（近似）｜净 delta 敞口 正 532 股

📆 12-18 Forward Structure
存量OI: C 575.5k / P 228.3k，今日变化ΔOI: C +10.6k / P -14.5k，平值价格ATM: C $1.07 / P $1.22 ｜ ATM IV 51.7%，净 delta 敞口 2.0M shares
Top ΔOI: P 50 -15,143
仓位参考: Max Pain 43 ｜ Call Wall 40（+1.7%，弱）（OI 12.0k） ｜ Put Wall 43（+9.4%，弱）（OI 12.8k）
量化解读： 存量 Call 重｜ATM IV 51.7%｜历史 Rank 57%（近端代理）｜IV/RV 0.86×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 1,978,705 股

📆 12-21 Forward Structure
存量OI: C 6.2k / P 4.4k，今日变化ΔOI: C +3.3k / P +3.4k，平值价格ATM: C $1.22 / P $1.32 ｜ ATM IV 48.1%，净 delta 敞口 -51k shares
Top ΔOI: P 35 +1,514 ｜ C 40 +1,512
仓位参考: Max Pain 40 ｜ Call Wall 42（+6.8%，弱）（OI 1.8k） ｜ Put Wall 35.5（-9.7%，弱）（OI 1.5k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 48.1%｜历史 Rank 57%（近端代理）｜IV/RV 0.80×（近似）｜净 delta 敞口 负 50,511 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-11/SLV_evening.json