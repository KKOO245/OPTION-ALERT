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
🟡 **近现价集中开仓**: 01-08 43C ΔOI +286（距现价 +2.3%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## MP---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
MP: 今开 42.40 → 收盘 42.05（-0.8%） ｜ 今日高 42.79 ｜ 低 41.26 ｜ 昨收 42.77 → 收盘 42.05（-1.7%）
Target 等待验证: 5D_rv_expansion >= 1.25（5D） — PENDING（评估日 ≈ 2027-01-06，窗口结束前不做对错判定）

Options: P/C成交量 0.44 | OI比 0.47 | ATM IV 86.5% | Skew 3.8pp | Term 0.86 | ExpMove ±3.6%（近端） | Rank 82%
量化视角： IV 历史高位（Rank 82%，期权偏贵）｜期限结构倒挂（Term 0.86，近月 IV 高于远月）｜保护溢价中性（Skew 3.8pp）｜存量 Call 偏重（OI比 0.47）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.44×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.47×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-31（1D）±3.6% ｜ 01-08（9D）±9.6% ｜ 01-15（16D）±12.6% ｜ 01-22（23D）±14.4%
   ⇒ IV–VIX Spread: +69.7pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 11,880,153 | GEX Change vs 上次快照 181,512 | Flip: Primary Flip: 38.19（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 97%（带内） ｜ IV 有效性: VALID 294 / LOW 104 / INVALID 156
结构观察区: Primary Flip 38.19（全链重定价，覆盖 97%）
Put Wall 40（弱结构｜现价高于该位 5.1%） | Call Wall 45（弱结构｜现价低于该位 6.6%）
最近结构参考: Put Wall 40（现价高于该位 5.1%）
量化视角： 正 Gamma（1188万，无历史分位）｜正 Gamma 增强（+18万）｜现价位于 Flip 上方 10.10%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 40（Put Wall，弱结构） / 40（MaxPain，仅结算参考）；上方 45（Call Wall，弱结构）。
• Gamma 区域：切换参考 38（全链重定价，覆盖 97%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 60.0C — Vol 345 | 最新价 $0.16 | OI 5237→6273 (ΔOI +1036张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增1036张（+19.8% vs前日OI），值得跟踪（方向未知）
01-15 55.0C — Vol 356 | 最新价 $0.39 | OI 4254→5143 (ΔOI +889张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增889张（+20.9% vs前日OI），连续性待观察（方向未知）
01-15 50.0C — Vol 1,843 | 最新价 $0.83 | OI 9908→10762 (ΔOI +854张) | ΔOI/Volume 46.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增854张（+8.6% vs前日OI），连续性待观察（方向未知）
01-15 45.0C — Vol 3,143 | 最新价 $2.09 | OI 9503→10316 (ΔOI +813张) | ΔOI/Volume 25.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增813张（+8.6% vs前日OI），连续性待观察（方向未知）
12-31 40.0P — Vol 773 | 最新价 $0.30 | OI 867→1653 (ΔOI +786张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增786张（+90.7% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 4,378 张（Put 786 / Call 3,592），跨 2 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-31  C +1.1k / P +1.0k ｜ Activity HIGH ｜ 1D
01-08  C +1.3k / P +0.9k ｜ Activity HIGH ｜ 9D
01-15  C +2.3k / P +1.0k ｜ Activity HIGH ｜ 16D
01-22  C +0.5k / P +59 ｜ Activity HIGH ｜ 23D

📆 12-31 Forward Structure
存量OI: C 28.3k / P 13.2k，今日变化ΔOI: C +1.1k / P +1.0k，平值价格ATM: C $0.69 / P $0.84 ｜ ATM IV 86.5%，净 delta 敞口 -50k shares
Top ΔOI: P 42 +431 ｜ C 39 -419 ｜ C 40 +417
仓位参考: Max Pain 40 ｜ Call Wall 45（+7.0%，弱）（OI 3.3k） ｜ Put Wall 40（-4.9%，弱）（OI 1.7k）
量化解读： 存量 Call 重｜ATM IV 86.5%｜历史 Rank 82%（近端代理）｜IV/RV 1.24×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 50,448 股

📆 01-08 Forward Structure
存量OI: C 18.1k / P 4.5k，今日变化ΔOI: C +1.3k / P +0.9k，平值价格ATM: C $2.09 / P $1.95 ｜ ATM IV 77.1%，净 delta 敞口 20k shares
Top ΔOI: P 38 +291 ｜ C 43 +286 ｜ P 41 +262
仓位参考: Max Pain 39 ｜ Call Wall 45（+7.0%，弱）（OI 5.5k） ｜ Put Wall 38.5（-8.4%，弱）（OI 0.4k）
量化解读： 存量 Call 重｜ATM IV 77.1%｜历史 Rank 82%（近端代理）｜IV/RV 1.10×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 20,447 股

📆 01-15 Forward Structure
存量OI: C 130.4k / P 71.9k，今日变化ΔOI: C +2.3k / P +1.0k，平值价格ATM: C $2.70 / P $2.58 ｜ ATM IV 74.7%，净 delta 敞口 30k shares
Top ΔOI: C 45 +964 ｜ C 47 +784
仓位参考: Max Pain 40 ｜ Call Wall 45（+7.0%，弱）（OI 11.3k） ｜ Put Wall 40（-4.9%，弱）（OI 9.8k）
量化解读： 存量 Call 重｜ATM IV 74.7%｜历史 Rank 82%（近端代理）｜IV/RV 1.07×（近似）｜净 delta 敞口 正 29,640 股

📆 01-22 Forward Structure
存量OI: C 3.8k / P 1.0k，今日变化ΔOI: C +0.5k / P +59，平值价格ATM: C $3.05 / P $3.01 ｜ ATM IV 75.4%，净 delta 敞口 8k shares
Top ΔOI: P 38 +43
仓位参考: Max Pain 39 ｜ Call Wall 39（-7.3%，弱）（OI 0.5k） ｜ Put Wall 39（-7.3%）（OI 0.1k）
量化解读： 存量 Call 重｜ATM IV 75.4%｜历史 Rank 82%（近端代理）｜IV/RV 1.08×（近似）｜净 delta 敞口 正 7,592 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime DOWN | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=135 ｜ OOS Lift N/A ｜ CI 下界 N/A
历史验证卡（独立Episode）: 命中率 31.1%（95% CI 22.1%-40.1%） ｜ 同标的×月基率 23.4% ｜ 超额 +7.7pp
证据等级: 观察级：与基率不可区分（不可作为信号）
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，未达验证资格（N=135）：regimes=0 < 2；OOS Lift N/A < +5pp；95% CI 下界 N/A 未 > 0；OOS 不可计算（规则冻结后数据不足）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-30/MP_evening.json