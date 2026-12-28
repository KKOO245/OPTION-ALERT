# 期权晨报 2026-12-28（快照 10:21 ET）

📊 市场环境

SPY $737.38 ｜ QQQ $675.94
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


## COIN---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
COIN  昨收 101.72 → 今开 97.23（-4.4%） | 较昨收变动（含盘初走势） ｜ 今日高 99.13 ｜ 低 96.86

Options: P/C成交量 1.02 | OI比 0.48 | ATM IV 73.2% | Skew -2.6pp | Term 0.95 | ExpMove ±5.2%（近端） | Rank 39%
量化视角： IV 中性（Rank 39%）｜期限结构正常（Term 0.95）｜Put 保护异常便宜（Skew -2.6pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.48）——观察点，非方向信号
   ⇒ Put/Call Volume: 1.02×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.48×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-31（3D）±5.2% ｜ 01-08（11D）±12.9% ｜ 01-15（18D）±15.6% ｜ 01-22（25D）±14.9%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 15,808,549 | GEX Change vs 上次快照 59,367 | Flip: Primary Flip: 91.73（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 362 / LOW 163 / INVALID 243
结构观察区: Primary Flip 91.73（全链重定价，覆盖 100%）
最近结构参考: Flip 92（现价高于该位 6.3%）
量化视角： 正 Gamma（1581万，无历史分位）｜正 Gamma 增强（+6万）｜现价位于 Flip 上方 6.35%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 96（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 92（全链重定价，覆盖 100%）。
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
存量OI: C 65.4k / P 31.2k，今日变化ΔOI: 不计算（基准重建，见上方口径说明），平值价格ATM: C $2.65 / P $2.40 ｜ ATM IV 73.2%
仓位参考: Max Pain 96 ｜ Call Wall 98（+0.5%，弱）（OI 8.8k） ｜ Put Wall 95（-2.6%，弱）（OI 5.4k）
量化解读： 存量 Call 重｜ATM IV 73.2%｜历史 Rank 39%（近端代理）｜IV/RV 1.12×（近似）｜期限倒挂（近端 IV > 远月）

01-08（Activity LOW）仓位参考: Max Pain 95 ｜ Call Wall 95（-2.6%，弱）（OI 1.5k） ｜ Put Wall 90（-7.7%，弱）（OI 0.6k）

01-15（Activity LOW）仓位参考: Max Pain 110 ｜ Call Wall 100（+2.5%，弱）（OI 4.0k） ｜ Put Wall 90（-7.7%，弱）（OI 4.5k）

01-22（Activity LOW）仓位参考: Max Pain 100 ｜ Call Wall 105（+7.6%，弱）（OI 1.2k） ｜ Put Wall 90（-7.7%，弱）（OI 0.8k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-28/COIN_morning.json