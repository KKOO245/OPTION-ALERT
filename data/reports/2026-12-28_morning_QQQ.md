# 期权晨报 2026-12-28（快照 10:21 ET）

📊 市场环境

SPY $737.38 ｜ QQQ $675.83
VIX 16.63 ↑12.2%（5D -4.4%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 51.8（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-28 15:20） ｜ ΔOI 口径：基准重建（中间有数据缺口，ΔOI 不计算）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🔴 **Vol Regime 升档**: LOW → NORMAL（vol_regime_v1）
   ⇒ 波动环境升档仅作环境标签，不判方向、不参与 Gate


## QQQ---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
QQQ  昨收 680.84 → 今开 676.04（-0.7%） | 较昨收变动（含盘初走势） ｜ 今日高 677.30 ｜ 低 672.19

Options: P/C成交量 1.37 | OI比 1.61 | ATM IV 20.2% | Skew 1.7pp | Term 0.96 | ExpMove ±0.8%（近端） | Rank 56%
量化视角： IV 中性（Rank 56%）｜期限结构正常（Term 0.96）｜保护溢价薄（Skew 1.7pp）｜当日成交偏 Put（P/C量 1.37）——观察点，非方向信号
   ⇒ Put/Call Volume: 1.37×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 1.61×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量Put-dominant
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 62% ｜ P/C OI(近端) 49%
量化视角的组合解读： Gamma 处于历史中位（GEX 分位 62%）｜近端持仓结构中性（P/C OI 分位 49%）——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-29（1D）±0.8% ｜ 12-30（2D）±1.2% ｜ 12-31（3D）±0.0% ｜ 01-04（7D）±1.8%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 105,327,069 | GEX Change vs 上次快照 -436,545,027 | Flip: Primary Flip: 673.08（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 96%（带内） ｜ IV 有效性: VALID 2436 / LOW 540 / INVALID 3052
结构观察区: Primary Flip 673.08（全链重定价，覆盖 96%）
最近结构参考: Flip 673（现价高于该位 0.3%）
量化视角： 正 Gamma（1.05亿，历史分位 62%，中性区）｜正 Gamma 减弱（4.37亿）｜现价位于 Flip 上方 0.28%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 677（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 673（全链重定价，覆盖 96%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
🎯 今日到期（0DTE）
存量OI: C 109.6k / P 176.9k，今日成交量: C 327.6k / P 448.8k，平值价格ATM: C $1.39 / P $1.56 ｜ ATM IV 20.2%，预期波动 ±0.4%，Max Pain 677

📆 Forward Expiration Structure

12-29  C N/A / P N/A ｜ Activity N/A ｜ 1D
12-30  C N/A / P N/A ｜ Activity N/A ｜ 2D
12-31  C N/A / P N/A ｜ Activity N/A ｜ 3D
01-04  C N/A / P N/A ｜ Activity N/A ｜ 7D
※ ΔOI 口径：基准重建（中间有数据缺口，ΔOI 不计算） —— 上次可用快照为 2026-12-24，中间缺 1 个交易日；ΔOI 是 2 天累计值而非日环比，不出数

📆 12-29 Forward Structure
存量OI: C 58.3k / P 91.8k，今日变化ΔOI: 不计算（基准重建，见上方口径说明），平值价格ATM: C $2.87 / P $2.86 ｜ ATM IV 18.3%
仓位参考: Max Pain 670 ｜ Call Wall 670（-0.7%）（OI 18.3k） ｜ Put Wall 665（-1.5%）（OI 21.5k）
量化解读： 存量 Put 重｜ATM IV 18.3%｜历史 Rank 56%（近端代理）｜IV/RV 0.59×（近似）｜期限倒挂（近端 IV > 远月）

12-30（Activity LOW）仓位参考: Max Pain 671 ｜ Call Wall 695（+3.0%，弱）（OI 3.6k） ｜ Put Wall 660（-2.2%，弱）（OI 2.6k）

12-31（Activity LOW）仓位参考: Max Pain 666 ｜ Call Wall 680（+0.7%，弱）（OI 21.4k）

01-04（Activity LOW）仓位参考: Max Pain 671 ｜ Call Wall 688（+1.9%，弱）（OI 7.2k） ｜ Put Wall 660（-2.2%，弱）（OI 1.9k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-28/QQQ_morning.json