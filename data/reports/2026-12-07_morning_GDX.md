# 期权晨报 2026-12-07（快照 10:20 ET）

📊 市场环境

SPY $723.28 ｜ QQQ $646.62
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
🟡 **近现价集中开仓**: 12-11 84C ΔOI +20,134（距现价 +1.6%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-09 90C ΔOI +1,442 占该期限总 OI 28.0%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## GDX

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
GDX  昨收 82.86 → 今开 81.94（-1.1%） | 较昨收变动（含盘初走势） ｜ 今日高 83.23 ｜ 低 81.67

Options: P/C成交量 1.45 | OI比 0.49 | ATM IV 48.1% | Skew -1.7pp | Term 0.90 | ExpMove ±3.5%（近端） | Rank 74%
量化视角： IV 中性（Rank 74%）｜期限结构正常（Term 0.90）｜Put 保护异常便宜（Skew -1.7pp，Put IV < Call IV）｜⚠️ 重点观察：存量 Call 重（OI比 0.49）+ 当日成交偏 Put（P/C量 1.45）——结构背离，买/卖方向不可观测——观察点，非方向信号
   ⇒ Put/Call Volume: 1.45×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 0.49×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-09（2D）±3.5% ｜ 12-11（4D）±4.8% ｜ 12-14（7D）±6.3% ｜ 12-16（9D）±6.3%
   ⇒ IV–VIX Spread: +25.2pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 34,692,535 | GEX Change vs 上次快照 15,973,009 | Flip: Primary Flip: 80.84（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 591 / LOW 235 / INVALID 584
结构观察区: Primary Flip 80.84（全链重定价，覆盖 99%）
最近结构参考: Flip 81（现价高于该位 2.3%）
量化视角： 正 Gamma（3469万，无历史分位）｜正 Gamma 增强（+1597万）｜现价位于 Flip 上方 2.26%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 82（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 81（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 84.0C — Vol 21,383 | 最新价 $1.85 | OI 5142→25276 (ΔOI +20134张) | ΔOI/Volume 94.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增20134张（+391.6% vs前日OI），连续性待观察（方向未知）
12-11 87.0C — Vol 20,108 | 最新价 $0.82 | OI 5710→25716 (ΔOI +20006张) | ΔOI/Volume 99.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增20006张（+350.4% vs前日OI），连续性待观察（方向未知）
12-11 85.5C — Vol 5,495 | 最新价 $1.36 | OI 124→5605 (ΔOI +5481张) | ΔOI/Volume 99.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5481张（+4420.2% vs前日OI），连续性待观察（方向未知）
12-11 88.5C — Vol 5,416 | 最新价 $0.60 | OI 79→5415 (ΔOI +5336张) | ΔOI/Volume 98.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5336张（+6754.4% vs前日OI），连续性待观察（方向未知）
12-18 69.0P — Vol 4,518 | 最新价 $0.14 | OI 3877→8218 (ΔOI +4341张) | ΔOI/Volume 96.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4341张（+112.0% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 55,298 张（Put 4,341 / Call 50,957），跨 2 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 9.9k / P 4.9k，今日成交量: C 1.8k / P 2.6k，平值价格ATM: C $0.32 / P $0.56 ｜ ATM IV 48.1%，预期波动 ±1.1%，Max Pain 82
Top ΔOI: P 82 +2,322 ｜ C 83 +2,287 ｜ C 90 +1,139

📆 Forward Expiration Structure

12-09  C +1.8k / P +1.3k ｜ Activity HIGH ｜ 2D
12-11  C +53.2k / P +1.6k ｜ Activity HIGH ｜ 4D
12-14  C +60 / P +0.3k ｜ Activity HIGH ｜ 7D
12-16  C +0.2k / P +10 ｜ Activity MEDIUM △ ｜ 9D

📆 12-09 Forward Structure
存量OI: C 2.7k / P 2.4k，今日变化ΔOI: C +1.8k / P +1.3k，平值价格ATM: C $1.32 / P $1.55 ｜ ATM IV 56.8%，净 delta 敞口 -29k shares
Top ΔOI: C 90 +1,442 ｜ P 83 +794 ｜ P 80 +195
仓位参考: Max Pain 83 ｜ Put Wall 83（+0.4%，弱）（OI 0.8k）
量化解读： 存量两侧均衡｜ATM IV 56.8%｜历史 Rank 74%（近端代理）｜IV/RV 1.08×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 29,063 股

📆 12-11 Forward Structure
存量OI: C 83.0k / P 32.0k，今日变化ΔOI: C +53.2k / P +1.6k，平值价格ATM: C $2.20 / P $1.79 ｜ ATM IV 58.8%，净 delta 敞口 1.6M shares
Top ΔOI: C 84 +20,134 ｜ C 87 +20,006 ｜ C 85 +5,481
仓位参考: Max Pain 80 ｜ Call Wall 87（+5.2%，弱）（OI 25.7k） ｜ Put Wall 80（-3.2%，弱）（OI 1.6k）
量化解读： 存量 Call 重｜ATM IV 58.8%｜历史 Rank 74%（近端代理）｜IV/RV 1.11×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 1,550,197 股

📆 12-14 Forward Structure
存量OI: C 0.4k / P 0.7k，今日变化ΔOI: C +60 / P +0.3k，平值价格ATM: C $2.78 / P $2.43 ｜ ATM IV 45.9%，净 delta 敞口 -5k shares
Top ΔOI: P 80 +249 ｜ C 82 +44
仓位参考: Max Pain 80 ｜ Call Wall 78（-5.6%，弱）（OI 93） ｜ Put Wall 80（-3.2%）（OI 0.3k）
量化解读： 存量 Put 重｜ATM IV 45.9%｜历史 Rank 74%（近端代理）｜IV/RV 0.87×（近似）｜净 delta 敞口 负 4,991 股

12-16（MEDIUM △）Top ΔOI: 79C +189 ｜ 80C +40
12-16（MEDIUM △）仓位参考: Max Pain 78 ｜ Call Wall 84（+1.6%）（OI 2.1k） ｜ Put Wall 78（-5.6%）（OI 43）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime RANGE | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-07/GDX_morning.json