# 期权晨报 2026-12-08（快照 10:20 ET）

📊 市场环境

SPY $723.22 ｜ QQQ $649.73
VIX 22.74 ↓2.2%（5D +18.1%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 30.7（fear）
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
🟡 **近现价集中开仓**: 12-09 80P ΔOI +2,267（距现价 -2.9%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-09 80P ΔOI +2,267 占该期限总 OI 14.9%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## GDX

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
GDX  昨收 82.20 → 今开 82.48（+0.3%） | 较昨收变动（含盘初走势） ｜ 今日高 83.05 ｜ 低 81.38

Options: P/C成交量 1.25 | OI比 0.87 | ATM IV 65.0% | Skew 5.7pp | Term 0.68 | ExpMove ±3.0%（近端） | Rank 96%
量化视角： IV 历史高位（Rank 96%，期权偏贵）｜期限结构倒挂（Term 0.68，近月 IV 高于远月）｜保护溢价中性（Skew 5.7pp）｜当日成交偏 Put（P/C量 1.25）——观察点，非方向信号
   ⇒ Put/Call Volume: 1.25×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 0.87×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-09（1D）±3.0% ｜ 12-11（3D）±4.6% ｜ 12-14（6D）±6.4% ｜ 12-16（8D）±6.0%
   ⇒ IV–VIX Spread: +42.2pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 32,175,950 | GEX Change vs 上次快照 4,795,539 | Flip: Primary Flip: 80.82（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 698 / LOW 211 / INVALID 503
结构观察区: Primary Flip 80.82（全链重定价，覆盖 99%）
最近结构参考: Flip 81（现价高于该位 2.0%）
量化视角： 正 Gamma（3218万，无历史分位）｜正 Gamma 增强（+480万）｜现价位于 Flip 上方 1.95%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 82（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 81（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-09 80.0P — Vol 2,945 | 最新价 $0.66 | OI 231→2498 (ΔOI +2267张) | ΔOI/Volume 77.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2267张（+981.4% vs前日OI），连续性待观察（方向未知）
12-09 83.0C — Vol 2,513 | 最新价 $1.05 | OI 197→2413 (ΔOI +2216张) | ΔOI/Volume 88.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2216张（+1124.9% vs前日OI），连续性待观察（方向未知）
12-09 90.0C — Vol 2,041 | 最新价 $0.03 | OI 1452→2792 (ΔOI +1340张) | ΔOI/Volume 65.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1340张（+92.3% vs前日OI），连续性待观察（方向未知）
12-09 75.0P — Vol 1,103 | 最新价 $0.07 | OI 7→1100 (ΔOI +1093张) | ΔOI/Volume 99.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1093张（+15614.3% vs前日OI），连续性待观察（方向未知）
12-11 76.0P — Vol 1,069 | 最新价 $0.43 | OI 667→1711 (ΔOI +1044张) | ΔOI/Volume 97.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1044张（+156.5% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 7,960 张（Put 4,404 / Call 3,556），跨 2 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-09  C +5.5k / P +4.6k ｜ Activity HIGH ｜ 1D
12-11  C +1.6k / P +1.6k ｜ Activity MEDIUM △ ｜ 3D
12-14  C +0.4k / P +0.1k ｜ Activity MEDIUM △ ｜ 6D
12-16  C -10 / P +38 ｜ Activity MEDIUM △ ｜ 8D

📆 12-09 Forward Structure
存量OI: C 8.2k / P 7.1k，今日变化ΔOI: C +5.5k / P +4.6k，平值价格ATM: C $1.19 / P $1.30 ｜ ATM IV 65.0%，净 delta 敞口 62k shares
Top ΔOI: P 80 +2,267 ｜ C 83 +2,216 ｜ C 90 +1,340
仓位参考: Max Pain 82 ｜ Call Wall 83（+0.7%，弱）（OI 2.4k） ｜ Put Wall 80（-2.9%）（OI 2.5k）
量化解读： 存量两侧均衡｜ATM IV 65.0%｜历史 Rank 96%（近端代理）｜IV/RV 1.24×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 61,634 股

12-11（MEDIUM △）Top ΔOI: 76P +1,044 ｜ 82C +300
12-11（MEDIUM △）仓位参考: Max Pain 80 ｜ Call Wall 87（+5.6%，弱）（OI 25.9k） ｜ Put Wall 80（-2.9%，弱）（OI 1.8k）

12-14（MEDIUM △）Top ΔOI: 88C +125 ｜ 85C +54
12-14（MEDIUM △）仓位参考: Max Pain 80 ｜ Call Wall 85（+3.2%，弱）（OI 0.1k） ｜ Put Wall 80（-2.9%）（OI 0.3k）

12-16（MEDIUM △）Top ΔOI: 83P +25 ｜ 84C -12
12-16（MEDIUM △）仓位参考: Max Pain 79 ｜ Call Wall 84（+1.9%）（OI 2.1k） ｜ Put Wall 78（-5.3%）（OI 43）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime RANGE | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-08/GDX_morning.json