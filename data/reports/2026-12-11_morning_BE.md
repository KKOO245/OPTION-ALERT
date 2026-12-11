# 期权晨报 2026-12-11（快照 11:06 ET）

📊 市场环境

SPY $706.85 ｜ QQQ $640.57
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
🟡 **近现价集中开仓**: 12-31 180P ΔOI +98（距现价 +1.9%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）

📌 周末待办（详情见今晚晚报）：
• 每周同步：cd D:\git\Option Alert-数据储存；git pull


## BE---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
BE  昨收 180.31 → 今开 180.00（-0.2%） | 较昨收变动（含盘初走势） ｜ 今日高 181.33 ｜ 低 170.91

Options: P/C成交量 0.61 | OI比 0.64 | ATM IV 117.5% | Skew 5.8pp | Term 0.78 | ExpMove ±11.3%（近端） | Rank 73%
量化视角： IV 中性（Rank 73%）｜期限结构倒挂（Term 0.78，近月 IV 高于远月）｜保护溢价中性（Skew 5.8pp）｜存量 Call 偏重（OI比 0.64）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.61×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.64×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-18（7D）±11.3% ｜ 12-24（13D）±14.5% ｜ 12-31（20D）±16.4% ｜ 01-08（28D）±19.8%
   ⇒ IV–VIX Spread: +93.5pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -7,505,984 | GEX Change vs 上次快照 650,467 | Flip: Primary Flip: 186.65（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 566 / LOW 186 / INVALID 296
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 186.65（全链重定价，覆盖 99%）
最近结构参考: Flip 187（现价低于该位 5.4%）
量化视角： 负 Gamma（751万，无历史分位）｜负 Gamma 缓解（+65万）｜现价位于 Flip 下方 5.36%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 185（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 187（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-11 182.5C — Vol 3,393 | 最新价 $3.63 | OI 410→1288 (ΔOI +878张) | ΔOI/Volume 25.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增878张（+214.2% vs前日OI），连续性待观察（方向未知）
12-11 190.0C — Vol 4,823 | 最新价 $1.33 | OI 827→1637 (ΔOI +810张) | ΔOI/Volume 16.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增810张（+97.9% vs前日OI），连续性待观察（方向未知）
12-18 230.0C — Vol 1,434 | 最新价 $0.70 | OI 5752→6499 (ΔOI +747张) | ΔOI/Volume 52.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增747张（+13.0% vs前日OI），连续性待观察（方向未知）
01-15 100.0P — Vol 694 | 最新价 $0.82 | OI 3388→4050 (ΔOI +662张) | ΔOI/Volume 95.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增662张（+19.5% vs前日OI），连续性待观察（方向未知）
12-11 210.0C — Vol 3,488 | 最新价 $0.07 | OI 1525→2134 (ΔOI +609张) | ΔOI/Volume 17.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增609张（+39.9% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 3,706 张（Put 662 / Call 3,044），跨 3 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 41.7k / P 26.7k，今日成交量: C 10.0k / P 6.1k，平值价格ATM: C $1.68 / P $2.61 ｜ ATM IV 117.5%，预期波动 ±2.4%，Max Pain 185
Top ΔOI: C 182 +878 ｜ C 190 +810 ｜ P 227 -748

📆 Forward Expiration Structure

12-18  C +2.8k / P -1.1k ｜ Activity HIGH ｜ 7D
12-24  C +1.3k / P +1.2k ｜ Activity HIGH ｜ 13D
12-31  C +97 / P +0.6k ｜ Activity HIGH ｜ 20D
01-08  C +0.2k / P +0.2k ｜ Activity HIGH ｜ 28D

📆 12-18 Forward Structure
存量OI: C 85.2k / P 85.8k，今日变化ΔOI: C +2.8k / P -1.1k，平值价格ATM: C $9.55 / P $10.35 ｜ ATM IV 99.9%，净 delta 敞口 275k shares
Top ΔOI: P 270 -1,290 ｜ P 280 -1,164
仓位参考: Max Pain 200 ｜ Call Wall 180（+1.9%，弱）（OI 2.4k） ｜ Put Wall 175（-0.9%，弱）（OI 4.4k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 99.9%｜历史 Rank 73%（近端代理）｜IV/RV 0.73×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 275,098 股

📆 12-24 Forward Structure
存量OI: C 9.1k / P 9.8k，今日变化ΔOI: C +1.3k / P +1.2k，平值价格ATM: C $12.24 / P $13.35 ｜ ATM IV 95.0%，净 delta 敞口 -4k shares
Top ΔOI: P 165 +430 ｜ C 220 +384
仓位参考: Max Pain 185 ｜ Call Wall 185（+4.7%，弱）（OI 0.5k） ｜ Put Wall 180（+1.9%，弱）（OI 0.9k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 95.0%｜历史 Rank 73%（近端代理）｜IV/RV 0.70×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 3,902 股

📆 12-31 Forward Structure
存量OI: C 10.6k / P 8.5k，今日变化ΔOI: C +97 / P +0.6k，平值价格ATM: C $14.95 / P $13.93 ｜ ATM IV 92.5%，净 delta 敞口 -14k shares
Top ΔOI: P 170 +367 ｜ C 210 +124 ｜ P 180 +98
仓位参考: Max Pain 190 ｜ Call Wall 190（+7.6%，弱）（OI 0.4k） ｜ Put Wall 175（-0.9%，弱）（OI 0.8k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 92.5%｜历史 Rank 73%（近端代理）｜IV/RV 0.68×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 13,689 股

📆 01-08 Forward Structure
存量OI: C 2.7k / P 2.1k，今日变化ΔOI: C +0.2k / P +0.2k，平值价格ATM: C $18.00 / P $17.00 ｜ ATM IV 91.9%，净 delta 敞口 9k shares
Top ΔOI: C 120 +83 ｜ C 185 +73
仓位参考: Max Pain 200 ｜ Call Wall 185（+4.7%，弱）（OI 0.1k） ｜ Put Wall 190（+7.6%，弱）（OI 0.2k）
量化解读： 存量 Call 重｜ATM IV 91.9%｜历史 Rank 73%（近端代理）｜IV/RV 0.67×（近似）｜净 delta 敞口 正 8,922 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 1（? put_buy_confirmation）
验证状态: N=118 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=118）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-11/BE_morning.json