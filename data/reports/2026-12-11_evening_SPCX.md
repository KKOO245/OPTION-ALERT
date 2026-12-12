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
🟡 **近现价集中开仓**: 12-14 150C ΔOI +1,238（距现价 +3.6%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-21 139C ΔOI +9,013 占该期限总 OI 58.8%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）

📌 周末待办：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull


## SPCX---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SPCX: 今开 138.66 → 收盘 144.76（+4.4%） ｜ 今日高 145.93 ｜ 低 136.60 ｜ 昨收 139.22 → 收盘 144.76（+4.0%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.62 | OI比 1.34 | ATM IV 44.2% | Skew 3.0pp | Term 1.40 | ExpMove ±3.2%（近端） | Rank 9%
量化视角： IV 历史低位（Rank 9%，期权偏便宜）｜期限结构正常偏陡（Term 1.40）｜保护溢价中性（Skew 3.0pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.62×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 1.34×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 12-14（3D）±3.2% ｜ 12-16（5D）±5.0% ｜ 12-18（7D）±0.0% ｜ 12-21（10D）±8.3%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 79,615,080 | GEX Change vs 上次快照 -71,548,592 | Flip: Primary Flip: 138.02（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 636 / LOW 175 / INVALID 1269
结构观察区: Primary Flip 138.02（全链重定价，覆盖 100%）
Call Wall 150（弱结构｜现价低于该位 3.5%）
最近结构参考: Call Wall 150（现价低于该位 3.5%）
量化视角： 正 Gamma（7962万，无历史分位）｜正 Gamma 减弱（7155万）｜现价位于 Flip 上方 4.88%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 137（MaxPain，仅结算参考）；上方 150（Call Wall，弱结构）。
• Gamma 区域：切换参考 138（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-18 150.0C — Vol 19,766 | 最新价 $2.42 | OI 46230→68323 (ΔOI +22093张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增22093张（+47.8% vs前日OI），连续性待观察（方向未知）
12-24 152.5C — Vol 1,166 | 最新价 $2.83 | OI 282→10086 (ΔOI +9804张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9804张（+3476.6% vs前日OI），连续性待观察（方向未知）
12-21 139.0C — Vol 149 | 最新价 $8.71 | OI 17→9030 (ΔOI +9013张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9013张（+53017.7% vs前日OI），连续性待观察（方向未知）
12-24 140.0P — Vol 1,778 | 最新价 $3.85 | OI 782→6525 (ΔOI +5743张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5743张（+734.4% vs前日OI），连续性待观察（方向未知）
12-24 160.0C — Vol 1,177 | 最新价 $1.10 | OI 2071→6898 (ΔOI +4827张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4827张（+233.1% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 51,480 张（Put 5,743 / Call 45,737），跨 3 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $2M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-14  C +6.2k / P +9.7k ｜ Activity HIGH ｜ 3D
12-16  C +1.8k / P +4.0k ｜ Activity HIGH ｜ 5D
12-18  C +32.4k / P +19.6k ｜ Activity HIGH ｜ 7D
12-21  C +11.9k / P +0.9k ｜ Activity HIGH ｜ 10D

📆 12-14 Forward Structure
存量OI: C 19.4k / P 26.0k，今日变化ΔOI: C +6.2k / P +9.7k，平值价格ATM: C $2.23 / P $2.41 ｜ ATM IV 44.2%，净 delta 敞口 104k shares
Top ΔOI: P 135 +1,772 ｜ C 150 +1,238
仓位参考: Max Pain 137 ｜ Call Wall 150（+3.6%）（OI 3.1k） ｜ Put Wall 135（-6.7%，弱）（OI 2.2k）
量化解读： 存量 Put 重｜ATM IV 44.2%｜历史 Rank 9%（近端代理）｜IV/RV 0.92×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 104,373 股

📆 12-16 Forward Structure
存量OI: C 9.3k / P 9.0k，今日变化ΔOI: C +1.8k / P +4.0k，平值价格ATM: C $3.50 / P $3.78 ｜ ATM IV 53.6%，净 delta 敞口 -7k shares
Top ΔOI: P 138 +550 ｜ P 142 +483
仓位参考: Max Pain 139 ｜ Call Wall 150（+3.6%，弱）（OI 1.0k） ｜ Put Wall 135（-6.7%，弱）（OI 0.7k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 53.6%｜历史 Rank 9%（近端代理）｜IV/RV 1.12×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 6,714 股

📆 12-18 Forward Structure
存量OI: C 589.9k / P 545.5k，今日变化ΔOI: C +32.4k / P +19.6k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 53.3%，净 delta 敞口 974k shares
Top ΔOI: C 150 +22,093 ｜ C 140 +4,159 ｜ P 150 +3,344
仓位参考: Max Pain 140 ｜ Call Wall 150（+3.6%，弱）（OI 68.3k） ｜ Put Wall 134（-7.4%，弱）（OI 37.3k）
量化解读： 存量两侧均衡｜ATM IV 53.3%｜历史 Rank 9%（近端代理）｜IV/RV 1.11×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 973,673 股

📆 12-21 Forward Structure
存量OI: C 13.5k / P 1.9k，今日变化ΔOI: C +11.9k / P +0.9k，平值价格ATM: C $4.90 / P $7.17 ｜ ATM IV 57.4%，净 delta 敞口 741k shares
Top ΔOI: C 139 +9,013 ｜ C 146 +1,373 ｜ C 145 +688
仓位参考: Max Pain 138 ｜ Call Wall 139（-4.0%）（OI 9.0k） ｜ Put Wall 143（-1.2%，弱）（OI 0.2k）
量化解读： 存量 Call 重｜ATM IV 57.4%｜历史 Rank 9%（近端代理）｜IV/RV 1.19×（近似）｜净 delta 敞口 正 741,392 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-11/SPCX_evening.json