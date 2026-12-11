# 期权晨报 2026-12-11（快照 10:20 ET）

📊 市场环境

SPY $704.45 ｜ QQQ $637.37
VIX 25.71 ↓2.0%（5D +18.6%） ｜ Vol Regime: STRESS
CNN 恐惧贪婪 24.0（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-11 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览: 今日无重点项（机械检查 highlight_v1）

📌 周末待办（详情见今晚晚报）：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull


## SOXX---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SOXX  昨收 128.74 → 今开 130.10（+1.1%） | 较昨收变动（含盘初走势） ｜ 今日高 131.41 ｜ 低 128.76

Options: P/C成交量 7.58 | OI比 1.25 | ATM IV 100.6% | Skew 42.8pp | Term 0.59 | ExpMove ±7.8%（近端） | Rank 100%
量化视角： IV 历史高位（Rank 100%，期权偏贵）｜期限结构倒挂（Term 0.59，近月 IV 高于远月）｜保护溢价显著（Skew 42.8pp，Put 明显贵于 Call）｜当日成交偏 Put（P/C量 7.58）——观察点，非方向信号
   ⇒ Put/Call Volume: 7.58×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 1.25×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 12-18（7D）±7.8% ｜ 12-24（13D）±9.8% ｜ 12-31（20D）±11.5% ｜ 01-08（28D）±15.8%
   ⇒ IV–VIX Spread: +74.9pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -34,429,051 | GEX Change vs 上次快照 3,183,923 | Flip: Primary Flip: 136.86（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 98%（带内） ｜ IV 有效性: VALID 615 / LOW 408 / INVALID 497
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 136.86（全链重定价，覆盖 98%）
最近结构参考: Flip 137（现价低于该位 5.0%）
量化视角： 负 Gamma（3443万，无历史分位）｜负 Gamma 缓解（+318万）｜现价位于 Flip 下方 5.01%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 135（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 137（全链重定价，覆盖 98%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 115.0P — Vol 7,679 | 最新价 $4.40 | OI 5531→10302 (ΔOI +4771张) | ΔOI/Volume 62.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4771张（+86.3% vs前日OI），连续性待观察（方向未知）
01-15 120.0P — Vol 3,205 | 最新价 $6.10 | OI 7109→9027 (ΔOI +1918张) | ΔOI/Volume 59.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1918张（+27.0% vs前日OI），连续性待观察（方向未知）
12-11 142.0C — Vol 2,255 | 最新价 $0.05 | OI 184→2067 (ΔOI +1883张) | ΔOI/Volume 83.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1883张（+1023.4% vs前日OI），连续性待观察（方向未知）
12-31 120.0P — Vol 773 | 最新价 $3.70 | OI 429→1098 (ΔOI +669张) | ΔOI/Volume 86.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增669张（+155.9% vs前日OI），连续性待观察（方向未知）
12-18 136.0C — Vol 436 | 最新价 $2.45 | OI 331→716 (ΔOI +385张) | ΔOI/Volume 88.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增385张（+116.3% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 9,626 张（Put 7,358 / Call 2,268），跨 4 个期限｜有实质成本保护 3 档（权利金 >$1，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 22.3k / P 27.9k，今日成交量: C 0.6k / P 4.8k，平值价格ATM: C $1.38 / P $1.45 ｜ ATM IV 100.6%，预期波动 ±2.2%，Max Pain 135
Top ΔOI: C 142 +1,883 ｜ P 145 -983 ｜ P 150 -358

📆 Forward Expiration Structure

12-18  C -1.1k / P -8.7k ｜ Activity MEDIUM △ ｜ 7D
12-24  C +0.3k / P -0.2k ｜ Activity LOW ｜ 13D
12-31  C -17 / P +0.8k ｜ Activity MEDIUM △ ｜ 20D
01-08  C +0.3k / P -0.5k ｜ Activity MEDIUM △ ｜ 28D

📆 12-18 Forward Structure
存量OI: C 301.9k / P 196.6k，今日变化ΔOI: C -1.1k / P -8.7k，平值价格ATM: C $4.90 / P $5.30 ｜ ATM IV 71.5%，净 delta 敞口 324k shares
Top ΔOI: P 125 -2,966 ｜ P 120 -2,614 ｜ P 130 -2,017
仓位参考: Max Pain 145 ｜ Put Wall 125（-3.8%，弱）（OI 19.1k）
量化解读： 存量 Call 重｜ATM IV 71.5%｜历史 Rank 100%（近端代理）｜IV/RV 0.84×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 324,347 股

12-24（Activity LOW）仓位参考: Max Pain 131 ｜ Call Wall 131（+0.8%，弱）（OI 7.7k）

12-31（MEDIUM △）Top ΔOI: 120P +669 ｜ 144P +69
12-31（MEDIUM △）仓位参考: Max Pain 140 ｜ Put Wall 135（+3.8%）（OI 15.4k）

01-08（MEDIUM △）Top ΔOI: 120P -599
01-08（MEDIUM △）仓位参考: Max Pain 136 ｜ Call Wall 123（-5.4%，弱）（OI 0.3k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 1（? put_buy_confirmation）
验证状态: N=118 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=118）
环境: Vol STRESS（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-11/SOXX_morning.json