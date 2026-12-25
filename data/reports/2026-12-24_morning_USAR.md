# 期权晨报 2026-12-24（快照 10:20 ET）

📊 市场环境

SPY $740.23 ｜ QQQ $680.84
VIX 15.22 ↓2.9%（5D -25.3%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 54.3（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-24 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 01-08 5C ΔOI +2,561（距现价 -1.8%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 01-08 5C ΔOI +2,561 占该期限总 OI 10.8%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## USAR---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
USAR  昨收 5.82 → 今开 5.32（-8.5%） | 较昨收变动（含盘初走势） ｜ 今日高 5.74 ｜ 低 5.24

Options: P/C成交量 1.04 | OI比 0.43 | ATM IV 203.9% | Skew -0.1pp | Term 0.52 | ExpMove ±11.6%（近端） | Rank 98%
量化视角： IV 历史高位（Rank 98%，期权偏贵）｜期限结构倒挂（Term 0.52，近月 IV 高于远月）｜Put 保护异常便宜（Skew -0.1pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.43）——观察点，非方向信号
   ⇒ Put/Call Volume: 1.04×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.43×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-31（7D）±11.6% ｜ 01-08（15D）±17.0% ｜ 01-15（22D）±19.6% ｜ 01-22（29D）±21.8%
   ⇒ IV–VIX Spread: +188.6pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 13,909,089 | GEX Change vs 上次快照 1,774,242 | Flip: NO_CROSS
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 97%（带内） ｜ IV 有效性: VALID 171 / LOW 82 / INVALID 101
结构观察区: NO_CROSS
量化视角： 正 Gamma（1391万，无历史分位）｜正 Gamma 增强（+177万）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 6（MaxPain，仅结算参考）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-24 7.0C — Vol 18,663 | 最新价 $0.02 | OI 885→10159 (ΔOI +9274张) | ΔOI/Volume 49.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9274张（+1047.9% vs前日OI），连续性待观察（方向未知）
01-15 5.0C — Vol 9,264 | 最新价 $1.20 | OI 4526→12431 (ΔOI +7905张) | ΔOI/Volume 85.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7905张（+174.7% vs前日OI），连续性待观察（方向未知）
01-15 12.0C — Vol 10,503 | 最新价 $0.07 | OI 5763→12763 (ΔOI +7000张) | ΔOI/Volume 66.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7000张（+121.5% vs前日OI），连续性待观察（方向未知）
01-08 5.5C — Vol 2,706 | 最新价 $0.90 | OI 1359→3920 (ΔOI +2561张) | ΔOI/Volume 94.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2561张（+188.4% vs前日OI），连续性待观察（方向未知）
12-24 7.5C — Vol 6,213 | 最新价 $0.02 | OI 442→2980 (ΔOI +2538张) | ΔOI/Volume 40.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2538张（+574.2% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 29,278 张（Put 0 / Call 29,278），跨 3 个期限——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 36.8k / P 15.9k，今日成交量: C 3.7k / P 3.8k，平值价格ATM: C $0.17 / P $0.06 ｜ ATM IV 203.9%，预期波动 ±4.1%，Max Pain 6
Top ΔOI: C 7 +9,274 ｜ C 7 +2,538 ｜ P 6 +2,507

📆 Forward Expiration Structure

12-31  C +10.3k / P +5.1k ｜ Activity HIGH ｜ 7D
01-08  C +8.2k / P +0.8k ｜ Activity HIGH ｜ 15D
01-15  C +16.8k / P +2.2k ｜ Activity MEDIUM △ ｜ 22D
01-22  C +1.9k / P +0.6k ｜ Activity HIGH ｜ 29D

📆 12-31 Forward Structure
存量OI: C 30.0k / P 10.9k，今日变化ΔOI: C +10.3k / P +5.1k，平值价格ATM: C $0.40 / P $0.25 ｜ ATM IV 89.1%，净 delta 敞口 -275k shares
仓位参考: Max Pain 6 ｜ Call Wall 6（+7.1%，弱）（OI 3.8k） ｜ Put Wall 6（+7.1%，弱）（OI 2.5k）
量化解读： 存量 Call 重｜ATM IV 89.1%｜历史 Rank 98%（近端代理）｜IV/RV 0.71×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 275,478 股

📆 01-08 Forward Structure
存量OI: C 20.4k / P 3.2k，今日变化ΔOI: C +8.2k / P +0.8k，平值价格ATM: C $0.52 / P $0.43 ｜ ATM IV 100.9%，净 delta 敞口 373k shares
Top ΔOI: C 5 +2,561 ｜ C 5 +1,657
仓位参考: Max Pain 5 ｜ Call Wall 5.5（-1.8%，弱）（OI 3.9k） ｜ Put Wall 5.5（-1.8%，弱）（OI 0.8k）
量化解读： 存量 Call 重｜ATM IV 100.9%｜历史 Rank 98%（近端代理）｜IV/RV 0.81×（近似）｜净 delta 敞口 正 373,499 股

01-15（MEDIUM △）Top ΔOI: 5C +7,905
01-15（MEDIUM △）仓位参考: Max Pain 8

📆 01-22 Forward Structure
存量OI: C 4.9k / P 1.2k，今日变化ΔOI: C +1.9k / P +0.6k，平值价格ATM: C $0.67 / P $0.55 ｜ ATM IV 105.4%，净 delta 敞口 -665 shares
仓位参考: Max Pain 6 ｜ Call Wall 5.5（-1.8%，弱）（OI 0.8k） ｜ Put Wall 6（+7.1%，弱）（OI 0.1k）
量化解读： 存量 Call 重｜ATM IV 105.4%｜历史 Rank 98%（近端代理）｜IV/RV 0.85×（近似）｜净 delta 敞口 负 665 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime RANGE | Location ? | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-24/USAR_morning.json