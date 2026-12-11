# 期权晨报 2026-12-11（快照 10:20 ET）

📊 市场环境

SPY $704.45 ｜ QQQ $637.97
VIX 25.71 ↓2.0%（5D +18.6%） ｜ Vol Regime: STRESS
CNN 恐惧贪婪 24.0（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-11 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-24 170P ΔOI +190（距现价 -3.7%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）

📌 周末待办（详情见今晚晚报）：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull


## PLTR---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
PLTR  昨收 180.87 → 今开 178.29（-1.4%） | 较昨收变动（含盘初走势） ｜ 今日高 178.29 ｜ 低 173.11

Options: P/C成交量 0.42 | OI比 0.62 | ATM IV 91.7% | Skew 10.3pp | Term 0.60 | ExpMove ±7.0%（近端） | Rank 92%
量化视角： IV 历史高位（Rank 92%，期权偏贵）｜期限结构倒挂（Term 0.60，近月 IV 高于远月）｜保护溢价显著（Skew 10.3pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.62）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.42×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.62×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-18（7D）±7.0% ｜ 12-24（13D）±9.2% ｜ 12-31（20D）±10.9% ｜ 01-08（28D）±12.6%
   ⇒ IV–VIX Spread: +66.0pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 34,805,891 | GEX Change vs 上次快照 -21,630,484 | Flip: Primary Flip: 168.48（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 96%（带内） ｜ IV 有效性: VALID 392 / LOW 177 / INVALID 315
结构观察区: Primary Flip 168.48（全链重定价，覆盖 96%）
最近结构参考: Flip 168（现价高于该位 4.7%）
量化视角： 正 Gamma（3481万，无历史分位）｜正 Gamma 减弱（2163万）｜现价位于 Flip 上方 4.75%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 178（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 168（全链重定价，覆盖 96%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 192.5C — Vol 11,052 | 最新价 $0.15 | OI 3469→5107 (ΔOI +1638张) | ΔOI/Volume 14.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1638张（+47.2% vs前日OI），连续性待观察（方向未知）
12-18 195.0C — Vol 2,872 | 最新价 $1.58 | OI 6065→7593 (ΔOI +1528张) | ΔOI/Volume 53.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1528张（+25.2% vs前日OI），连续性待观察（方向未知）
12-11 202.5C — Vol 3,207 | 最新价 $0.02 | OI 1854→2828 (ΔOI +974张) | ΔOI/Volume 30.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增974张（+52.5% vs前日OI），连续性待观察（方向未知）
12-11 165.0P — Vol 2,192 | 最新价 $0.09 | OI 2198→3068 (ΔOI +870张) | ΔOI/Volume 39.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增870张（+39.6% vs前日OI），连续性待观察（方向未知）
12-18 200.0C — Vol 4,353 | 最新价 $0.83 | OI 13185→13978 (ΔOI +793张) | ΔOI/Volume 18.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增793张（+6.0% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 5,803 张（Put 870 / Call 4,933），跨 2 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 94.8k / P 58.6k，今日成交量: C 43.9k / P 18.3k，平值价格ATM: C $1.17 / P $2.52 ｜ ATM IV 91.7%，预期波动 ±2.1%，Max Pain 178
Top ΔOI: C 192 +1,638 ｜ C 185 -1,321 ｜ C 202 +974

📆 Forward Expiration Structure

12-18  C +0.9k / P +2.9k ｜ Activity HIGH ｜ 7D
12-24  C +0.6k / P +1.0k ｜ Activity HIGH ｜ 13D
12-31  C -0.3k / P +0.7k ｜ Activity MEDIUM △ ｜ 20D
01-08  C +0.6k / P +0.5k ｜ Activity HIGH ｜ 28D

📆 12-18 Forward Structure
存量OI: C 268.0k / P 283.7k，今日变化ΔOI: C +0.9k / P +2.9k，平值价格ATM: C $5.46 / P $6.83 ｜ ATM IV 60.3%，净 delta 敞口 -333k shares
Top ΔOI: C 195 +1,528 ｜ P 175 +734
仓位参考: Max Pain 140 ｜ Call Wall 190（+7.7%，弱）（OI 11.6k） ｜ Put Wall 160（-9.3%，弱）（OI 19.5k）
量化解读： 存量两侧均衡｜ATM IV 60.3%｜历史 Rank 92%（近端代理）｜IV/RV 0.99×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 333,205 股

📆 12-24 Forward Structure
存量OI: C 14.5k / P 9.8k，今日变化ΔOI: C +0.6k / P +1.0k，平值价格ATM: C $7.20 / P $9.10 ｜ ATM IV 57.6%，净 delta 敞口 -10k shares
Top ΔOI: C 150 +283 ｜ P 190 +243 ｜ P 170 +190
仓位参考: Max Pain 170 ｜ Call Wall 190（+7.7%，弱）（OI 1.6k） ｜ Put Wall 170（-3.7%，弱）（OI 0.6k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 57.6%｜历史 Rank 92%（近端代理）｜IV/RV 0.95×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 9,971 股

12-31（MEDIUM △）Top ΔOI: 175P +212
12-31（MEDIUM △）仓位参考: Max Pain 175 ｜ Call Wall 190（+7.7%，弱）（OI 1.4k） ｜ Put Wall 170（-3.7%，弱）（OI 1.3k）

📆 01-08 Forward Structure
存量OI: C 9.8k / P 3.1k，今日变化ΔOI: C +0.6k / P +0.5k，平值价格ATM: C $11.62 / P $10.55 ｜ ATM IV 55.5%，净 delta 敞口 12k shares
Top ΔOI: C 185 +296 ｜ C 195 +220
仓位参考: Max Pain 175 ｜ Call Wall 180（+2.0%）（OI 2.5k） ｜ Put Wall 180（+2.0%，弱）（OI 0.4k）
量化解读： 存量 Call 重｜ATM IV 55.5%｜历史 Rank 92%（近端代理）｜IV/RV 0.91×（近似）｜净 delta 敞口 正 12,122 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime DOWN | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol STRESS（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-11/PLTR_morning.json