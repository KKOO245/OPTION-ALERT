# 期权晚报 2026-12-30（快照 18:03 ET）

📊 市场环境

SPY $729.61 ｜ QQQ $669.63
VIX 16.82 ↑8.2%（5D -3.0%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 44.4（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-30 23:02） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🔴 **Gamma Regime 切换**: POSITIVE → NEGATIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）
🟡 **近现价集中开仓**: 12-31 37C ΔOI +698（距现价 +3.0%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 01-04 37C ΔOI +1,040 占该期限总 OI 10.7%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## SLV---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
SLV: 今开 37.09 → 收盘 36.42（-1.8%） ｜ 今日高 37.29 ｜ 低 36.29 ｜ 昨收 37.08 → 收盘 36.42（-1.8%）
Target 等待验证: 3D 收盘涨跌 <= -0.02（3D） — PENDING（评估日 ≈ 2027-01-04，窗口结束前不做对错判定）

Options: P/C成交量 0.55 | OI比 0.58 | ATM IV 37.3% | Skew 86.4pp | Term 1.20 | ExpMove ±2.0%（近端） | Rank 56%
量化视角： IV 中性（Rank 56%）｜期限结构正常偏陡（Term 1.20）｜保护溢价显著（Skew 86.4pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.58）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.55×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.58×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-31（1D）±2.0% ｜ 01-04（5D）±3.0% ｜ 01-06（7D）±4.4% ｜ 01-08（9D）±5.6%
   ⇒ IV–VIX Spread: +20.5pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -86,333 | GEX Change vs 上次快照 -11,497,326 | Flip: Primary Flip: 36.42（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 91%（带内） ｜ IV 有效性: VALID 616 / LOW 322 / INVALID 958
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 36.42（全链重定价，覆盖 91%）
最近结构参考: Flip 36（现价低于该位 0.0%）
量化视角： 负 Gamma（9万，无历史分位）｜由正转负（1150万）｜现价位于 Flip 下方 0.01%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 38（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 36（全链重定价，覆盖 91%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-08 29.0P — Vol 151 | 最新价 $0.01 | OI 42→4045 (ΔOI +4003张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4003张（+9531.0% vs前日OI），连续性待观察（方向未知）
01-08 48.0C — Vol 11 | 最新价 $0.02 | OI 3362→5348 (ΔOI +1986张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1986张（+59.1% vs前日OI），连续性待观察（方向未知）
12-31 37.0P — Vol 1,900 | 最新价 $0.44 | OI 4350→6086 (ΔOI +1736张) | ΔOI/Volume 91.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1736张（+39.9% vs前日OI），连续性待观察（方向未知）
01-08 41.5C — Vol 308 | 最新价 $0.11 | OI 565→2008 (ΔOI +1443张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1443张（+255.4% vs前日OI），连续性待观察（方向未知）
01-08 40.0C — Vol 2,058 | 最新价 $0.27 | OI 4077→5315 (ΔOI +1238张) | ΔOI/Volume 60.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1238张（+30.4% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 10,406 张（Put 5,739 / Call 4,667），跨 2 个期限｜远端彩票/名义（1 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-31  C +1.6k / P -1.1k ｜ Activity MEDIUM △ ｜ 1D
01-04  C +2.1k / P +1.3k ｜ Activity HIGH ｜ 5D
01-06  C +1.3k / P +0.4k ｜ Activity HIGH ｜ 7D
01-08  C +1.1k / P +1.6k ｜ Activity HIGH ｜ 9D

📆 12-31 Forward Structure
存量OI: C 376.7k / P 43.9k，今日变化ΔOI: C +1.6k / P -1.1k，平值价格ATM: C $0.33 / P $0.40 ｜ ATM IV 47.2%，净 delta 敞口 170k shares
Top ΔOI: P 42 -1,344 ｜ C 40 -753 ｜ C 37 +698
仓位参考: Max Pain 38 ｜ Call Wall 39（+7.1%，弱）（OI 7.6k） ｜ Put Wall 37（+1.6%，弱）（OI 6.7k）
量化解读： 存量 Call 重｜ATM IV 47.2%｜历史 Rank 56%（近端代理）｜IV/RV 1.22×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 169,567 股

📆 01-04 Forward Structure
存量OI: C 6.5k / P 3.2k，今日变化ΔOI: C +2.1k / P +1.3k，平值价格ATM: C $0.53 / P $0.56 ｜ ATM IV 33.2%，净 delta 敞口 -24k shares
Top ΔOI: C 37 +1,040 ｜ P 37 +225
仓位参考: Max Pain 38 ｜ Call Wall 37.5（+3.0%，弱）（OI 1.3k） ｜ Put Wall 37（+1.6%，弱）（OI 0.4k）
量化解读： 存量 Call 重｜ATM IV 33.2%｜历史 Rank 56%（近端代理）｜IV/RV 0.86×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 23,631 股

📆 01-06 Forward Structure
存量OI: C 2.8k / P 1.9k，今日变化ΔOI: C +1.3k / P +0.4k，平值价格ATM: C $0.83 / P $0.77 ｜ ATM IV 39.9%，净 delta 敞口 6k shares
Top ΔOI: C 39 +545 ｜ C 38 +343 ｜ C 39 +107
仓位参考: Max Pain 37 ｜ Call Wall 39（+7.1%）（OI 0.9k） ｜ Put Wall 37（+1.6%，弱）（OI 0.2k）
量化解读： 存量 Call 重｜ATM IV 39.9%｜历史 Rank 56%（近端代理）｜IV/RV 1.03×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 5,636 股

📆 01-08 Forward Structure
存量OI: C 54.8k / P 34.6k，今日变化ΔOI: C +1.1k / P +1.6k，平值价格ATM: C $1.02 / P $1.03 ｜ ATM IV 45.3%，净 delta 敞口 -36k shares
Top ΔOI: P 36 +1,072 ｜ C 40 -957 ｜ C 37 +538
仓位参考: Max Pain 38 ｜ Call Wall 40（+9.8%，弱）（OI 4.4k） ｜ Put Wall 36（-1.2%，弱）（OI 3.9k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 45.3%｜历史 Rank 56%（近端代理）｜IV/RV 1.17×（近似）｜净 delta 敞口 负 36,048 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 1（? put_buy_confirmation）
验证状态: N=141 ｜ OOS Lift N/A ｜ CI 下界 N/A
历史验证卡（独立Episode）: 命中率 41.1%（95% CI 27.2%-55.0%） ｜ 同标的×月基率 39.1% ｜ 超额 +2.1pp
证据等级: 观察级：与基率不可区分（不可作为信号）
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，未达验证资格（N=141）：regimes=0 < 2；OOS Lift N/A < +5pp；95% CI 下界 N/A 未 > 0；OOS 不可计算（规则冻结后数据不足）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-30/SLV_evening.json