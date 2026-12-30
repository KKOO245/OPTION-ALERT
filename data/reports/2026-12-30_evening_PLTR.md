# 期权晚报 2026-12-30（快照 18:03 ET）

📊 市场环境

SPY $729.61 ｜ QQQ $669.63
VIX 16.82 ↑8.2%（5D -3.0%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 44.4（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-30 23:03） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-31 207P ΔOI +1,631（距现价 -2.5%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## PLTR---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
PLTR: 今开 210.25 → 收盘 212.92（+1.3%） ｜ 今日高 216.18 ｜ 低 208.24 ｜ 昨收 208.53 → 收盘 212.92（+2.1%）
Target 等待验证: 3D_mdd >= 0.03（3D） — PENDING（评估日 ≈ 2027-01-04，窗口结束前不做对错判定）

Options: P/C成交量 0.54 | OI比 0.51 | ATM IV 45.4% | Skew 1.7pp | Term 0.99 | ExpMove ±1.9%（近端） | Rank 18%
量化视角： IV 历史低位（Rank 18%，期权偏便宜）｜期限结构正常（Term 0.99）｜保护溢价薄（Skew 1.7pp）｜存量 Call 偏重（OI比 0.51）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.54×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.51×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-31（1D）±1.9% ｜ 01-08（9D）±5.4% ｜ 01-15（16D）±7.5% ｜ 01-22（23D）±8.9%
   ⇒ IV–VIX Spread: +28.6pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 130,431,685 | GEX Change vs 上次快照 -5,296,136 | Flip: Primary Flip: 184.60（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 97%（带内） ｜ IV 有效性: VALID 417 / LOW 135 / INVALID 112
结构观察区: Primary Flip 184.60（全链重定价，覆盖 97%）
Call Wall 210（弱结构｜现价高于该位 1.4%）
最近结构参考: Call Wall 210（现价高于该位 1.4%）
量化视角： 正 Gamma（1.30亿，无历史分位）｜正 Gamma 减弱（530万）｜现价位于 Flip 上方 15.34%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 200（MaxPain，仅结算参考） / 210（Call Wall，弱结构）。
• Gamma 区域：切换参考 185（全链重定价，覆盖 97%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 217.5C — Vol 2,681 | 最新价 $0.19 | OI 1127→8653 (ΔOI +7526张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7526张（+667.8% vs前日OI），连续性待观察（方向未知）
12-31 220.0C — Vol 2,751 | 最新价 $0.10 | OI 4766→11761 (ΔOI +6995张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6995张（+146.8% vs前日OI），连续性待观察（方向未知）
01-15 225.0C — Vol 796 | 最新价 $1.84 | OI 1228→2819 (ΔOI +1591张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1591张（+129.6% vs前日OI），连续性待观察（方向未知）
01-15 215.0C — Vol 772 | 最新价 $4.66 | OI 1687→3219 (ΔOI +1532张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1532张（+90.8% vs前日OI），连续性待观察（方向未知）
12-31 215.0C — Vol 12,768 | 最新价 $0.42 | OI 20233→21573 (ΔOI +1340张) | ΔOI/Volume 10.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1340张（+6.6% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 18,984 张（Put 0 / Call 18,984），跨 2 个期限——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-31  C +1.3k / P +4.7k ｜ Activity HIGH ｜ 1D
01-08  C +4.1k / P +3.9k ｜ Activity HIGH ｜ 9D
01-15  C +0.3k / P +2.5k ｜ Activity MEDIUM △ ｜ 16D
01-22  C +0.6k / P +0.7k ｜ Activity HIGH ｜ 23D

📆 12-31 Forward Structure
存量OI: C 95.2k / P 48.4k，今日变化ΔOI: C +1.3k / P +4.7k，平值价格ATM: C $2.34 / P $1.78 ｜ ATM IV 45.4%，净 delta 敞口 -34k shares
Top ΔOI: P 207 +1,631 ｜ P 202 +762 ｜ C 210 +739
仓位参考: Max Pain 200 ｜ Call Wall 210（-1.4%，弱）（OI 22.3k） ｜ Put Wall 200（-6.1%，弱）（OI 4.8k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 45.4%｜历史 Rank 18%（近端代理）｜IV/RV 1.06×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 33,842 股

📆 01-08 Forward Structure
存量OI: C 29.3k / P 23.9k，今日变化ΔOI: C +4.1k / P +3.9k，平值价格ATM: C $6.11 / P $5.41 ｜ ATM IV 43.2%，净 delta 敞口 125k shares
Top ΔOI: C 210 +1,333 ｜ P 200 +1,247 ｜ C 215 +524
仓位参考: Max Pain 195 ｜ Call Wall 210（-1.4%，弱）（OI 3.3k） ｜ Put Wall 200（-6.1%，弱）（OI 2.4k）
量化解读： 存量 Call 重｜ATM IV 43.2%｜历史 Rank 18%（近端代理）｜IV/RV 1.01×（近似）｜净 delta 敞口 正 125,030 股

01-15（MEDIUM △）仓位参考: Max Pain 145 ｜ Call Wall 200（-6.1%，弱）（OI 25.6k）

📆 01-22 Forward Structure
存量OI: C 17.6k / P 6.9k，今日变化ΔOI: C +0.6k / P +0.7k，平值价格ATM: C $8.62 / P $10.25 ｜ ATM IV 44.1%，净 delta 敞口 10k shares
Top ΔOI: P 205 +217 ｜ C 230 +152
仓位参考: Max Pain 175 ｜ Call Wall 205（-3.7%，弱）（OI 3.2k） ｜ Put Wall 200（-6.1%，弱）（OI 0.6k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 44.1%｜历史 Rank 18%（近端代理）｜IV/RV 1.03×（近似）｜净 delta 敞口 正 10,197 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup C v1 — Core Conditions
Price Regime UP | Location near_call_concentration | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 1 ｜ ? 1（? put_buy_confirmation）
验证状态: N=90 ｜ OOS Lift N/A ｜ CI 下界 N/A
历史验证卡（独立Episode）: 命中率 54.4%（95% CI 41.6%-67.3%） ｜ 同标的×月基率 59.6% ｜ 超额 -5.2pp
证据等级: 观察级：与基率不可区分（不可作为信号）
Target: 3D_mdd >= 0.03 — PENDING（evaluation date 待窗口结束）
Status: 实验中，未达验证资格（N=90）：regimes=0 < 2；OOS Lift N/A < +5pp；95% CI 下界 N/A 未 > 0；OOS 不可计算（规则冻结后数据不足）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-30/PLTR_evening.json