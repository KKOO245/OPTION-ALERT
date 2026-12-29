# 期权晨报 2026-12-29（快照 10:21 ET）

📊 市场环境

SPY $737.48 ｜ QQQ $678.43
VIX 15.54 ↑0.7%（5D -8.6%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 51.4（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-29 15:20） ｜ ΔOI 口径：基准重建（中间有数据缺口，ΔOI 不计算）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览: 今日无重点项（机械检查 highlight_v1）


## QQQ---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
QQQ  昨收 678.67 → 今开 676.47（-0.3%） | 较昨收变动（含盘初走势） ｜ 今日高 679.32 ｜ 低 676.38

Options: P/C成交量 0.64 | OI比 1.34 | ATM IV 17.1% | Skew 0.7pp | Term 1.07 | ExpMove ±0.8%（近端） | Rank 39%
量化视角： IV 中性（Rank 39%）｜期限结构正常（Term 1.07）｜保护溢价薄（Skew 0.7pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.64×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 1.34×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Put-dominant
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 87% ｜ P/C OI(近端) 24%
量化视角的组合解读： Gamma 异常偏正（GEX 分位 87%）｜近端持仓结构中性（P/C OI 分位 24%）——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-30（1D）±0.8% ｜ 12-31（2D）±1.1% ｜ 01-04（6D）±1.4% ｜ 01-05（7D）±1.6%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 428,429,036 | GEX Change vs 上次快照 94,180,803 | Flip: Primary Flip: 672.64（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 97%（带内） ｜ IV 有效性: VALID 2581 / LOW 562 / INVALID 3067
结构观察区: Primary Flip 672.64（全链重定价，覆盖 97%）
最近结构参考: Flip 673（现价高于该位 0.8%）
量化视角： 正 Gamma（4.28亿，历史分位偏正区，比 87% 的交易日更正）｜正 Gamma 增强（+9418万）｜现价位于 Flip 上方 0.82%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 673（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 673（全链重定价，覆盖 97%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
🎯 今日到期（0DTE）
存量OI: C 117.1k / P 157.1k，今日成交量: C 453.5k / P 289.2k，平值价格ATM: C $1.29 / P $1.21 ｜ ATM IV 17.1%，预期波动 ±0.4%，Max Pain 673

📆 Forward Expiration Structure

12-30  C N/A / P N/A ｜ Activity N/A ｜ 1D
12-31  C N/A / P N/A ｜ Activity N/A ｜ 2D
01-04  C N/A / P N/A ｜ Activity N/A ｜ 6D
01-05  C N/A / P N/A ｜ Activity N/A ｜ 7D
※ ΔOI 口径：基准重建（中间有数据缺口，ΔOI 不计算） —— 上次可用快照为 2026-12-24，中间缺 2 个交易日；ΔOI 是 3 天累计值而非日环比，不出数

📆 12-30 Forward Structure
存量OI: C 52.3k / P 86.9k，今日变化ΔOI: 不计算（基准重建，见上方口径说明），平值价格ATM: C $2.71 / P $2.52 ｜ ATM IV 16.4%
仓位参考: Max Pain 673 ｜ Call Wall 680（+0.3%，弱）（OI 5.0k） ｜ Put Wall 660（-2.7%）（OI 21.3k）
量化解读： 存量 Put 重｜ATM IV 16.4%｜历史 Rank 39%（近端代理）｜IV/RV 0.56×（近似）｜期限倒挂（近端 IV > 远月）

12-31（Activity LOW）仓位参考: Max Pain 668 ｜ Call Wall 680（+0.3%，弱）（OI 25.6k）

01-04（Activity LOW）仓位参考: Max Pain 674 ｜ Call Wall 688（+1.5%，弱）（OI 7.2k） ｜ Put Wall 660（-2.7%，弱）（OI 2.2k）

01-05（Activity LOW）仓位参考: Max Pain 672 ｜ Call Wall 674（-0.6%）（OI 1.6k） ｜ Put Wall 660（-2.7%）（OI 2.1k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-29/QQQ_morning.json