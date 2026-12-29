# 期权晨报 2026-12-29（快照 10:21 ET）

📊 市场环境

SPY $737.48 ｜ QQQ $678.41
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


## SPY---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SPY  昨收 738.58 → 今开 737.67（-0.1%） | 较昨收变动（含盘初走势） ｜ 今日高 738.67 ｜ 低 736.92

Options: P/C成交量 0.65 | OI比 0.78 | ATM IV 11.1% | Skew 0.3pp | Term 1.14 | ExpMove ±0.5%（近端） | Rank 32%
量化视角： IV 中性（Rank 32%）｜期限结构正常（Term 1.14）｜保护溢价薄（Skew 0.3pp）｜存量 Call 偏重（OI比 0.78）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.65×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.78×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 87% ｜ P/C OI(近端) 0%
量化视角的组合解读： Gamma 异常偏正（GEX 分位 87%）｜近端持仓极端 Call 重（P/C OI 分位 0%，历史极低区）｜⚠️ 需重点观察：持仓极端 + Gamma 异常侧组合——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-30（1D）±0.5% ｜ 12-31（2D）±0.8% ｜ 01-04（6D）±1.0% ｜ 01-05（7D）±1.1%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 1,741,961,354 | GEX Change vs 上次快照 402,622,081 | Flip: Primary Flip: 731.58（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 95%（带内） ｜ IV 有效性: VALID 2651 / LOW 669 / INVALID 3216
结构观察区: Primary Flip 731.58（全链重定价，覆盖 95%）
Call Wall 750（现价低于该位 1.6%）
最近结构参考: Flip 732（现价高于该位 0.9%）
量化视角： 正 Gamma（17.42亿，历史分位偏正区，比 87% 的交易日更正）｜正 Gamma 增强（+4.03亿）｜现价位于 Flip 上方 0.90%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 735（MaxPain，仅结算参考）；上方 750（Call Wall）。
• Gamma 区域：切换参考 732（全链重定价，覆盖 95%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
🎯 今日到期（0DTE）
存量OI: C 238.8k / P 185.7k，今日成交量: C 631.3k / P 409.1k，平值价格ATM: C $0.96 / P $0.81 ｜ ATM IV 11.1%，预期波动 ±0.2%，Max Pain 735

📆 Forward Expiration Structure

12-30  C N/A / P N/A ｜ Activity N/A ｜ 1D
12-31  C N/A / P N/A ｜ Activity N/A ｜ 2D
01-04  C N/A / P N/A ｜ Activity N/A ｜ 6D
01-05  C N/A / P N/A ｜ Activity N/A ｜ 7D
※ ΔOI 口径：基准重建（中间有数据缺口，ΔOI 不计算） —— 上次可用快照为 2026-12-24，中间缺 2 个交易日；ΔOI 是 3 天累计值而非日环比，不出数

📆 12-30 Forward Structure
存量OI: C 139.8k / P 94.5k，今日变化ΔOI: 不计算（基准重建，见上方口径说明），平值价格ATM: C $2.05 / P $1.81 ｜ ATM IV 11.1%
仓位参考: Max Pain 732 ｜ Call Wall 745（+0.9%，弱）（OI 7.9k） ｜ Put Wall 729（-1.2%，弱）（OI 5.1k）
量化解读： 存量 Call 重｜ATM IV 11.1%｜历史 Rank 32%（近端代理）｜IV/RV 0.51×（近似）｜期限倒挂（近端 IV > 远月）

12-31（Activity LOW）仓位参考: Max Pain 729 ｜ Call Wall 745（+0.9%，弱）（OI 73.2k） ｜ Put Wall 730（-1.1%，弱）（OI 33.1k）

01-04（Activity LOW）仓位参考: Max Pain 735 ｜ Call Wall 750（+1.6%）（OI 11.3k） ｜ Put Wall 730（-1.1%，弱）（OI 7.2k）

01-05（Activity LOW）仓位参考: Max Pain 734 ｜ Call Wall 730（-1.1%，弱）（OI 2.4k） ｜ Put Wall 729（-1.2%，弱）（OI 4.7k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-29/SPY_morning.json