# 期权晨报 2026-12-08（快照 10:20 ET）

📊 市场环境

SPY $722.98 ｜ QQQ $646.89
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
🟡 **近现价集中开仓**: 12-09 367P ΔOI +7,122（距现价 +3.0%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-14 390C ΔOI +18,235 占该期限总 OI 49.9%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## TSLA

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
TSLA  昨收 368.12 → 今开 359.55（-2.3%） | 较昨收变动（含盘初走势） ｜ 今日高 362.36 ｜ 低 351.94

Options: P/C成交量 1.15 | OI比 0.78 | ATM IV 69.9% | Skew 5.5pp | Term 0.79 | ExpMove ±3.3%（近端） | Rank 82%
量化视角： IV 历史高位（Rank 82%，期权偏贵）｜期限结构倒挂（Term 0.79，近月 IV 高于远月）｜保护溢价中性（Skew 5.5pp）｜存量 Call 偏重（OI比 0.78）——观察点，非方向信号
   ⇒ Put/Call Volume: 1.15×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.78×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-09（1D）±3.3% ｜ 12-11（3D）±5.2% ｜ 12-14（6D）±6.1% ｜ 12-16（8D）±7.9%
   ⇒ IV–VIX Spread: +47.2pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -22,357,091 | GEX Change vs 上次快照 -10,851,824 | Flip: Primary Flip: 363.33（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 1332 / LOW 273 / INVALID 1333
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 363.33（全链重定价，覆盖 100%）
最近结构参考: Flip 363（现价低于该位 1.8%）
量化视角： 负 Gamma（2236万，无历史分位）｜负 Gamma 加深（1085万）｜现价位于 Flip 下方 1.82%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 375（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 363（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-14 390.0C — Vol 24,626 | 最新价 $3.50 | OI 51→18286 (ΔOI +18235张) | ΔOI/Volume 74.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增18235张（+35754.9% vs前日OI），连续性待观察（方向未知）
12-09 367.5P — Vol 11,776 | 最新价 $7.05 | OI 685→7807 (ΔOI +7122张) | ΔOI/Volume 60.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7122张（+1039.7% vs前日OI），连续性待观察（方向未知）
12-09 400.0C — Vol 12,112 | 最新价 $0.37 | OI 296→5214 (ΔOI +4918张) | ΔOI/Volume 40.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4918张（+1661.5% vs前日OI），连续性待观察（方向未知）
12-11 375.0C — Vol 7,781 | 最新价 $7.02 | OI 275→4922 (ΔOI +4647张) | ΔOI/Volume 59.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4647张（+1689.8% vs前日OI），连续性待观察（方向未知）
12-11 380.0C — Vol 9,040 | 最新价 $5.20 | OI 1210→5511 (ΔOI +4301张) | ΔOI/Volume 47.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4301张（+355.4% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 39,223 张（Put 7,122 / Call 32,101），跨 3 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $5M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-09  C +32.2k / P +22.4k ｜ Activity HIGH ｜ 1D
12-11  C +19.3k / P +16.1k ｜ Activity HIGH ｜ 3D
12-14  C +24.2k / P +3.3k ｜ Activity HIGH ｜ 6D
12-16  C +2.2k / P +2.2k ｜ Activity HIGH ｜ 8D

📆 12-09 Forward Structure
存量OI: C 53.5k / P 41.6k，今日变化ΔOI: C +32.2k / P +22.4k，平值价格ATM: C $5.75 / P $6.03 ｜ ATM IV 69.9%，净 delta 敞口 -431k shares
Top ΔOI: P 367 +7,122 ｜ C 367 +4,116
仓位参考: Max Pain 375 ｜ Call Wall 367.5（+3.0%，弱）（OI 4.1k） ｜ Put Wall 367.5（+3.0%）（OI 7.8k）
量化解读： 存量 Call 重｜ATM IV 69.9%｜历史 Rank 82%（近端代理）｜IV/RV 1.00×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 431,313 股

📆 12-11 Forward Structure
存量OI: C 120.3k / P 243.3k，今日变化ΔOI: C +19.3k / P +16.1k，平值价格ATM: C $9.21 / P $9.25 ｜ ATM IV 69.2%，净 delta 敞口 326k shares
Top ΔOI: C 375 +4,647 ｜ C 380 +4,301
仓位参考: Max Pain 380 ｜ Call Wall 380（+6.5%，弱）（OI 5.5k）
量化解读： 存量 Put 重｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 69.2%｜历史 Rank 82%（近端代理）｜IV/RV 0.99×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 325,601 股

📆 12-14 Forward Structure
存量OI: C 30.1k / P 6.4k，今日变化ΔOI: C +24.2k / P +3.3k，平值价格ATM: C $11.91 / P $9.75 ｜ ATM IV 57.6%，净 delta 敞口 247k shares
Top ΔOI: C 390 +18,235 ｜ C 400 +1,540 ｜ C 365 +722
仓位参考: Max Pain 375 ｜ Call Wall 390（+9.3%）（OI 18.3k） ｜ Put Wall 345（-3.3%，弱）（OI 0.5k）
量化解读： 存量 Call 重｜ATM IV 57.6%｜历史 Rank 82%（近端代理）｜IV/RV 0.82×（近似）｜净 delta 敞口 正 246,967 股

📆 12-16 Forward Structure
存量OI: C 6.6k / P 3.8k，今日变化ΔOI: C +2.2k / P +2.2k，平值价格ATM: C $16.35 / P $11.95 ｜ ATM IV 59.6%，净 delta 敞口 -88k shares
Top ΔOI: P 397 +548 ｜ P 400 +535
仓位参考: Max Pain 400 ｜ Call Wall 365（+2.3%，弱）（OI 0.3k） ｜ Put Wall 365（+2.3%，弱）（OI 0.3k）
量化解读： 存量 Call 重｜ATM IV 59.6%｜历史 Rank 82%（近端代理）｜IV/RV 0.85×（近似）｜净 delta 敞口 负 88,310 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 1（? put_buy_confirmation）
验证状态: N=114 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=114）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-08/TSLA_morning.json