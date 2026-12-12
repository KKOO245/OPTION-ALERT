# 期权晨报 2026-12-11（快照 11:06 ET）

📊 市场环境

SPY $707.90 ｜ QQQ $640.57
VIX 24.00 ↓8.5%（5D +10.8%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 24.5（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-11 16:07） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-18 175P ΔOI +734（距现价 -2.0%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）

📌 周末待办（详情见今晚晚报）：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull


## PLTR---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
PLTR  昨收 180.87 → 今开 178.29（-1.4%） | 较昨收变动（含盘初走势） ｜ 今日高 179.50 ｜ 低 173.11

Options: P/C成交量 0.48 | OI比 0.62 | ATM IV 78.4% | Skew 5.9pp | Term 0.68 | ExpMove ±6.6%（近端） | Rank 87%
量化视角： IV 历史高位（Rank 87%，期权偏贵）｜期限结构倒挂（Term 0.68，近月 IV 高于远月）｜保护溢价中性（Skew 5.9pp）｜存量 Call 偏重（OI比 0.62）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.48×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.62×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-18（7D）±6.6% ｜ 12-24（13D）±8.7% ｜ 12-31（20D）±10.3% ｜ 01-08（28D）±12.3%
   ⇒ IV–VIX Spread: +54.4pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 46,954,224 | GEX Change vs 上次快照 -9,482,151 | Flip: Primary Flip: 169.37（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 94%（带内） ｜ IV 有效性: VALID 374 / LOW 171 / INVALID 339
结构观察区: Primary Flip 169.37（全链重定价，覆盖 94%）
最近结构参考: Flip 169（现价高于该位 5.4%）
量化视角： 正 Gamma（4695万，无历史分位）｜正 Gamma 减弱（948万）｜现价位于 Flip 上方 5.45%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 178（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 169（全链重定价，覆盖 94%）。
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
存量OI: C 94.8k / P 58.6k，今日成交量: C 53.0k / P 25.7k，平值价格ATM: C $1.96 / P $0.94 ｜ ATM IV 78.4%，预期波动 ±1.6%，Max Pain 178
Top ΔOI: C 192 +1,638 ｜ C 185 -1,321 ｜ C 202 +974

📆 Forward Expiration Structure

12-18  C +0.9k / P +2.9k ｜ Activity HIGH ｜ 7D
12-24  C +0.6k / P +1.0k ｜ Activity HIGH ｜ 13D
12-31  C -0.3k / P +0.7k ｜ Activity HIGH ｜ 20D
01-08  C +0.6k / P +0.5k ｜ Activity HIGH ｜ 28D

📆 12-18 Forward Structure
存量OI: C 268.0k / P 283.7k，今日变化ΔOI: C +0.9k / P +2.9k，平值价格ATM: C $6.55 / P $5.20 ｜ ATM IV 58.0%，净 delta 敞口 -313k shares
Top ΔOI: C 195 +1,528 ｜ P 175 +734
仓位参考: Max Pain 140 ｜ Call Wall 190（+6.4%，弱）（OI 11.6k） ｜ Put Wall 170（-4.8%，弱）（OI 6.8k）
量化解读： 存量两侧均衡｜ATM IV 58.0%｜历史 Rank 87%（近端代理）｜IV/RV 0.95×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 312,841 股

📆 12-24 Forward Structure
存量OI: C 14.5k / P 9.8k，今日变化ΔOI: C +0.6k / P +1.0k，平值价格ATM: C $7.90 / P $7.55 ｜ ATM IV 55.8%，净 delta 敞口 -5k shares
Top ΔOI: C 150 +283 ｜ P 190 +243 ｜ P 170 +190
仓位参考: Max Pain 170 ｜ Call Wall 190（+6.4%，弱）（OI 1.6k） ｜ Put Wall 170（-4.8%，弱）（OI 0.6k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 55.8%｜历史 Rank 87%（近端代理）｜IV/RV 0.92×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 4,636 股

📆 12-31 Forward Structure
存量OI: C 15.9k / P 11.0k，今日变化ΔOI: C -0.3k / P +0.7k，平值价格ATM: C $8.43 / P $9.90 ｜ ATM IV 52.8%，净 delta 敞口 -15k shares
Top ΔOI: P 175 +212
仓位参考: Max Pain 175 ｜ Call Wall 195（+9.2%，弱）（OI 1.4k） ｜ Put Wall 170（-4.8%，弱）（OI 1.3k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 52.8%｜历史 Rank 87%（近端代理）｜IV/RV 0.87×（近似）｜净 delta 敞口 负 15,262 股

📆 01-08 Forward Structure
存量OI: C 9.8k / P 3.1k，今日变化ΔOI: C +0.6k / P +0.5k，平值价格ATM: C $9.50 / P $12.50 ｜ ATM IV 53.4%，净 delta 敞口 15k shares
Top ΔOI: C 185 +296 ｜ C 195 +220
仓位参考: Max Pain 175 ｜ Call Wall 180（+0.8%）（OI 2.5k） ｜ Put Wall 180（+0.8%，弱）（OI 0.4k）
量化解读： 存量 Call 重｜ATM IV 53.4%｜历史 Rank 87%（近端代理）｜IV/RV 0.88×（近似）｜净 delta 敞口 正 14,542 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup B1 v1 — Core Conditions
Price Regime DOWN | Location above_flip | Gamma Regime POSITIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 0
验证状态: N=0 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 5D_rv_expansion >= 1.25 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=0）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-11/PLTR_morning.json