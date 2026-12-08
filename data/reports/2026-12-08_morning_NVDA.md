# 期权晨报 2026-12-08（快照 10:20 ET）

📊 市场环境

SPY $722.98 ｜ QQQ $646.93
VIX 22.74 ↓2.2%（5D +18.1%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 31.0（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据来源：全部更新自 2026-12-08

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-09 10:00　【高】成屋销售　预测 3.65 ｜ 实际 待公布 ｜ 前值 3.75
- 周三 12-09 14:00　【高】美联储利率决议　预测 4.25 ｜ 实际 待公布
- 周四 12-10 08:30　【高】Core Inflation Rate MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周四 12-10 08:30　【高】Core Inflation Rate YoY　预测 2.9 ｜ 实际 待公布 ｜ 前值 2.6
- 周四 12-10 08:30　【高】Inflation Rate MoM　预测 -0.1 ｜ 实际 待公布 ｜ 前值 0.4
- 周四 12-10 08:30　【高】Inflation Rate YoY　预测 3.7 ｜ 实际 待公布 ｜ 前值 3.7

🔍 重点速览
🟡 **近现价集中开仓**: 12-09 130C ΔOI +9,084（距现价 -0.8%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## NVDA

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
NVDA  昨收 130.87 → 今开 130.69（-0.1%） | 较昨收变动（含盘初走势） ｜ 今日高 132.93 ｜ 低 130.15

Options: P/C成交量 0.63 | OI比 0.59 | ATM IV 93.9% | Skew 3.5pp | Term 0.85 | ExpMove ±4.4%（近端） | Rank 93%
量化视角： IV 历史高位（Rank 93%，期权偏贵）｜期限结构倒挂（Term 0.85，近月 IV 高于远月）｜保护溢价中性（Skew 3.5pp）｜存量 Call 偏重（OI比 0.59）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.63×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.59×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-09（1D）±4.4% ｜ 12-11（3D）±0.0% ｜ 12-14（6D）±8.8% ｜ 12-16（8D）±10.1%
   ⇒ IV–VIX Spread: +71.1pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -47,163,542 | GEX Change vs 上次快照 48,971,305 | Flip: Primary Flip: 133.43（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 1231 / LOW 283 / INVALID 1436
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 133.43（全链重定价，覆盖 100%）
最近结构参考: Flip 133（现价低于该位 1.8%）
量化视角： 负 Gamma（4716万，无历史分位）｜负 Gamma 缓解（+4897万）｜现价位于 Flip 下方 1.81%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 133（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 133（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-09 225.0C — Vol 15,574 | 最新价 $0.01 | OI 153→15636 (ΔOI +15483张) | ΔOI/Volume 99.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增15483张（+10119.6% vs前日OI），连续性待观察（方向未知）
12-11 140.0C — Vol 39,626 | 最新价 $2.00 | OI 20124→31679 (ΔOI +11555张) | ΔOI/Volume 29.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增11555张（+57.4% vs前日OI），连续性待观察（方向未知）
12-09 140.0C — Vol 25,537 | 最新价 $0.87 | OI 3388→14154 (ΔOI +10766张) | ΔOI/Volume 42.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增10766张（+317.8% vs前日OI），连续性待观察（方向未知）
12-18 150.0C — Vol 26,881 | 最新价 $1.70 | OI 33234→42424 (ΔOI +9190张) | ΔOI/Volume 34.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9190张（+27.6% vs前日OI），连续性待观察（方向未知）
12-09 130.0C — Vol 25,232 | 最新价 $4.22 | OI 162→9246 (ΔOI +9084张) | ΔOI/Volume 36.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9084张（+5607.4% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 56,078 张（Put 0 / Call 56,078），跨 3 个期限——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-09  C +119.7k / P +57.7k ｜ Activity HIGH ｜ 1D
12-11  C +90.4k / P +39.0k ｜ Activity HIGH ｜ 3D
12-14  C +15.5k / P +11.1k ｜ Activity HIGH ｜ 6D
12-16  C +5.1k / P +3.3k ｜ Activity HIGH ｜ 8D

📆 12-09 Forward Structure
存量OI: C 197.0k / P 116.7k，今日变化ΔOI: C +119.7k / P +57.7k，平值价格ATM: C $2.99 / P $2.77 ｜ ATM IV 93.9%，净 delta 敞口 1.4M shares
Top ΔOI: C 140 +10,766 ｜ C 130 +9,084
仓位参考: Max Pain 133 ｜ Call Wall 140（+6.9%，弱）（OI 14.2k） ｜ Put Wall 120（-8.4%，弱）（OI 12.1k）
量化解读： 存量 Call 重｜ATM IV 93.9%｜历史 Rank 93%（近端代理）｜IV/RV 0.76×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 1,408,235 股

📆 12-11 Forward Structure
存量OI: C 525.9k / P 313.5k，今日变化ΔOI: C +90.4k / P +39.0k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 120.7%，净 delta 敞口 2.1M shares
Top ΔOI: C 140 +11,555 ｜ C 135 +8,938 ｜ C 150 +8,692
仓位参考: Max Pain 140 ｜ Call Wall 140（+6.9%，弱）（OI 31.7k） ｜ Put Wall 120（-8.4%，弱）（OI 14.0k）
量化解读： 存量 Call 重｜ATM IV 120.7%｜历史 Rank 93%（近端代理）｜IV/RV 0.97×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 2,113,038 股

📆 12-14 Forward Structure
存量OI: C 46.8k / P 24.8k，今日变化ΔOI: C +15.5k / P +11.1k，平值价格ATM: C $5.80 / P $5.70 ｜ ATM IV 81.3%，净 delta 敞口 305k shares
Top ΔOI: C 130 +3,138 ｜ P 125 +2,677 ｜ C 135 +2,111
仓位参考: Max Pain 135 ｜ Call Wall 130（-0.8%，弱）（OI 3.2k） ｜ Put Wall 125（-4.6%，弱）（OI 3.4k）
量化解读： 存量 Call 重｜ATM IV 81.3%｜历史 Rank 93%（近端代理）｜IV/RV 0.65×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 305,137 股

📆 12-16 Forward Structure
存量OI: C 21.0k / P 8.4k，今日变化ΔOI: C +5.1k / P +3.3k，平值价格ATM: C $6.65 / P $6.60 ｜ ATM IV 81.3%，净 delta 敞口 75k shares
Top ΔOI: C 140 +511 ｜ P 125 +470
仓位参考: Max Pain 138 ｜ Put Wall 125（-4.6%，弱）（OI 0.7k）
量化解读： 存量 Call 重｜ATM IV 81.3%｜历史 Rank 93%（近端代理）｜IV/RV 0.65×（近似）｜净 delta 敞口 正 74,506 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime RANGE | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 3 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-08/NVDA_morning.json