# 期权晚报 2026-12-29（快照 16:40 ET）

📊 市场环境

SPY $736.27 ｜ QQQ $674.72
VIX 15.55 ↑0.8%（5D -8.5%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 49.2（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-29 21:39） ｜ ΔOI 口径：基准重建（中间有数据缺口，ΔOI 不计算）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览: 今日无重点项（机械检查 highlight_v1）


## QQQ---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
QQQ: 今开 676.47 → 收盘 674.72（-0.3%） ｜ 今日高 679.33 ｜ 低 673.29 ｜ 昨收 678.67 → 收盘 674.72（-0.6%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.82 | OI比 1.34 | ATM IV 11.5% | Skew 2.9pp | Term 1.65 | ExpMove ±0.7%（近端） | Rank 13%
量化视角： IV 历史低位（Rank 13%，期权偏便宜）｜期限结构正常偏陡（Term 1.65）｜保护溢价中性（Skew 2.9pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.82×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 1.34×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Put-dominant
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 70% ｜ P/C OI(近端) 24%
量化视角的组合解读： Gamma 处于历史中位（GEX 分位 70%）｜近端持仓结构中性（P/C OI 分位 24%）——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-30（1D）±0.7% ｜ 12-31（2D）±0.0% ｜ 01-04（6D）±1.4% ｜ 01-05（7D）±1.6%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 191,800,065 | GEX Change vs 上次快照 -236,628,971 | Flip: Primary Flip: 671.51（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 93%（带内） ｜ IV 有效性: VALID 2426 / LOW 638 / INVALID 3146
结构观察区: Primary Flip 671.51（全链重定价，覆盖 93%）
最近结构参考: Flip 672（现价高于该位 0.5%）
量化视角： 正 Gamma（1.92亿，历史分位 70%，中性区）｜正 Gamma 减弱（2.37亿）｜现价位于 Flip 上方 0.48%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 673（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 672（全链重定价，覆盖 93%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-30  C N/A / P N/A ｜ Activity N/A ｜ 1D
12-31  C N/A / P N/A ｜ Activity N/A ｜ 2D
01-04  C N/A / P N/A ｜ Activity N/A ｜ 6D
01-05  C N/A / P N/A ｜ Activity N/A ｜ 7D
※ ΔOI 口径：基准重建（中间有数据缺口，ΔOI 不计算） —— 上次可用快照为 2026-12-24，中间缺 2 个交易日；ΔOI 是 3 天累计值而非日环比，不出数

📆 12-30 Forward Structure
存量OI: C 52.3k / P 86.9k，今日变化ΔOI: 不计算（基准重建，见上方口径说明），平值价格ATM: C $2.00 / P $2.68 ｜ ATM IV 16.4%
仓位参考: Max Pain 673 ｜ Call Wall 680（+0.8%，弱）（OI 5.0k） ｜ Put Wall 660（-2.2%）（OI 21.3k）
量化解读： 存量 Put 重｜ATM IV 16.4%｜历史 Rank 13%（近端代理）｜IV/RV 0.56×（近似）｜期限倒挂（近端 IV > 远月）

12-31（Activity LOW）仓位参考: Max Pain 668 ｜ Call Wall 680（+0.8%，弱）（OI 25.6k）

01-04（Activity LOW）仓位参考: Max Pain 674 ｜ Call Wall 688（+2.0%，弱）（OI 7.2k） ｜ Put Wall 660（-2.2%，弱）（OI 2.2k）

01-05（Activity LOW）仓位参考: Max Pain 672 ｜ Call Wall 674（-0.1%）（OI 1.6k） ｜ Put Wall 660（-2.2%）（OI 2.1k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-29/QQQ_evening.json