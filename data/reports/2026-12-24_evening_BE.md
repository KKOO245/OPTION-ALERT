# 期权晚报 2026-12-24（快照 16:40 ET）

📊 市场环境

SPY $740.23 ｜ QQQ $680.84
VIX 14.82 ↓5.5%（5D -27.3%） ｜ Vol Regime: LOW
CNN 恐惧贪婪 54.3（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-24 21:40） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-31 220C ΔOI +970（距现价 +3.6%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## BE---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
BE: 今开 217.54 → 收盘 212.42（-2.4%） ｜ 今日高 220.74 ｜ 低 211.35 ｜ 昨收 217.51 → 收盘 212.42（-2.3%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.21 | OI比 0.88 | ATM IV 65.0% | Skew 0.7pp | Term 1.08 | ExpMove ±6.7%（近端） | Rank 16%
量化视角： IV 历史低位（Rank 16%，期权偏便宜）｜期限结构正常（Term 1.08）｜保护溢价薄（Skew 0.7pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.21×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.88×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-31（7D）±6.7% ｜ 01-08（15D）±10.8% ｜ 01-15（22D）±13.8% ｜ 01-22（29D）±15.9%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 7,195,083 | GEX Change vs 上次快照 -5,675,463 | Flip: Primary Flip: 198.18（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 84%（带内） ｜ IV 有效性: VALID 400 / LOW 132 / INVALID 346
结构观察区: Primary Flip 198.18（全链重定价，覆盖 84%）
Call Wall 220（弱结构｜现价低于该位 3.4%）
最近结构参考: Call Wall 220（现价低于该位 3.4%）
量化视角： 正 Gamma（720万，无历史分位）｜正 Gamma 减弱（568万）｜现价位于 Flip 上方 7.19%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 202（MaxPain，仅结算参考）；上方 220（Call Wall，弱结构）。
• Gamma 区域：切换参考 198（全链重定价，覆盖 84%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 200.0P — Vol 479 | 最新价 $8.45 | OI 3631→4771 (ΔOI +1140张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1140张（+31.4% vs前日OI），连续性待观察（方向未知）
01-15 140.0P — Vol 47 | 最新价 $0.40 | OI 2745→3248 (ΔOI +503张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增503张（+18.3% vs前日OI），值得跟踪（方向未知）
量化视角： 2 个事件合计 ΔOI ≈ 1,643 张（Put 1,643 / Call 0），跨 1 个期限｜有实质成本保护 1 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-31  C +5.1k / P +2.3k ｜ Activity HIGH ｜ 7D
01-08  C +0.7k / P +0.2k ｜ Activity HIGH ｜ 15D
01-15  C +0.4k / P +0.9k ｜ Activity MEDIUM △ ｜ 22D
01-22  C +0.4k / P +0.1k ｜ Activity HIGH ｜ 29D

📆 12-31 Forward Structure
存量OI: C 26.0k / P 12.6k，今日变化ΔOI: C +5.1k / P +2.3k，平值价格ATM: C $7.00 / P $7.30 ｜ ATM IV 59.3%，净 delta 敞口 55k shares
Top ΔOI: C 230 +1,711 ｜ C 220 +970 ｜ C 240 +877
仓位参考: Max Pain 200 ｜ Call Wall 230（+8.3%，弱）（OI 2.7k） ｜ Put Wall 200（-5.8%，弱）（OI 1.1k）
量化解读： 存量 Call 重｜ATM IV 59.3%｜历史 Rank 16%（近端代理）｜IV/RV 0.57×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 55,496 股

📆 01-08 Forward Structure
存量OI: C 6.4k / P 4.4k，今日变化ΔOI: C +0.7k / P +0.2k，平值价格ATM: C $11.60 / P $11.35 ｜ ATM IV 67.8%，净 delta 敞口 8k shares
Top ΔOI: C 230 +109
仓位参考: Max Pain 200 ｜ Call Wall 210（-1.1%，弱）（OI 0.7k） ｜ Put Wall 215（+1.2%，弱）（OI 0.3k）
量化解读： 存量 Call 重｜ATM IV 67.8%｜历史 Rank 16%（近端代理）｜IV/RV 0.66×（近似）｜净 delta 敞口 正 7,958 股

01-15（MEDIUM △）Top ΔOI: 180P +763 ｜ 200P -230
01-15（MEDIUM △）仓位参考: Max Pain 170 ｜ Call Wall 200（-5.8%，弱）（OI 8.8k） ｜ Put Wall 200（-5.8%，弱）（OI 4.5k）

📆 01-22 Forward Structure
存量OI: C 3.6k / P 2.0k，今日变化ΔOI: C +0.4k / P +0.1k，平值价格ATM: C $19.89 / P $13.90 ｜ ATM IV 70.0%，净 delta 敞口 10k shares
Top ΔOI: C 220 +65
仓位参考: Max Pain 200 ｜ Call Wall 220（+3.6%，弱）（OI 0.3k） ｜ Put Wall 200（-5.8%，弱）（OI 84）
量化解读： 存量 Call 重｜ATM IV 70.0%｜历史 Rank 16%（近端代理）｜IV/RV 0.68×（近似）｜净 delta 敞口 正 10,083 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-24/BE_evening.json