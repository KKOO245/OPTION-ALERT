# 期权晨报 2026-12-28（快照 10:21 ET）

📊 市场环境

SPY $737.42 ｜ QQQ $676.04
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


## SPCX---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SPCX  昨收 155.15 → 今开 155.30（+0.1%） | 较昨收变动（含盘初走势） ｜ 今日高 156.75 ｜ 低 152.48

Options: P/C成交量 0.43 | OI比 1.01 | ATM IV 51.6% | Skew 1.3pp | Term 1.21 | ExpMove ±2.7%（近端） | Rank 30%
量化视角： IV 中性（Rank 30%）｜期限结构正常偏陡（Term 1.21）｜保护溢价薄（Skew 1.3pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.43×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 1.01×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-30（2D）±2.7% ｜ 12-31（3D）±0.0% ｜ 01-04（7D）±3.8% ｜ 01-06（9D）±4.9%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 85,506,781 | GEX Change vs 上次快照 -25,180,950 | Flip: Primary Flip: 147.36（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 97%（带内） ｜ IV 有效性: VALID 578 / LOW 219 / INVALID 1545
结构观察区: Primary Flip 147.36（全链重定价，覆盖 97%）
Call Wall 160（弱结构｜现价低于该位 4.4%）
最近结构参考: Flip 147（现价高于该位 3.8%）
量化视角： 正 Gamma（8551万，无历史分位）｜正 Gamma 减弱（2518万）｜现价位于 Flip 上方 3.84%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 152（MaxPain，仅结算参考）；上方 160（Call Wall，弱结构）。
• Gamma 区域：切换参考 147（全链重定价，覆盖 97%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
🎯 今日到期（0DTE）
存量OI: C 47.9k / P 48.4k，今日成交量: C 62.2k / P 26.6k，平值价格ATM: C $1.08 / P $0.66 ｜ ATM IV 51.6%，预期波动 ±1.1%，Max Pain 152

📆 Forward Expiration Structure

12-30  C N/A / P N/A ｜ Activity N/A ｜ 2D
12-31  C N/A / P N/A ｜ Activity N/A ｜ 3D
01-04  C N/A / P N/A ｜ Activity N/A ｜ 7D
01-06  C N/A / P N/A ｜ Activity N/A ｜ 9D
※ ΔOI 口径：基准重建（中间有数据缺口，ΔOI 不计算） —— 上次可用快照为 2026-12-24，中间缺 1 个交易日；ΔOI 是 2 天累计值而非日环比，不出数

📆 12-30 Forward Structure
存量OI: C 16.5k / P 8.2k，今日变化ΔOI: 不计算（基准重建，见上方口径说明），平值价格ATM: C $2.37 / P $1.76 ｜ ATM IV 41.1%
仓位参考: Max Pain 152 ｜ Call Wall 160（+4.6%，弱）（OI 2.9k） ｜ Put Wall 150（-2.0%，弱）（OI 1.0k）
量化解读： 存量 Call 重｜ATM IV 41.1%｜历史 Rank 30%（近端代理）｜IV/RV 1.15×（近似）｜期限倒挂（近端 IV > 远月）

12-31（Activity LOW）仓位参考: Max Pain 148 ｜ Call Wall 150（-2.0%，弱）（OI 16.0k） ｜ Put Wall 155（+1.3%，弱）（OI 12.2k）

01-04（Activity LOW）仓位参考: Max Pain 152 ｜ Call Wall 160（+4.6%，弱）（OI 1.2k） ｜ Put Wall 150（-2.0%，弱）（OI 0.6k）

01-06（Activity LOW）仓位参考: Max Pain 155 ｜ Call Wall 160（+4.6%）（OI 0.9k） ｜ Put Wall 155（+1.3%）（OI 0.3k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-28/SPCX_morning.json