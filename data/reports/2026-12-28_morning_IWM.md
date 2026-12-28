# 期权晨报 2026-12-28（快照 10:21 ET）

📊 市场环境

SPY $737.38 ｜ QQQ $676.02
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


## IWM---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
IWM  昨收 268.07 → 今开 267.23（-0.3%） | 较昨收变动（含盘初走势） ｜ 今日高 268.10 ｜ 低 267.14

Options: P/C成交量 1.38 | OI比 1.12 | ATM IV 17.0% | Skew 0.9pp | Term 0.95 | ExpMove ±0.8%（近端） | Rank 17%
量化视角： IV 历史低位（Rank 17%，期权偏便宜）｜期限结构正常（Term 0.95）｜保护溢价薄（Skew 0.9pp）｜当日成交偏 Put（P/C量 1.38）——观察点，非方向信号
   ⇒ Put/Call Volume: 1.38×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 1.12×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-29（1D）±0.8% ｜ 12-30（2D）±1.0% ｜ 12-31（3D）±1.2% ｜ 01-04（7D）±1.5%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -330,513,588 | GEX Change vs 上次快照 -122,478,443 | Flip: Primary Flip: 271.25（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 97%（带内） ｜ IV 有效性: VALID 1092 / LOW 249 / INVALID 2565
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 271.25（全链重定价，覆盖 97%）
Put Wall 250（弱结构｜现价高于该位 7.0%） | Call Wall 280（弱结构｜现价低于该位 4.5%）
最近结构参考: Flip 271（现价低于该位 1.4%）
量化视角： 负 Gamma（3.31亿，无历史分位）｜负 Gamma 加深（1.22亿）｜现价位于 Flip 下方 1.39%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 250（Put Wall，弱结构） / 267（MaxPain，仅结算参考）；上方 280（Call Wall，弱结构）。
• Gamma 区域：切换参考 271（全链重定价，覆盖 97%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
🎯 今日到期（0DTE）
存量OI: C 18.7k / P 20.9k，今日成交量: C 53.3k / P 73.7k，平值价格ATM: C $0.81 / P $0.28 ｜ ATM IV 17.0%，预期波动 ±0.4%，Max Pain 267

📆 Forward Expiration Structure

12-29  C N/A / P N/A ｜ Activity N/A ｜ 1D
12-30  C N/A / P N/A ｜ Activity N/A ｜ 2D
12-31  C N/A / P N/A ｜ Activity N/A ｜ 3D
01-04  C N/A / P N/A ｜ Activity N/A ｜ 7D
※ ΔOI 口径：基准重建（中间有数据缺口，ΔOI 不计算） —— 上次可用快照为 2026-12-24，中间缺 1 个交易日；ΔOI 是 2 天累计值而非日环比，不出数

📆 12-29 Forward Structure
存量OI: C 15.0k / P 9.5k，今日变化ΔOI: 不计算（基准重建，见上方口径说明），平值价格ATM: C $1.30 / P $0.72 ｜ ATM IV 15.6%
仓位参考: Max Pain 264 ｜ Call Wall 269（+0.6%）（OI 3.3k） ｜ Put Wall 262（-2.1%，弱）（OI 2.1k）
量化解读： 存量 Call 重｜ATM IV 15.6%｜历史 Rank 17%（近端代理）｜IV/RV 0.78×（近似）｜期限倒挂（近端 IV > 远月）

12-30（Activity LOW）仓位参考: Max Pain 266 ｜ Call Wall 267（-0.2%，弱）（OI 1.0k） ｜ Put Wall 266（-0.6%，弱）（OI 0.8k）

12-31（Activity LOW）仓位参考: Max Pain 265 ｜ Call Wall 280（+4.7%，弱）（OI 15.0k） ｜ Put Wall 260（-2.8%，弱）（OI 35.3k）

01-04（Activity LOW）仓位参考: Max Pain 267 ｜ Call Wall 269（+0.6%）（OI 2.2k） ｜ Put Wall 257（-3.9%）（OI 0.5k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-28/IWM_morning.json