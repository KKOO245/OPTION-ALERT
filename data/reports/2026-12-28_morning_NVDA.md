# 期权晨报 2026-12-28（快照 10:21 ET）

📊 市场环境

SPY $737.42 ｜ QQQ $676.08
VIX 16.63 ↑12.2%（5D -4.4%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 51.8（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-28 15:21） ｜ ΔOI 口径：基准重建（中间有数据缺口，ΔOI 不计算）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🔴 **Vol Regime 升档**: LOW → NORMAL（vol_regime_v1）
   ⇒ 波动环境升档仅作环境标签，不判方向、不参与 Gate


## NVDA---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
NVDA  昨收 141.83 → 今开 138.65（-2.2%） | 较昨收变动（含盘初走势） ｜ 今日高 140.30 ｜ 低 137.71

Options: P/C成交量 0.90 | OI比 0.54 | ATM IV 49.5% | Skew -2.2pp | Term 1.22 | ExpMove ±3.0%（近端） | Rank 66%
量化视角： IV 中性（Rank 66%）｜期限结构正常偏陡（Term 1.22）｜Put 保护异常便宜（Skew -2.2pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.54）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.90×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.54×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-30（2D）±3.0% ｜ 12-31（3D）±0.0% ｜ 01-04（7D）±4.5% ｜ 01-06（9D）±5.9%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 205,386,369 | GEX Change vs 上次快照 -8,337,377 | Flip: Primary Flip: 134.52（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 98%（带内） ｜ IV 有效性: VALID 747 / LOW 308 / INVALID 1577
结构观察区: Primary Flip 134.52（全链重定价，覆盖 98%）
最近结构参考: Flip 135（现价高于该位 3.9%）
量化视角： 正 Gamma（2.05亿，无历史分位）｜正 Gamma 减弱（834万）｜现价位于 Flip 上方 3.91%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 138（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 135（全链重定价，覆盖 98%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
🎯 今日到期（0DTE）
存量OI: C 153.7k / P 82.7k，今日成交量: C 163.1k / P 147.2k，平值价格ATM: C $0.48 / P $1.08 ｜ ATM IV 49.5%，预期波动 ±1.1%，Max Pain 138

📆 Forward Expiration Structure

12-30  C N/A / P N/A ｜ Activity N/A ｜ 2D
12-31  C N/A / P N/A ｜ Activity N/A ｜ 3D
01-04  C N/A / P N/A ｜ Activity N/A ｜ 7D
01-06  C N/A / P N/A ｜ Activity N/A ｜ 9D
※ ΔOI 口径：基准重建（中间有数据缺口，ΔOI 不计算） —— 上次可用快照为 2026-12-24，中间缺 1 个交易日；ΔOI 是 2 天累计值而非日环比，不出数

📆 12-30 Forward Structure
存量OI: C 56.1k / P 44.7k，今日变化ΔOI: 不计算（基准重建，见上方口径说明），平值价格ATM: C $1.84 / P $2.41 ｜ ATM IV 48.2%
仓位参考: Max Pain 137 ｜ Call Wall 145（+3.7%，弱）（OI 6.2k） ｜ Put Wall 137（-2.0%，弱）（OI 4.6k）
量化解读： 存量 Call 重｜ATM IV 48.2%｜历史 Rank 66%（近端代理）｜IV/RV 0.64×（近似）｜期限倒挂（近端 IV > 远月）

12-31（Activity LOW）仓位参考: Max Pain 135 ｜ Call Wall 145（+3.7%，弱）（OI 54.2k） ｜ Put Wall 130（-7.0%，弱）（OI 17.5k）

01-04（Activity LOW）仓位参考: Max Pain 136 ｜ Call Wall 140（+0.2%，弱）（OI 3.8k） ｜ Put Wall 130（-7.0%）（OI 1.8k）

01-06（Activity LOW）仓位参考: Max Pain 136 ｜ Call Wall 150（+7.3%，弱）（OI 1.4k） ｜ Put Wall 135（-3.4%）（OI 1.7k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-28/NVDA_morning.json