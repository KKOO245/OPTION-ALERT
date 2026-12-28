# 期权晨报 2026-12-28（快照 10:21 ET）

📊 市场环境

SPY $737.38 ｜ QQQ $675.85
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


## SPY---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SPY  昨收 740.23 → 今开 736.55（-0.5%） | 较昨收变动（含盘初走势） ｜ 今日高 737.69 ｜ 低 734.78

Options: P/C成交量 1.26 | OI比 0.85 | ATM IV 13.7% | Skew 1.3pp | Term 0.98 | ExpMove ±0.6%（近端） | Rank 52%
量化视角： IV 中性（Rank 52%）｜期限结构正常（Term 0.98）｜保护溢价薄（Skew 1.3pp）｜当日成交偏 Put（P/C量 1.26）——观察点，非方向信号
   ⇒ Put/Call Volume: 1.26×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 0.85×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量接近均衡
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 78% ｜ P/C OI(近端) 1%
量化视角的组合解读： Gamma 异常偏正（GEX 分位 78%）｜近端持仓极端 Call 重（P/C OI 分位 1%，历史极低区）｜⚠️ 需重点观察：持仓极端 + Gamma 异常侧组合——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-29（1D）±0.6% ｜ 12-30（2D）±0.8% ｜ 12-31（3D）±1.0% ｜ 01-04（7D）±1.2%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 1,100,575,112 | GEX Change vs 上次快照 -555,014,739 | Flip: Primary Flip: 729.35（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 96%（带内） ｜ IV 有效性: VALID 2502 / LOW 567 / INVALID 3235
结构观察区: Primary Flip 729.35（全链重定价，覆盖 96%）
Call Wall 750（现价低于该位 1.9%）
最近结构参考: Flip 729（现价高于该位 0.9%）
量化视角： 正 Gamma（11.01亿，历史分位偏正区，比 78% 的交易日更正）｜正 Gamma 减弱（5.55亿）｜现价位于 Flip 上方 0.90%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 732（MaxPain，仅结算参考）；上方 750（Call Wall）。
• Gamma 区域：切换参考 729（全链重定价，覆盖 96%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
🎯 今日到期（0DTE）
存量OI: C 226.8k / P 193.4k，今日成交量: C 505.6k / P 635.1k，平值价格ATM: C $1.06 / P $1.12 ｜ ATM IV 13.7%，预期波动 ±0.3%，Max Pain 732

📆 Forward Expiration Structure

12-29  C N/A / P N/A ｜ Activity N/A ｜ 1D
12-30  C N/A / P N/A ｜ Activity N/A ｜ 2D
12-31  C N/A / P N/A ｜ Activity N/A ｜ 3D
01-04  C N/A / P N/A ｜ Activity N/A ｜ 7D
※ ΔOI 口径：基准重建（中间有数据缺口，ΔOI 不计算） —— 上次可用快照为 2026-12-24，中间缺 1 个交易日；ΔOI 是 2 天累计值而非日环比，不出数

📆 12-29 Forward Structure
存量OI: C 101.8k / P 79.5k，今日变化ΔOI: 不计算（基准重建，见上方口径说明），平值价格ATM: C $2.20 / P $2.16 ｜ ATM IV 12.6%
仓位参考: Max Pain 728 ｜ Call Wall 741（+0.7%）（OI 11.4k） ｜ Put Wall 724（-1.6%，弱）（OI 3.5k）
量化解读： 存量 Call 重｜ATM IV 12.6%｜历史 Rank 52%（近端代理）｜IV/RV 0.56×（近似）｜期限倒挂（近端 IV > 远月）

12-30（Activity LOW）仓位参考: Max Pain 731 ｜ Call Wall 747（+1.5%，弱）（OI 4.7k） ｜ Put Wall 737（+0.1%，弱）（OI 6.2k）

12-31（Activity LOW）仓位参考: Max Pain 727 ｜ Call Wall 745（+1.2%，弱）（OI 68.7k） ｜ Put Wall 720（-2.2%，弱）（OI 29.8k）

01-04（Activity LOW）仓位参考: Max Pain 734 ｜ Call Wall 750（+1.9%，弱）（OI 9.7k） ｜ Put Wall 729（-0.9%，弱）（OI 6.0k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-28/SPY_morning.json