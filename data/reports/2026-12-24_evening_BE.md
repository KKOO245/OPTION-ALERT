# 期权晚报 2026-12-24（快照 21:01 ET）

📊 市场环境

SPY $740.23 ｜ QQQ $680.84
VIX 14.82 ↓5.5%（5D -27.3%） ｜ Vol Regime: LOW
CNN 恐惧贪婪 54.3（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-25 01:04） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-31 220C ΔOI +970（距现价 +3.6%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## BE---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
BE: 今开 217.54 → 收盘 212.42（-2.4%） ｜ 今日高 220.74 ｜ 低 211.35 ｜ 昨收 217.51 → 收盘 212.42（-2.3%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.73 | OI比 0.48 | ATM IV 59.3% | Skew 1.8pp | Term 1.18 | ExpMove ±6.7%（近端） | Rank 10%
量化视角： IV 历史低位（Rank 10%，期权偏便宜）｜期限结构正常偏陡（Term 1.18）｜保护溢价薄（Skew 1.8pp）｜存量 Call 偏重（OI比 0.48）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.73×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.48×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-31（7D）±6.7% ｜ 01-08（15D）±10.8% ｜ 01-15（22D）±13.8% ｜ 01-22（29D）±15.9%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 6,506,195 | GEX Change vs 上次快照 -6,364,351 | Flip: Primary Flip: 197.56（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 388 / LOW 104 / INVALID 194
结构观察区: Primary Flip 197.56（全链重定价，覆盖 100%）
Call Wall 200（弱结构｜现价高于该位 6.2%）
最近结构参考: Call Wall 200（现价高于该位 6.2%）
量化视角： 正 Gamma（651万，无历史分位）｜正 Gamma 减弱（636万）｜现价位于 Flip 上方 7.52%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 200（MaxPain，仅结算参考） / 200（Call Wall，弱结构）。
• Gamma 区域：切换参考 198（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 230.0C — Vol 631 | 最新价 $1.71 | OI 995→2706 (ΔOI +1711张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1711张（+172.0% vs前日OI），连续性待观察（方向未知）
12-31 220.0C — Vol 1,163 | 最新价 $4.05 | OI 1718→2688 (ΔOI +970张) | ΔOI/Volume 83.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增970张（+56.5% vs前日OI），连续性待观察（方向未知）
12-31 240.0C — Vol 622 | 最新价 $0.63 | OI 557→1434 (ΔOI +877张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增877张（+157.4% vs前日OI），连续性待观察（方向未知）
01-15 180.0P — Vol 152 | 最新价 $3.50 | OI 4991→5754 (ΔOI +763张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增763张（+15.3% vs前日OI），值得跟踪（方向未知）
12-31 200.0P — Vol 1,024 | 最新价 $2.55 | OI 661→1120 (ΔOI +459张) | ΔOI/Volume 44.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增459张（+69.4% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 4,780 张（Put 1,222 / Call 3,558），跨 2 个期限｜有实质成本保护 2 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-31  C +5.1k / P +2.3k ｜ Activity HIGH ｜ 7D
01-08  C +0.7k / P +0.2k ｜ Activity HIGH ｜ 15D
01-15  C +0.4k / P +0.9k ｜ Activity MEDIUM △ ｜ 22D
01-22  C +0.4k / P +0.1k ｜ Activity HIGH ｜ 29D

📆 12-31 Forward Structure
存量OI: C 26.0k / P 12.6k，今日变化ΔOI: C +5.1k / P +2.3k，平值价格ATM: C $7.00 / P $7.30 ｜ ATM IV 59.3%，净 delta 敞口 55k shares
Top ΔOI: C 230 +1,711 ｜ C 220 +970 ｜ C 240 +877
仓位参考: Max Pain 200 ｜ Call Wall 230（+8.3%，弱）（OI 2.7k） ｜ Put Wall 200（-5.8%，弱）（OI 1.1k）
量化解读： 存量 Call 重｜ATM IV 59.3%｜历史 Rank 10%（近端代理）｜IV/RV 0.57×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 55,496 股

📆 01-08 Forward Structure
存量OI: C 6.4k / P 4.4k，今日变化ΔOI: C +0.7k / P +0.2k，平值价格ATM: C $11.60 / P $11.35 ｜ ATM IV 67.8%，净 delta 敞口 8k shares
Top ΔOI: C 230 +109
仓位参考: Max Pain 200 ｜ Call Wall 210（-1.1%，弱）（OI 0.7k） ｜ Put Wall 215（+1.2%，弱）（OI 0.3k）
量化解读： 存量 Call 重｜ATM IV 67.8%｜历史 Rank 10%（近端代理）｜IV/RV 0.66×（近似）｜净 delta 敞口 正 7,958 股

01-15（MEDIUM △）Top ΔOI: 180P +763 ｜ 200P -230
01-15（MEDIUM △）仓位参考: Max Pain 170 ｜ Call Wall 200（-5.8%，弱）（OI 8.8k） ｜ Put Wall 200（-5.8%，弱）（OI 4.5k）

📆 01-22 Forward Structure
存量OI: C 3.6k / P 2.0k，今日变化ΔOI: C +0.4k / P +0.1k，平值价格ATM: C $19.89 / P $13.90 ｜ ATM IV 70.0%，净 delta 敞口 10k shares
Top ΔOI: C 220 +65
仓位参考: Max Pain 200 ｜ Call Wall 220（+3.6%，弱）（OI 0.3k） ｜ Put Wall 200（-5.8%，弱）（OI 84）
量化解读： 存量 Call 重｜ATM IV 70.0%｜历史 Rank 10%（近端代理）｜IV/RV 0.68×（近似）｜净 delta 敞口 正 10,083 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-24/BE_evening.json