# 期权晨报 2026-12-24（快照 10:20 ET）

📊 市场环境

SPY $740.23 ｜ QQQ $680.84
VIX 15.22 ↓2.9%（5D -25.3%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 54.3（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-11-26 01:05） —— 已自动降级 ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览: 今日无重点项（机械检查 highlight_v1）


## XBI---YAHOO

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
XBI  昨收 157.14 → 今开 157.48（+0.2%） | 较昨收变动（含盘初走势） ｜ 今日高 158.51 ｜ 低 156.50

Options: P/C成交量 0.76 | OI比 1.84 | ATM IV 48.2% | Skew 10.0pp | Term 0.65 | ExpMove ±3.1%（近端） | Rank 95%
量化视角： IV 历史高位（Rank 95%，期权偏贵）｜期限结构倒挂（Term 0.65，近月 IV 高于远月）｜保护溢价显著（Skew 10.0pp，Put 明显贵于 Call）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.76×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 1.84×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 12-31（7D）±3.1% ｜ 01-08（15D）±5.3% ｜ 01-15（22D）±6.0%
   ⇒ IV–VIX Spread: +33.0pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -4,163,041 | GEX Change vs 上次快照 -1,317,037 | Flip: Primary Flip: 159.00（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 93%（带内） ｜ IV 有效性: VALID 303 / LOW 166 / INVALID 54
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 159.00（全链重定价，覆盖 93%）
Put Wall 150（弱结构｜现价高于该位 5.1%）
最近结构参考: Flip 159（现价低于该位 0.8%）
量化视角： 负 Gamma（416万，无历史分位）｜负 Gamma 加深（132万）｜现价位于 Flip 下方 0.82%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 150（Put Wall，弱结构）；上方 158（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 159（全链重定价，覆盖 93%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
- 无中高变动事件（全部低等级）
🎯 今日到期（0DTE）
存量OI: C 3.6k / P 6.6k，今日成交量: C 0.7k / P 0.6k，平值价格ATM: C $0.87 / P $0.79 ｜ ATM IV 48.2%，预期波动 ±1.1%，Max Pain 158

📆 Forward Expiration Structure

12-31  C +0 / P +0 ｜ Activity LOW ｜ 7D
01-08  C +0 / P +0 ｜ Activity LOW ｜ 15D
01-15  C +0 / P +0 ｜ Activity LOW ｜ 22D
01-22  C +0 / P +0 ｜ Activity LOW ｜ 29D

📆 12-31 Forward Structure
存量OI: C 2.6k / P 3.5k，今日变化ΔOI: C +0 / P +0，平值价格ATM: C $2.20 / P $2.63 ｜ ATM IV 25.5%，净 delta 敞口 0 shares
仓位参考: Max Pain 160 ｜ Call Wall 160（+1.5%，弱）（OI 0.2k） ｜ Put Wall 155（-1.7%，弱）（OI 0.6k）
量化解读： 存量 Put 重｜ATM IV 25.5%｜历史 Rank 95%（近端代理）｜IV/RV 1.04×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 0 股

01-08（Activity LOW）仓位参考: Max Pain 158 ｜ Call Wall 160（+1.5%）（OI 0.3k） ｜ Put Wall 155（-1.7%，弱）（OI 0.1k）

01-15（Activity LOW）仓位参考: Max Pain 150 ｜ Call Wall 165（+4.6%，弱）（OI 5.0k） ｜ Put Wall 150（-4.9%，弱）（OI 7.7k）

01-22（Activity LOW）仓位参考: Max Pain 157 ｜ Call Wall 161（+2.1%，弱）（OI 56） ｜ Put Wall 155（-1.7%）（OI 52）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 3 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-24/XBI_morning.json