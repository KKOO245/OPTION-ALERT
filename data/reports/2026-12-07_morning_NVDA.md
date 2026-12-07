# 期权晨报 2026-12-07（快照 10:20 ET）

📊 市场环境

SPY $723.28 ｜ QQQ $647.20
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
🟡 **近现价集中开仓**: 12-09 130P ΔOI +4,394（距现价 +0.0%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## NVDA

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
NVDA  昨收 138.81 → 今开 129.60（-6.6%） | 较昨收变动（含盘初走势） ｜ 今日高 131.20 ｜ 低 126.54

Options: P/C成交量 0.95 | OI比 0.44 | ATM IV 107.0% | Skew -6.5pp | Term 0.68 | ExpMove ±6.4%（近端） | Rank 96%
量化视角： IV 历史高位（Rank 96%，期权偏贵）｜期限结构倒挂（Term 0.68，近月 IV 高于远月）｜Put 保护异常便宜（Skew -6.5pp，Put IV < Call IV）｜存量 Call 偏重（OI比 0.44）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.95×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 0.44×（存量 Call 仓位高于 Put）→ 存量 Call-dominant
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量Call-dominant
   ExpMove 期限化（expmove_v1）: 12-09（2D）±6.4% ｜ 12-11（4D）±0.0% ｜ 12-14（7D）±9.6% ｜ 12-16（9D）±10.6%
   ⇒ IV–VIX Spread: +84.2pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -119,163,280 | GEX Change vs 上次快照 -58,895,866 | Flip: Primary Flip: 136.32（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 1213 / LOW 292 / INVALID 1541
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 136.32（全链重定价，覆盖 100%）
最近结构参考: Flip 136（现价低于该位 4.6%）
量化视角： 负 Gamma（1.19亿，无历史分位）｜负 Gamma 加深（5890万）｜现价位于 Flip 下方 4.65%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 141（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 136（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-07 240.0C — Vol 36,777 | 最新价 $0.01 | OI 42→36762 (ΔOI +36720张) | ΔOI/Volume 99.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增36720张（+87428.6% vs前日OI），连续性待观察（方向未知）
12-07 150.0C — Vol 69,830 | 最新价 $0.50 | OI 6938→38072 (ΔOI +31134张) | ΔOI/Volume 44.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增31134张（+448.8% vs前日OI），连续性待观察（方向未知）
12-11 148.0C — Vol 27,873 | 最新价 $2.55 | OI 964→25446 (ΔOI +24482张) | ΔOI/Volume 87.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增24482张（+2539.6% vs前日OI），连续性待观察（方向未知）
12-11 141.0C — Vol 27,041 | 最新价 $4.96 | OI 319→24663 (ΔOI +24344张) | ΔOI/Volume 90.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增24344张（+7631.4% vs前日OI），连续性待观察（方向未知）
12-11 142.0C — Vol 24,153 | 最新价 $4.50 | OI 251→21428 (ΔOI +21177张) | ΔOI/Volume 87.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增21177张（+8437.0% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 137,857 张（Put 0 / Call 137,857），跨 2 个期限——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 389.2k / P 170.7k，今日成交量: C 264.1k / P 249.7k，平值价格ATM: C $1.61 / P $1.42 ｜ ATM IV 107.0%，预期波动 ±2.3%，Max Pain 141
Top ΔOI: C 240 +36,720 ｜ C 150 +31,134 ｜ C 230 +19,330

📆 Forward Expiration Structure

12-09  C +22.6k / P +29.2k ｜ Activity HIGH ｜ 2D
12-11  C +203.6k / P +98.9k ｜ Activity HIGH ｜ 4D
12-14  C +9.7k / P +4.1k ｜ Activity HIGH ｜ 7D
12-16  C +2.3k / P +2.0k ｜ Activity HIGH ｜ 9D

📆 12-09 Forward Structure
存量OI: C 77.3k / P 58.9k，今日变化ΔOI: C +22.6k / P +29.2k，平值价格ATM: C $4.20 / P $4.14 ｜ ATM IV 104.3%，净 delta 敞口 -791k shares
Top ΔOI: C 145 +6,352 ｜ P 130 +4,394 ｜ P 133 +4,347
仓位参考: Max Pain 145 ｜ Call Wall 140（+7.7%，弱）（OI 3.4k） ｜ Put Wall 130（+0.0%，弱）（OI 6.6k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 104.3%｜历史 Rank 96%（近端代理）｜IV/RV 0.84×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 790,840 股

📆 12-11 Forward Structure
存量OI: C 435.5k / P 274.6k，今日变化ΔOI: C +203.6k / P +98.9k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 122.0%，净 delta 敞口 1.6M shares
Top ΔOI: C 148 +24,482 ｜ C 141 +24,344 ｜ C 142 +21,177
仓位参考: Max Pain 141 ｜ Call Wall 141（+8.5%，弱）（OI 24.7k） ｜ Put Wall 130（+0.0%，弱）（OI 10.0k）
量化解读： 存量 Call 重｜ATM IV 122.0%｜历史 Rank 96%（近端代理）｜IV/RV 0.98×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 1,596,762 股

📆 12-14 Forward Structure
存量OI: C 31.3k / P 13.8k，今日变化ΔOI: C +9.7k / P +4.1k，平值价格ATM: C $6.25 / P $6.22 ｜ ATM IV 84.6%，净 delta 敞口 -8k shares
Top ΔOI: C 147 +2,347 ｜ C 150 +2,146 ｜ C 141 +836
仓位参考: Max Pain 145 ｜ Put Wall 130（+0.0%，弱）（OI 1.8k）
量化解读： 存量 Call 重｜ATM IV 84.6%｜历史 Rank 96%（近端代理）｜IV/RV 0.68×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 7,878 股

📆 12-16 Forward Structure
存量OI: C 15.9k / P 5.0k，今日变化ΔOI: C +2.3k / P +2.0k，平值价格ATM: C $6.90 / P $6.87 ｜ ATM IV 84.0%，净 delta 敞口 -11k shares
Top ΔOI: P 110 +783 ｜ C 150 +422 ｜ C 138 +301
仓位参考: Max Pain 145 ｜ Put Wall 130（+0.0%，弱）（OI 0.5k）
量化解读： 存量 Call 重｜ATM IV 84.0%｜历史 Rank 96%（近端代理）｜IV/RV 0.68×（近似）｜净 delta 敞口 负 10,737 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 1（? put_buy_confirmation）
验证状态: N=111 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=111）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-07/NVDA_morning.json