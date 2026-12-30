# 期权晨报 2026-12-30（快照 10:20 ET）

📊 市场环境

SPY $736.03 ｜ QQQ $672.57
VIX 15.56 ↑0.1%（5D -10.3%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 50.9（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-30 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-31 207P ΔOI +1,631（距现价 -3.3%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## PLTR---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
PLTR  昨收 208.53 → 今开 210.25（+0.8%） | 较昨收变动（含盘初走势） ｜ 今日高 216.18 ｜ 低 209.43

Options: P/C成交量 0.35 | OI比 0.51 | ATM IV 45.7% | Skew 1.0pp | Term 0.96 | ExpMove ±2.2%（近端） | Rank 18%
量化视角： IV 历史低位（Rank 18%，期权偏便宜）｜期限结构正常（Term 0.96）｜保护溢价薄（Skew 1.0pp）｜存量 Call 偏重（OI比 0.51）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.35×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.51×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-31（1D）±2.2% ｜ 01-08（9D）±5.2% ｜ 01-15（16D）±7.2% ｜ 01-22（23D）±8.8%
   ⇒ IV–VIX Spread: +30.1pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 135,727,821 | GEX Change vs 上次快照 34,984,821 | Flip: Primary Flip: 187.14（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 97%（带内） ｜ IV 有效性: VALID 426 / LOW 129 / INVALID 109
结构观察区: Primary Flip 187.14（全链重定价，覆盖 97%）
Call Wall 210（弱结构｜现价高于该位 2.2%）
最近结构参考: Call Wall 210（现价高于该位 2.2%）
量化视角： 正 Gamma（1.36亿，无历史分位）｜正 Gamma 增强（+3498万）｜现价位于 Flip 上方 14.70%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 200（MaxPain，仅结算参考） / 210（Call Wall，弱结构）。
• Gamma 区域：切换参考 187（全链重定价，覆盖 97%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 70.0P — Vol 3,101 | 最新价 $0.02 | OI 3939→7022 (ΔOI +3083张) | ΔOI/Volume 99.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3083张（+78.3% vs前日OI），连续性待观察（方向未知）
12-31 207.5P — Vol 7,360 | 最新价 $1.86 | OI 1042→2673 (ΔOI +1631张) | ΔOI/Volume 22.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1631张（+156.5% vs前日OI），连续性待观察（方向未知）
01-08 210.0C — Vol 3,069 | 最新价 $4.75 | OI 2001→3334 (ΔOI +1333张) | ΔOI/Volume 43.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1333张（+66.6% vs前日OI），连续性待观察（方向未知）
01-08 200.0P — Vol 2,675 | 最新价 $2.24 | OI 1166→2413 (ΔOI +1247张) | ΔOI/Volume 46.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1247张（+107.0% vs前日OI），连续性待观察（方向未知）
12-31 202.5P — Vol 2,680 | 最新价 $0.59 | OI 2059→2821 (ΔOI +762张) | ΔOI/Volume 28.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增762张（+37.0% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 8,056 张（Put 6,723 / Call 1,333），跨 3 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $1M，买/卖方向不可观测）｜远端彩票/名义（1 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-31  C +1.3k / P +4.7k ｜ Activity HIGH ｜ 1D
01-08  C +4.1k / P +3.9k ｜ Activity HIGH ｜ 9D
01-15  C +0.3k / P +2.5k ｜ Activity HIGH ｜ 16D
01-22  C +0.6k / P +0.7k ｜ Activity HIGH ｜ 23D

📆 12-31 Forward Structure
存量OI: C 95.2k / P 48.4k，今日变化ΔOI: C +1.3k / P +4.7k，平值价格ATM: C $1.80 / P $2.90 ｜ ATM IV 45.7%，净 delta 敞口 -22k shares
Top ΔOI: P 207 +1,631 ｜ P 202 +762 ｜ C 210 +739
仓位参考: Max Pain 200 ｜ Call Wall 210（-2.2%，弱）（OI 22.3k） ｜ Put Wall 200（-6.8%，弱）（OI 4.8k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 45.7%｜历史 Rank 18%（近端代理）｜IV/RV 1.07×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 21,750 股

📆 01-08 Forward Structure
存量OI: C 29.3k / P 23.9k，今日变化ΔOI: C +4.1k / P +3.9k，平值价格ATM: C $5.08 / P $6.10 ｜ ATM IV 40.8%，净 delta 敞口 140k shares
Top ΔOI: C 210 +1,333 ｜ P 200 +1,247 ｜ C 215 +524
仓位参考: Max Pain 195 ｜ Call Wall 210（-2.2%，弱）（OI 3.3k） ｜ Put Wall 200（-6.8%，弱）（OI 2.4k）
量化解读： 存量 Call 重｜ATM IV 40.8%｜历史 Rank 18%（近端代理）｜IV/RV 0.96×（近似）｜净 delta 敞口 正 140,076 股

📆 01-15 Forward Structure
存量OI: C 352.5k / P 431.6k，今日变化ΔOI: C +0.3k / P +2.5k，平值价格ATM: C $7.44 / P $8.08 ｜ ATM IV 42.4%，净 delta 敞口 -96k shares
仓位参考: Max Pain 145 ｜ Call Wall 200（-6.8%，弱）（OI 25.6k）
量化解读： 存量 Put 重｜ATM IV 42.4%｜历史 Rank 18%（近端代理）｜IV/RV 0.99×（近似）｜净 delta 敞口 负 95,834 股

📆 01-22 Forward Structure
存量OI: C 17.6k / P 6.9k，今日变化ΔOI: C +0.6k / P +0.7k，平值价格ATM: C $9.66 / P $9.30 ｜ ATM IV 42.5%，净 delta 敞口 12k shares
Top ΔOI: P 205 +217 ｜ C 230 +152
仓位参考: Max Pain 175 ｜ Call Wall 205（-4.5%，弱）（OI 3.2k） ｜ Put Wall 200（-6.8%，弱）（OI 0.6k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 42.5%｜历史 Rank 18%（近端代理）｜IV/RV 1.00×（近似）｜净 delta 敞口 正 11,724 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup C v1 — Core Conditions
Price Regime UP | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 1 ｜ ? 1（? put_buy_confirmation）
验证状态: N=90 ｜ OOS Lift N/A ｜ CI 下界 N/A
历史验证卡（独立Episode）: 命中率 54.4%（95% CI 41.6%-67.3%） ｜ 同标的×月基率 59.6% ｜ 超额 -5.2pp
证据等级: 观察级：与基率不可区分（不可作为信号）
Target: 3D_mdd >= 0.03 — PENDING（evaluation date 待窗口结束）
Status: 实验中，未达验证资格（N=90）：regimes=0 < 2；OOS Lift N/A < +5pp；95% CI 下界 N/A 未 > 0；OOS 不可计算（规则冻结后数据不足）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-30/PLTR_morning.json