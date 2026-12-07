# 期权晨报 2026-12-07（快照 10:20 ET）

📊 市场环境

SPY $723.28 ｜ QQQ $646.58
VIX 22.86 ↑5.5%（5D +4.1%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 33.3（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据来源：全部更新自 2026-12-07

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-09 10:00　【高】成屋销售　预测 3.65 ｜ 实际 待公布 ｜ 前值 3.75
- 周三 12-09 14:00　【高】美联储利率决议　预测 4.25 ｜ 实际 待公布
- 周四 12-10 08:30　【高】Core Inflation Rate MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周四 12-10 08:30　【高】Core Inflation Rate YoY　预测 2.9 ｜ 实际 待公布 ｜ 前值 2.6
- 周四 12-10 08:30　【高】Inflation Rate MoM　预测 -0.1 ｜ 实际 待公布 ｜ 前值 0.4
- 周四 12-10 08:30　【高】Inflation Rate YoY　预测 3.7 ｜ 实际 待公布 ｜ 前值 3.7

🔍 重点速览
🟡 **近现价集中开仓**: 12-09 40P ΔOI +1,530（距现价 -2.3%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SLV

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SLV  昨收 41.72 → 今开 40.67（-2.5%） | 较昨收变动（含盘初走势） ｜ 今日高 41.12 ｜ 低 40.46

Options: P/C成交量 0.44 | OI比 0.51 | ATM IV 56.3% | Skew 3.9pp | Term 1.02 | ExpMove ±3.9%（近端） | Rank 87%
量化视角： IV 历史高位（Rank 87%，期权偏贵）｜期限结构正常（Term 1.02）｜保护溢价中性（Skew 3.9pp）｜存量 Call 偏重（OI比 0.51）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.44×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.51×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-09（2D）±3.9% ｜ 12-11（4D）±0.0% ｜ 12-14（7D）±6.3% ｜ 12-16（9D）±7.4%
   ⇒ IV–VIX Spread: +33.4pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 58,702,726 | GEX Change vs 上次快照 18,955,275 | Flip: Primary Flip: 38.53（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 1009 / LOW 271 / INVALID 730
结构观察区: Primary Flip 38.53（全链重定价，覆盖 99%）
最近结构参考: Flip 39（现价高于该位 6.2%）
量化视角： 正 Gamma（5870万，无历史分位）｜正 Gamma 增强（+1896万）｜现价位于 Flip 上方 6.24%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 39（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 39（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 22.0P — Vol 3,100 | 最新价 $0.01 | OI 43→3104 (ΔOI +3061张) | ΔOI/Volume 98.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3061张（+7118.6% vs前日OI），连续性待观察（方向未知）
12-18 45.0C — Vol 4,205 | 最新价 $0.64 | OI 19602→22162 (ΔOI +2560张) | ΔOI/Volume 60.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2560张（+13.1% vs前日OI），连续性待观察（方向未知）
12-07 43.0C — Vol 3,084 | 最新价 $0.17 | OI 1102→3453 (ΔOI +2351张) | ΔOI/Volume 76.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2351张（+213.3% vs前日OI），连续性待观察（方向未知）
12-11 45.0C — Vol 2,926 | 最新价 $0.31 | OI 4848→7055 (ΔOI +2207张) | ΔOI/Volume 75.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2207张（+45.5% vs前日OI），连续性待观察（方向未知）
12-07 42.0C — Vol 4,570 | 最新价 $0.47 | OI 2141→4026 (ΔOI +1885张) | ΔOI/Volume 41.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1885张（+88.0% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 12,064 张（Put 3,061 / Call 9,003），跨 3 个期限｜远端彩票/名义（1 档，距现价 >10%，价 ≤$0.05）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 24.4k / P 12.4k，今日成交量: C 7.0k / P 3.1k，平值价格ATM: C $0.22 / P $0.28 ｜ ATM IV 56.3%，预期波动 ±1.2%，Max Pain 39
Top ΔOI: C 43 +2,351 ｜ C 42 +1,885 ｜ C 50 +1,545

📆 Forward Expiration Structure

12-09  C +8.7k / P +3.0k ｜ Activity HIGH ｜ 2D
12-11  C +10.7k / P +4.7k ｜ Activity MEDIUM △ ｜ 4D
12-14  C +1.9k / P +0.6k ｜ Activity HIGH ｜ 7D
12-16  C +0.7k / P +0.2k ｜ Activity HIGH ｜ 9D

📆 12-09 Forward Structure
存量OI: C 17.1k / P 9.0k，今日变化ΔOI: C +8.7k / P +3.0k，平值价格ATM: C $0.80 / P $0.80 ｜ ATM IV 61.5%，净 delta 敞口 17k shares
Top ΔOI: P 40 +1,530 ｜ C 43 +1,369
仓位参考: Max Pain 40 ｜ Call Wall 43（+5.1%，弱）（OI 2.1k） ｜ Put Wall 40（-2.3%，弱）（OI 1.7k）
量化解读： 存量 Call 重｜ATM IV 61.5%｜历史 Rank 87%（近端代理）｜IV/RV 1.15×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 17,239 股

12-11（MEDIUM △）Top ΔOI: 45C +2,207 ｜ 43C +1,451
12-11（MEDIUM △）仓位参考: Max Pain 40 ｜ Call Wall 45（+9.9%，弱）（OI 7.1k） ｜ Put Wall 40（-2.3%）（OI 10.9k）

📆 12-14 Forward Structure
存量OI: C 5.2k / P 4.4k，今日变化ΔOI: C +1.9k / P +0.6k，平值价格ATM: C $1.30 / P $1.28 ｜ ATM IV 54.0%，净 delta 敞口 29k shares
Top ΔOI: C 42 +455 ｜ C 44 +446 ｜ C 42 +338
仓位参考: Max Pain 40 ｜ Call Wall 42（+2.6%，弱）（OI 0.8k）
量化解读： 存量 Call 重｜ATM IV 54.0%｜历史 Rank 87%（近端代理）｜IV/RV 1.01×（近似）｜净 delta 敞口 正 29,060 股

📆 12-16 Forward Structure
存量OI: C 2.5k / P 0.9k，今日变化ΔOI: C +0.7k / P +0.2k，平值价格ATM: C $1.46 / P $1.58 ｜ ATM IV 55.2%，净 delta 敞口 14k shares
Top ΔOI: C 44 +163 ｜ C 43 +81
仓位参考: Max Pain 39 ｜ Call Wall 40（-2.3%）（OI 0.7k） ｜ Put Wall 40（-2.3%，弱）（OI 79）
量化解读： 存量 Call 重｜ATM IV 55.2%｜历史 Rank 87%（近端代理）｜IV/RV 1.03×（近似）｜净 delta 敞口 正 13,832 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime DOWN | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-07/SLV_morning.json