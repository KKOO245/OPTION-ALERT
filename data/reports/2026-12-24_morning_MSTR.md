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
🟡 **近现价集中开仓**: 12-31 66C ΔOI +11,385（距现价 +1.6%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## MSTR---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
MSTR  昨收 61.41 → 今开 63.83（+3.9%） | 较昨收变动（含盘初走势） ｜ 今日高 66.22 ｜ 低 62.51

Options: P/C成交量 0.14 | OI比 0.57 | ATM IV 116.7% | Skew -6.8pp | Term 0.74 | ExpMove ±8.9%（近端） | Rank 88%
量化视角： IV 历史高位（Rank 88%，期权偏贵）｜期限结构倒挂（Term 0.74，近月 IV 高于远月）｜Put 保护异常便宜（Skew -6.8pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.57）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.14×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.57×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-31（7D）±8.9% ｜ 01-08（15D）±13.6% ｜ 01-15（22D）±17.0% ｜ 01-22（29D）±19.6%
   ⇒ IV–VIX Spread: +101.5pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 54,424,974 | GEX Change vs 上次快照 -28,476,635 | Flip: Primary Flip: 58.73（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 83%（带内） ｜ IV 有效性: VALID 441 / LOW 200 / INVALID 351
结构观察区: Primary Flip 58.73（全链重定价，覆盖 83%）
Call Wall 60（弱结构｜现价高于该位 8.3%）
最近结构参考: Call Wall 60（现价高于该位 8.3%）
量化视角： 正 Gamma（5442万，无历史分位）｜正 Gamma 减弱（2848万）｜现价位于 Flip 上方 10.61%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 57（MaxPain，仅结算参考） / 60（Call Wall，弱结构）。
• Gamma 区域：切换参考 59（全链重定价，覆盖 83%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 66.0C — Vol 12,582 | 最新价 $1.30 | OI 300→11685 (ΔOI +11385张) | ΔOI/Volume 90.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增11385张（+3795.0% vs前日OI），连续性待观察（方向未知）
12-31 62.0C — Vol 11,259 | 最新价 $2.56 | OI 1027→10673 (ΔOI +9646张) | ΔOI/Volume 85.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9646张（+939.2% vs前日OI），连续性待观察（方向未知）
12-31 66.5C — Vol 7,863 | 最新价 $1.21 | OI 128→7612 (ΔOI +7484张) | ΔOI/Volume 95.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7484张（+5846.9% vs前日OI），连续性待观察（方向未知）
12-31 63.0C — Vol 8,048 | 最新价 $2.33 | OI 1801→9231 (ΔOI +7430张) | ΔOI/Volume 92.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7430张（+412.6% vs前日OI），连续性待观察（方向未知）
12-24 65.0C — Vol 21,899 | 最新价 $0.15 | OI 9196→14935 (ΔOI +5739张) | ΔOI/Volume 26.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5739张（+62.4% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 41,684 张（Put 0 / Call 41,684），跨 2 个期限——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 204.8k / P 116.8k，今日成交量: C 58.0k / P 7.9k，平值价格ATM: C $0.59 / P $0.59 ｜ ATM IV 116.7%，预期波动 ±1.8%，Max Pain 57
Top ΔOI: C 59 -8,334 ｜ C 58 -6,487 ｜ C 65 +5,739

📆 Forward Expiration Structure

12-31  C +58.9k / P +37.6k ｜ Activity HIGH ｜ 7D
01-08  C +1.4k / P +5.7k ｜ Activity HIGH ｜ 15D
01-15  C +7.0k / P +2.2k ｜ Activity HIGH ｜ 22D
01-22  C +1.0k / P +2.0k ｜ Activity HIGH ｜ 29D

📆 12-31 Forward Structure
存量OI: C 136.0k / P 176.2k，今日变化ΔOI: C +58.9k / P +37.6k，平值价格ATM: C $2.90 / P $2.89 ｜ ATM IV 78.1%，净 delta 敞口 2.9M shares
Top ΔOI: C 66 +11,385 ｜ C 62 +9,646 ｜ C 66 +7,484
仓位参考: Max Pain 61 ｜ Call Wall 65（+0.1%）（OI 20.5k） ｜ Put Wall 60（-7.6%，弱）（OI 7.5k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 78.1%｜历史 Rank 88%（近端代理）｜IV/RV 0.83×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 2,918,306 股

📆 01-08 Forward Structure
存量OI: C 23.7k / P 55.8k，今日变化ΔOI: C +1.4k / P +5.7k，平值价格ATM: C $4.48 / P $4.38 ｜ ATM IV 83.7%，净 delta 敞口 -8k shares
Top ΔOI: P 56 +1,276 ｜ P 60 +681
仓位参考: Max Pain 65 ｜ Call Wall 65（+0.1%）（OI 6.4k） ｜ Put Wall 60（-7.6%，弱）（OI 2.8k）
量化解读： 存量 Put 重｜ATM IV 83.7%｜历史 Rank 88%（近端代理）｜IV/RV 0.89×（近似）｜净 delta 敞口 负 7,975 股

📆 01-15 Forward Structure
存量OI: C 469.3k / P 251.3k，今日变化ΔOI: C +7.0k / P +2.2k，平值价格ATM: C $5.56 / P $5.50 ｜ ATM IV 86.8%，净 delta 敞口 175k shares
Top ΔOI: P 59 +1,445 ｜ P 50 -1,089
仓位参考: Max Pain 75 ｜ Call Wall 70（+7.8%，弱）（OI 14.6k） ｜ Put Wall 60（-7.6%，弱）（OI 11.5k）
量化解读： 存量 Call 重｜ATM IV 86.8%｜历史 Rank 88%（近端代理）｜IV/RV 0.92×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 174,540 股

📆 01-22 Forward Structure
存量OI: C 29.4k / P 24.8k，今日变化ΔOI: C +1.0k / P +2.0k，平值价格ATM: C $6.40 / P $6.33 ｜ ATM IV 86.3%，净 delta 敞口 -9k shares
Top ΔOI: P 50 +561
仓位参考: Max Pain 70 ｜ Put Wall 60（-7.6%，弱）（OI 1.4k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 86.3%｜历史 Rank 88%（近端代理）｜IV/RV 0.92×（近似）｜净 delta 敞口 负 8,681 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime UP | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-24/MSTR_morning.json