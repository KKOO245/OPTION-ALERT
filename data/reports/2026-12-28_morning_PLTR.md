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


## PLTR---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
PLTR  昨收 208.16 → 今开 205.43（-1.3%） | 较昨收变动（含盘初走势） ｜ 今日高 206.90 ｜ 低 203.05

Options: P/C成交量 0.65 | OI比 0.50 | ATM IV 42.6% | Skew 2.1pp | Term 1.03 | ExpMove ±3.3%（近端） | Rank 8%
量化视角： IV 历史低位（Rank 8%，期权偏便宜）｜期限结构正常（Term 1.03）｜保护溢价中性（Skew 2.1pp）｜存量 Call 偏重（OI比 0.50）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.65×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.50×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-31（3D）±3.3% ｜ 01-08（11D）±5.6% ｜ 01-15（18D）±7.6% ｜ 01-22（25D）±8.9%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 71,222,027 | GEX Change vs 上次快照 5,348,037 | Flip: Primary Flip: 182.46（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 317 / LOW 116 / INVALID 231
结构观察区: Primary Flip 182.46（全链重定价，覆盖 99%）
Call Wall 210（弱结构｜现价低于该位 1.8%）
最近结构参考: Call Wall 210（现价低于该位 1.8%）
量化视角： 正 Gamma（7122万，无历史分位）｜正 Gamma 增强（+535万）｜现价位于 Flip 上方 12.98%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 195（MaxPain，仅结算参考）；上方 210（Call Wall，弱结构）。
• Gamma 区域：切换参考 182（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
📆 Forward Expiration Structure

12-31  C N/A / P N/A ｜ Activity N/A ｜ 3D
01-08  C N/A / P N/A ｜ Activity N/A ｜ 11D
01-15  C N/A / P N/A ｜ Activity N/A ｜ 18D
01-22  C N/A / P N/A ｜ Activity N/A ｜ 25D
※ ΔOI 口径：基准重建（中间有数据缺口，ΔOI 不计算） —— 上次可用快照为 2026-12-24，中间缺 1 个交易日；ΔOI 是 2 天累计值而非日环比，不出数

📆 12-31 Forward Structure
存量OI: C 76.3k / P 38.3k，今日变化ΔOI: 不计算（基准重建，见上方口径说明），平值价格ATM: C $4.20 / P $2.57 ｜ ATM IV 42.6%
仓位参考: Max Pain 195 ｜ Call Wall 210（+1.9%，弱）（OI 21.5k） ｜ Put Wall 190（-7.8%，弱）（OI 3.3k）
量化解读： 存量 Call 重｜ATM IV 42.6%｜历史 Rank 8%（近端代理）｜IV/RV 0.97×（近似）｜期限倒挂（近端 IV > 远月）

01-08（Activity LOW）仓位参考: Max Pain 190 ｜ Call Wall 215（+4.3%，弱）（OI 2.1k） ｜ Put Wall 195（-5.4%，弱）（OI 1.5k）

01-15（Activity LOW）仓位参考: Max Pain 145 ｜ Call Wall 200（-3.0%，弱）（OI 25.5k）

01-22（Activity LOW）仓位参考: Max Pain 170 ｜ Call Wall 205（-0.6%，弱）（OI 3.1k） ｜ Put Wall 200（-3.0%，弱）（OI 0.5k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-28/PLTR_morning.json