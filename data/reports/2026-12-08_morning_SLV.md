# 期权晨报 2026-12-08（快照 10:20 ET）

📊 市场环境

SPY $722.98 ｜ QQQ $646.87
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
🟡 **近现价集中开仓**: 12-14 42C ΔOI +620（距现价 +2.7%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SLV

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SLV  昨收 40.89 → 今开 40.87（-0.0%） | 较昨收变动（含盘初走势） ｜ 今日高 41.24 ｜ 低 40.69

Options: P/C成交量 0.57 | OI比 0.50 | ATM IV 61.5% | Skew 1.6pp | Term 0.95 | ExpMove ±3.0%（近端） | Rank 90%
量化视角： IV 历史高位（Rank 90%，期权偏贵）｜期限结构正常（Term 0.95）｜保护溢价薄（Skew 1.6pp）｜存量 Call 偏重（OI比 0.50）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.57×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.50×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-09（1D）±3.0% ｜ 12-11（3D）±0.0% ｜ 12-14（6D）±6.1% ｜ 12-16（8D）±6.7%
   ⇒ IV–VIX Spread: +38.7pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 57,271,685 | GEX Change vs 上次快照 9,617,270 | Flip: Primary Flip: 38.71（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 984 / LOW 251 / INVALID 765
结构观察区: Primary Flip 38.71（全链重定价，覆盖 100%）
最近结构参考: Flip 39（现价高于该位 5.6%）
量化视角： 正 Gamma（5727万，无历史分位）｜正 Gamma 增强（+962万）｜现价位于 Flip 上方 5.62%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 40（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 39（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-09 48.0C — Vol 2,420 | 最新价 $0.01 | OI 75→2489 (ΔOI +2414张) | ΔOI/Volume 99.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2414张（+3218.7% vs前日OI），连续性待观察（方向未知）
12-09 44.0C — Vol 3,362 | 最新价 $0.06 | OI 1851→4179 (ΔOI +2328张) | ΔOI/Volume 69.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2328张（+125.8% vs前日OI），连续性待观察（方向未知）
12-11 44.5C — Vol 2,416 | 最新价 $0.15 | OI 626→2779 (ΔOI +2153张) | ΔOI/Volume 89.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2153张（+343.9% vs前日OI），连续性待观察（方向未知）
12-09 43.0C — Vol 3,148 | 最新价 $0.14 | OI 2059→3757 (ΔOI +1698张) | ΔOI/Volume 53.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1698张（+82.5% vs前日OI），连续性待观察（方向未知）
12-11 45.0C — Vol 2,176 | 最新价 $0.12 | OI 7055→8610 (ΔOI +1555张) | ΔOI/Volume 71.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1555张（+22.0% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 10,148 张（Put 0 / Call 10,148），跨 2 个期限——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-09  C +11.7k / P +5.5k ｜ Activity HIGH ｜ 1D
12-11  C +9.0k / P +2.8k ｜ Activity MEDIUM △ ｜ 3D
12-14  C +2.4k / P +1.9k ｜ Activity HIGH ｜ 6D
12-16  C +0.5k / P +1.2k ｜ Activity HIGH ｜ 8D

📆 12-09 Forward Structure
存量OI: C 28.9k / P 14.5k，今日变化ΔOI: C +11.7k / P +5.5k，平值价格ATM: C $0.57 / P $0.66 ｜ ATM IV 61.5%，净 delta 敞口 146k shares
Top ΔOI: C 44 +2,328 ｜ C 43 +1,698
仓位参考: Max Pain 40 ｜ Call Wall 44（+7.6%，弱）（OI 4.2k） ｜ Put Wall 40（-2.2%，弱）（OI 2.1k）
量化解读： 存量 Call 重｜ATM IV 61.5%｜历史 Rank 90%（近端代理）｜IV/RV 1.17×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 145,972 股

12-11（MEDIUM △）Top ΔOI: 44C +2,153 ｜ 44C +1,112
12-11（MEDIUM △）仓位参考: Max Pain 40 ｜ Call Wall 44（+7.6%，弱）（OI 7.4k） ｜ Put Wall 40（-2.2%）（OI 11.4k）

📆 12-14 Forward Structure
存量OI: C 7.6k / P 6.2k，今日变化ΔOI: C +2.4k / P +1.9k，平值价格ATM: C $1.12 / P $1.39 ｜ ATM IV 53.0%，净 delta 敞口 42k shares
Top ΔOI: C 42 +620
仓位参考: Max Pain 40 ｜ Call Wall 42（+2.7%，弱）（OI 1.4k）
量化解读： 存量 Call 重｜ATM IV 53.0%｜历史 Rank 90%（近端代理）｜IV/RV 1.00×（近似）｜净 delta 敞口 正 42,008 股

📆 12-16 Forward Structure
存量OI: C 3.0k / P 2.1k，今日变化ΔOI: C +0.5k / P +1.2k，平值价格ATM: C $1.35 / P $1.40 ｜ ATM IV 55.1%，净 delta 敞口 -3k shares
Top ΔOI: P 39 +366 ｜ P 39 +192 ｜ P 37 +159
仓位参考: Max Pain 40 ｜ Call Wall 40（-2.2%）（OI 0.7k） ｜ Put Wall 39.5（-3.4%）（OI 0.4k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 55.1%｜历史 Rank 90%（近端代理）｜IV/RV 1.04×（近似）｜净 delta 敞口 负 3,338 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime RANGE | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-08/SLV_morning.json