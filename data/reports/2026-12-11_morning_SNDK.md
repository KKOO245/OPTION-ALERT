# 期权晨报 2026-12-11（快照 10:20 ET）

📊 市场环境

SPY $704.45 ｜ QQQ $637.78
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


## SNDK---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SNDK  昨收 85.43 → 今开 86.59（+1.4%） | 较昨收变动（含盘初走势） ｜ 今日高 87.11 ｜ 低 82.62

Options: P/C成交量 0.57 | OI比 0.59 | ATM IV 177.6% | Skew 9.4pp | Term 0.59 | ExpMove ±13.5%（近端） | Rank 96%
量化视角： IV 历史高位（Rank 96%，期权偏贵）｜期限结构倒挂（Term 0.59，近月 IV 高于远月）｜保护溢价显著（Skew 9.4pp，Put 明显贵于 Call）｜存量 Call 偏重（OI比 0.59）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.57×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.59×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-18（7D）±13.5% ｜ 12-24（13D）±17.0% ｜ 12-31（20D）±20.3% ｜ 01-08（28D）±22.9%
   ⇒ IV–VIX Spread: +151.9pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -13,151,833 | GEX Change vs 上次快照 4,289,331 | Flip: Primary Flip: 86.75（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 97%（带内） ｜ IV 有效性: VALID 879 / LOW 780 / INVALID 973
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 86.75（全链重定价，覆盖 97%）
最近结构参考: Flip 87（现价低于该位 3.2%）
量化视角： 负 Gamma（1315万，无历史分位）｜负 Gamma 缓解（+429万）｜现价位于 Flip 下方 3.17%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 90（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 87（全链重定价，覆盖 97%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 90.0C — Vol 24,996 | 最新价 $0.85 | OI 10127→11760 (ΔOI +1633张) | ΔOI/Volume 6.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1633张（+16.1% vs前日OI），连续性待观察（方向未知）
12-11 93.75P — Vol 2,529 | 最新价 $7.15 | OI 1148→2778 (ΔOI +1630张) | ΔOI/Volume 64.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1630张（+142.0% vs前日OI），连续性待观察（方向未知）
12-18 100.0C — Vol 13,186 | 最新价 $1.60 | OI 14038→15588 (ΔOI +1550张) | ΔOI/Volume 11.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1550张（+11.0% vs前日OI），连续性待观察（方向未知）
12-18 80.0P — Vol 7,463 | 最新价 $3.77 | OI 8175→9443 (ΔOI +1268张) | ΔOI/Volume 17.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1268张（+15.5% vs前日OI），连续性待观察（方向未知）
12-18 90.0C — Vol 4,484 | 最新价 $4.20 | OI 7186→8417 (ΔOI +1231张) | ΔOI/Volume 27.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增1231张（+17.1% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 7,312 张（Put 2,898 / Call 4,414），跨 2 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $2M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 187.7k / P 111.3k，今日成交量: C 31.0k / P 17.6k，平值价格ATM: C $1.77 / P $1.48 ｜ ATM IV 177.6%，预期波动 ±3.9%，Max Pain 90
Top ΔOI: C 100 -2,720 ｜ C 92 -2,574 ｜ C 90 +1,633

📆 Forward Expiration Structure

12-18  C +7.5k / P -11.0k ｜ Activity HIGH ｜ 7D
12-24  C +1.0k / P +1.7k ｜ Activity HIGH ｜ 13D
12-31  C +1.0k / P +1.2k ｜ Activity HIGH ｜ 20D
01-08  C +1.1k / P +0.3k ｜ Activity MEDIUM △ ｜ 28D

📆 12-18 Forward Structure
存量OI: C 617.0k / P 487.0k，今日变化ΔOI: C +7.5k / P -11.0k，平值价格ATM: C $5.85 / P $5.50 ｜ ATM IV 120.7%，净 delta 敞口 1.8M shares
Top ΔOI: P 136 -2,814 ｜ P 140 -2,446 ｜ P 146 -2,286
仓位参考: Max Pain 99 ｜ Call Wall 90（+7.1%，弱）（OI 8.4k） ｜ Put Wall 87.5（+4.2%，弱）（OI 18.6k）
量化解读： 存量 Call 重｜ATM IV 120.7%｜历史 Rank 96%（近端代理）｜IV/RV 0.15×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 1,752,156 股

📆 12-24 Forward Structure
存量OI: C 48.5k / P 36.8k，今日变化ΔOI: C +1.0k / P +1.7k，平值价格ATM: C $7.30 / P $7.00 ｜ ATM IV 110.7%，净 delta 敞口 -1k shares
Top ΔOI: P 65 +737 ｜ C 90 +232 ｜ C 95 +219
仓位参考: Max Pain 100 ｜ Put Wall 87.5（+4.2%，弱）（OI 1.7k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 110.7%｜历史 Rank 96%（近端代理）｜IV/RV 0.14×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 1,086 股

📆 12-31 Forward Structure
存量OI: C 54.2k / P 32.2k，今日变化ΔOI: C +1.0k / P +1.2k，平值价格ATM: C $8.88 / P $8.16 ｜ ATM IV 108.6%，净 delta 敞口 11k shares
Top ΔOI: P 85 +444 ｜ C 100 +345 ｜ C 102 -328
仓位参考: Max Pain 94 ｜ Put Wall 85（+1.2%，弱）（OI 1.8k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 108.6%｜历史 Rank 96%（近端代理）｜IV/RV 0.13×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 11,019 股

01-08（MEDIUM △）Top ΔOI: 100C +857 ｜ 70P +146
01-08（MEDIUM △）仓位参考: Max Pain 95 ｜ Call Wall 90（+7.1%，弱）（OI 0.8k） ｜ Put Wall 90（+7.1%，弱）（OI 1.0k）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 1（? put_buy_confirmation）
验证状态: N=118 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=118）
环境: Vol STRESS（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-11/SNDK_morning.json