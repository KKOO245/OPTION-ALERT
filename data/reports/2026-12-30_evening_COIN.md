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
🟡 **近现价集中开仓**: 01-08 95C ΔOI +252（距现价 +1.8%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## COIN---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
COIN: 今开 97.69 → 收盘 93.30（-4.5%） ｜ 今日高 98.56 ｜ 低 92.50 ｜ 昨收 96.40 → 收盘 93.30（-3.2%）
Target 等待验证: 3D 收盘涨跌 <= -0.02（3D） — PENDING（评估日 ≈ 2027-01-04，窗口结束前不做对错判定）

Options: P/C成交量 0.14 | OI比 0.50 | ATM IV 67.2% | Skew 3.1pp | Term 1.06 | ExpMove ±2.1%（近端） | Rank 24%
量化视角： IV 历史低位（Rank 24%，期权偏便宜）｜期限结构正常（Term 1.06）｜保护溢价中性（Skew 3.1pp）｜存量 Call 偏重（OI比 0.50）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.14×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.50×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-31（1D）±2.1% ｜ 01-08（9D）±8.5% ｜ 01-15（16D）±11.8% ｜ 01-22（23D）±14.0%
   ⇒ IV–VIX Spread: +50.4pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -4,312,946 | GEX Change vs 上次快照 -17,236,284 | Flip: Primary Flip: 94.00（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 98%（带内） ｜ IV 有效性: VALID 355 / LOW 188 / INVALID 265
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 94.00（全链重定价，覆盖 98%）
最近结构参考: Flip 94（现价低于该位 0.7%）
量化视角： 负 Gamma（431万，无历史分位）｜由正转负（1724万）｜现价位于 Flip 下方 0.74%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 96（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 94（全链重定价，覆盖 98%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-08 85.0P — Vol 116 | 最新价 $0.72 | OI 456→1239 (ΔOI +783张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增783张（+171.7% vs前日OI），连续性待观察（方向未知）
12-31 95.0P — Vol 2,510 | 最新价 $1.22 | OI 5440→5911 (ΔOI +471张) | ΔOI/Volume 18.8% | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增471张（+8.7% vs前日OI），值得跟踪（方向未知）
12-31 90.0P — Vol 1,621 | 最新价 $0.25 | OI 1061→1503 (ΔOI +442张) | ΔOI/Volume 27.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增442张（+41.7% vs前日OI），连续性待观察（方向未知）
01-15 35.0P — Vol 10 | 最新价 $0.01 | OI 1300→1719 (ΔOI +419张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增419张（+32.2% vs前日OI），值得跟踪（方向未知）
01-08 103.0C — Vol 161 | 最新价 $1.65 | OI 51→426 (ΔOI +375张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: MEDIUM | 完整度: HIGH
   ⇒ 放量且净增375张（+735.3% vs前日OI），值得跟踪（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 2,490 张（Put 2,115 / Call 375），跨 3 个期限｜近端保护（2 档，距现价 ≤5%，权利金合计约 $0M，买/卖方向不可观测）｜远端彩票/名义（1 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-31  C +0.3k / P +0.7k ｜ Activity MEDIUM △ ｜ 1D
01-08  C +1.4k / P +1.9k ｜ Activity HIGH ｜ 9D
01-15  C -93 / P +98 ｜ Activity LOW ｜ 16D
01-22  C +0.1k / P -26 ｜ Activity MEDIUM △ ｜ 23D

📆 12-31 Forward Structure
存量OI: C 67.6k / P 34.0k，今日变化ΔOI: C +0.3k / P +0.7k，平值价格ATM: C $1.10 / P $0.85 ｜ ATM IV 67.2%，净 delta 敞口 40k shares
Top ΔOI: P 110 -544
仓位参考: Max Pain 96 ｜ Call Wall 98（+5.0%，弱）（OI 8.9k） ｜ Put Wall 95（+1.8%，弱）（OI 6.1k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 67.2%｜历史 Rank 24%（近端代理）｜IV/RV 1.23×（近似）｜净 delta 敞口 正 39,640 股

📆 01-08 Forward Structure
存量OI: C 11.0k / P 14.4k，今日变化ΔOI: C +1.4k / P +1.9k，平值价格ATM: C $3.90 / P $4.05 ｜ ATM IV 69.7%，净 delta 敞口 -3k shares
Top ΔOI: P 84 +316 ｜ C 95 +252
仓位参考: Max Pain 95 ｜ Call Wall 95（+1.8%）（OI 1.8k） ｜ Put Wall 85（-8.9%，弱）（OI 1.3k）
量化解读： 存量 Put 重｜ATM IV 69.7%｜历史 Rank 24%（近端代理）｜IV/RV 1.28×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 2,873 股

01-15（Activity LOW）仓位参考: Max Pain 110 ｜ Call Wall 100（+7.2%，弱）（OI 4.1k） ｜ Put Wall 90（-3.5%，弱）（OI 4.7k）

01-22（MEDIUM △）Top ΔOI: 100C +71 ｜ 95P -42
01-22（MEDIUM △）仓位参考: Max Pain 100 ｜ Call Wall 100（+7.2%，弱）（OI 0.7k） ｜ Put Wall 90（-3.5%，弱）（OI 0.8k）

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

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-30/COIN_evening.json