# 期权晨报 2026-12-28（快照 10:21 ET）

📊 市场环境

SPY $737.42 ｜ QQQ $676.03
VIX 16.63 ↑12.2%（5D -4.4%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 51.8（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：YAHOO（CBOE 源文档冻结于 2026-11-26 01:05） —— 已自动降级 ｜ ΔOI 口径：基准重建（中间有数据缺口，ΔOI 不计算）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🔴 **Vol Regime 升档**: LOW → NORMAL（vol_regime_v1）
   ⇒ 波动环境升档仅作环境标签，不判方向、不参与 Gate


## XBI---YAHOO

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
XBI  昨收 157.14 → 今开 156.38（-0.5%） | 较昨收变动（含盘初走势） ｜ 今日高 157.21 ｜ 低 155.73

Options: P/C成交量 0.20 | OI比 1.60 | ATM IV 33.5% | Skew 10.3pp | Term 0.93 | ExpMove ±2.1%（近端） | Rank 48%
量化视角： IV 中性（Rank 48%）｜期限结构正常（Term 0.93）｜保护溢价显著（Skew 10.3pp，Put 明显贵于 Call）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.20×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 1.60×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 12-31（3D）±2.1% ｜ 01-08（11D）±3.8% ｜ 01-15（18D）±6.0%
   ⇒ IV–VIX Spread: +16.9pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -5,813,676 | GEX Change vs 上次快照 -4,175,564 | Flip: Primary Flip: 158.23（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 96%（带内） ｜ IV 有效性: VALID 316 / LOW 121 / INVALID 37
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 158.23（全链重定价，覆盖 96%）
Put Wall 150（弱结构｜现价高于该位 4.0%）
最近结构参考: Flip 158（现价低于该位 1.4%）
量化视角： 负 Gamma（581万，无历史分位）｜负 Gamma 加深（418万）｜现价位于 Flip 下方 1.38%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 150（Put Wall，弱结构）；上方 158（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 158（全链重定价，覆盖 96%）。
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
存量OI: C 3.7k / P 6.0k，今日变化ΔOI: 不计算（基准重建，见上方口径说明），平值价格ATM: C $1.94 / P $1.27 ｜ ATM IV 33.5%
仓位参考: Max Pain 158 ｜ Call Wall 162（+3.8%，弱）（OI 0.5k） ｜ Put Wall 154（-1.3%，弱）（OI 1.0k）
量化解读： 存量 Put 重｜ATM IV 33.5%｜历史 Rank 48%（近端代理）｜IV/RV 1.48×（近似）｜期限倒挂（近端 IV > 远月）

01-08（Activity LOW）仓位参考: Max Pain 158 ｜ Call Wall 160（+2.5%）（OI 0.3k） ｜ Put Wall 152（-2.6%，弱）（OI 0.4k）

01-15（Activity LOW）仓位参考: Max Pain 151 ｜ Call Wall 165（+5.7%，弱）（OI 5.3k） ｜ Put Wall 150（-3.9%，弱）（OI 7.8k）

01-22（Activity LOW）仓位参考: Max Pain 158 ｜ Call Wall 161（+3.2%，弱）（OI 88） ｜ Put Wall 151（-3.2%，弱）（OI 69）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 1（? put_buy_confirmation）
验证状态: N=130 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=130）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-28/XBI_morning.json