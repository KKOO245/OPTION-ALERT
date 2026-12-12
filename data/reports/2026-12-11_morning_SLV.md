# 期权晨报 2026-12-11（快照 11:06 ET）

📊 市场环境

SPY $707.90 ｜ QQQ $640.57
VIX 24.00 ↓8.5%（5D +10.8%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 24.5（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-11 16:06） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🔴 **Gamma Regime 切换**: POSITIVE → NEGATIVE（模型分类）
   ⇒ Gamma 状态翻转是波动环境变化信号；仍为模型层，方向不可观测（Scenario A/B）
🟡 **近现价集中开仓**: 12-14 40C ΔOI +2,408（距现价 +3.3%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-21 35P ΔOI +1,514 占该期限总 OI 14.3%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）

📌 周末待办（详情见今晚晚报）：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull


## SLV---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SLV  昨收 39.27 → 今开 39.31（+0.1%） | 较昨收变动（含盘初走势） ｜ 今日高 39.35 ｜ 低 38.51

Options: P/C成交量 0.71 | OI比 0.43 | ATM IV 53.5% | Skew 0.0pp | Term 0.94 | ExpMove ±3.1%（近端） | Rank 84%
量化视角： IV 历史高位（Rank 84%，期权偏贵）｜期限结构正常（Term 0.94）｜保护溢价薄（Skew 0.0pp）｜存量 Call 偏重（OI比 0.43）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.71×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.43×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-14（3D）±3.1% ｜ 12-16（5D）±5.0% ｜ 12-18（7D）±6.2% ｜ 12-21（10D）±6.8%
   ⇒ IV–VIX Spread: +29.5pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) 17,854,607 | GEX Change vs 上次快照 808,539 | Flip: Primary Flip: 38.03（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 95%（带内） ｜ IV 有效性: VALID 833 / LOW 347 / INVALID 756
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 38.03（全链重定价，覆盖 95%）
Put Wall 35（弱结构｜现价高于该位 10.6%）
最近结构参考: Flip 38（现价高于该位 1.8%）
量化视角： 正 Gamma（1785万，无历史分位）｜正 Gamma 增强（+81万）｜现价位于 Flip 上方 1.82%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 35（Put Wall，弱结构）；上方 40（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 38（全链重定价，覆盖 95%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 43.5C — Vol 12,188 | 最新价 $1.10 | OI 25156→37160 (ΔOI +12004张) | ΔOI/Volume 98.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增12004张（+47.7% vs前日OI），连续性待观察（方向未知）
01-15 30.0P — Vol 10,328 | 最新价 $0.25 | OI 23984→33444 (ΔOI +9460张) | ΔOI/Volume 91.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9460张（+39.4% vs前日OI），连续性待观察（方向未知）
12-18 45.0C — Vol 14,015 | 最新价 $0.10 | OI 24414→30405 (ΔOI +5991张) | ΔOI/Volume 42.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增5991张（+24.5% vs前日OI），连续性待观察（方向未知）
12-18 44.5C — Vol 2,143 | 最新价 $0.15 | OI 931→4360 (ΔOI +3429张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3429张（+368.3% vs前日OI），连续性待观察（方向未知）
12-31 38.5C — Vol 3,130 | 最新价 $2.44 | OI 64→2973 (ΔOI +2909张) | ΔOI/Volume 92.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2909张（+4545.3% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 33,793 张（Put 9,460 / Call 24,333），跨 3 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 125.5k / P 53.8k，今日成交量: C 21.6k / P 15.3k，平值价格ATM: C $0.34 / P $0.11 ｜ ATM IV 53.5%，预期波动 ±1.2%，Max Pain 40
Top ΔOI: C 41 +1,512 ｜ P 48 -1,096 ｜ C 42 +962

📆 Forward Expiration Structure

12-14  C +3.7k / P +1.8k ｜ Activity HIGH ｜ 3D
12-16  C +1.8k / P +1.9k ｜ Activity HIGH ｜ 5D
12-18  C +10.6k / P -14.5k ｜ Activity HIGH ｜ 7D
12-21  C +3.3k / P +3.4k ｜ Activity HIGH ｜ 10D

📆 12-14 Forward Structure
存量OI: C 14.2k / P 10.3k，今日变化ΔOI: C +3.7k / P +1.8k，平值价格ATM: C $0.73 / P $0.49 ｜ ATM IV 41.2%，净 delta 敞口 -2k shares
Top ΔOI: C 40 +2,408 ｜ P 35 +1,000
仓位参考: Max Pain 40 ｜ Call Wall 40（+3.3%，弱）（OI 2.8k） ｜ Put Wall 35（-9.6%，弱）（OI 1.1k）
量化解读： 存量 Call 重｜ATM IV 41.2%｜历史 Rank 84%（近端代理）｜IV/RV 0.68×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 2,282 股

📆 12-16 Forward Structure
存量OI: C 7.5k / P 7.4k，今日变化ΔOI: C +1.8k / P +1.9k，平值价格ATM: C $1.12 / P $0.82 ｜ ATM IV 52.4%，净 delta 敞口 -25k shares
Top ΔOI: P 37 +998 ｜ C 42 +669
仓位参考: Max Pain 40 ｜ Call Wall 42（+8.5%，弱）（OI 1.3k） ｜ Put Wall 37（-4.4%，弱）（OI 1.5k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 52.4%｜历史 Rank 84%（近端代理）｜IV/RV 0.87×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 24,844 股

📆 12-18 Forward Structure
存量OI: C 575.5k / P 228.3k，今日变化ΔOI: C +10.6k / P -14.5k，平值价格ATM: C $1.36 / P $1.06 ｜ ATM IV 55.5%，净 delta 敞口 1.9M shares
Top ΔOI: P 50 -15,143
仓位参考: Max Pain 43 ｜ Call Wall 40（+3.3%，弱）（OI 12.0k） ｜ Put Wall 35（-9.6%，弱）（OI 16.2k）
量化解读： 存量 Call 重｜ATM IV 55.5%｜历史 Rank 84%（近端代理）｜IV/RV 0.92×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 1,892,799 股

📆 12-21 Forward Structure
存量OI: C 6.2k / P 4.4k，今日变化ΔOI: C +3.3k / P +3.4k，平值价格ATM: C $1.50 / P $1.15 ｜ ATM IV 51.6%，净 delta 敞口 -84k shares
Top ΔOI: P 35 +1,514 ｜ C 40 +1,512
仓位参考: Max Pain 40 ｜ Call Wall 42（+8.5%，弱）（OI 1.8k） ｜ Put Wall 35.5（-8.3%，弱）（OI 1.5k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 51.6%｜历史 Rank 84%（近端代理）｜IV/RV 0.85×（近似）｜净 delta 敞口 负 83,641 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime DOWN | Location above_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-11/SLV_morning.json