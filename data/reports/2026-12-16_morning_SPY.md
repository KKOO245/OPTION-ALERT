# 期权晨报 2026-12-16（快照 09:08 ET）

📊 市场环境

SPY $697.07 ｜ QQQ $638.94
VIX 24.38 ↓4.0%（5D +17.6%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 22.6（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-16 14:08） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-16 08:30　【高】零售销售 MoM　预测 0 ｜ 实际 0 ｜ 前值 0.3　✅ 今日已公布
- 周四 12-17 08:30　【高】新屋开工　预测 1.254 ｜ 实际 待公布 ｜ 前值 1.309
- 周四 12-17 08:30　【高】建筑许可 Prel　预测 1.31 ｜ 实际 待公布 ｜ 前值 1.295

🔍 重点速览
🟡 **近现价集中开仓**: 12-17 711C ΔOI +7,171（距现价 +2.7%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SPY---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SPY  昨收 688.57 → 今开 701.15（+1.8%） | 较昨收变动（含盘初走势） ｜ 今日高 701.89 ｜ 低 688.45

Options: P/C成交量 1.21 | OI比 0.89 | ATM IV 34.0% | Skew 6.2pp | Term 0.61 | ExpMove ±1.6%（近端） | Rank 97%
量化视角： IV 历史高位（Rank 97%，期权偏贵）｜期限结构倒挂（Term 0.61，近月 IV 高于远月）｜保护溢价显著（Skew 6.2pp，Put 明显贵于 Call）｜当日成交偏 Put（P/C量 1.21）——观察点，非方向信号
   ⇒ Put/Call Volume: 1.21×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 0.89×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量接近均衡
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 28% ｜ P/C OI(近端) 1%
量化视角的组合解读： Gamma 处于历史中位（GEX 分位 28%）｜近端持仓极端 Call 重（P/C OI 分位 1%，历史极低区）——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-17（1D）±1.6% ｜ 12-18（2D）±2.1% ｜ 12-21（5D）±2.4% ｜ 12-22（6D）±2.6%
   ⇒ IV–VIX Spread: +9.6pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -1,238,694,870 | GEX Change vs 上次快照 245,709,509 | Flip: Primary Flip: 710.83（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 87%（带内） ｜ IV 有效性: VALID 2907 / LOW 1027 / INVALID 2510
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 710.83（全链重定价，覆盖 87%）
Put Wall 700（弱结构｜现价低于该位 1.1%）
最近结构参考: Put Wall 700（现价低于该位 1.1%）
量化视角： 负 Gamma（12.39亿，历史分位 28%，中性区）｜负 Gamma 缓解（+2.46亿）｜现价位于 Flip 下方 2.58%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 700（Put Wall，弱结构） / 696（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 711（全链重定价，覆盖 87%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-31 660.0P — Vol 36,396 | 最新价 $4.60 | OI 21264→54907 (ΔOI +33643张) | ΔOI/Volume 92.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增33643张（+158.2% vs前日OI），连续性待观察（方向未知）
12-31 684.0P — Vol 29,072 | 最新价 $10.65 | OI 8378→31727 (ΔOI +23349张) | ΔOI/Volume 80.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增23349张（+278.7% vs前日OI），连续性待观察（方向未知）
12-31 725.0C — Vol 20,367 | 最新价 $1.05 | OI 3839→18849 (ΔOI +15010张) | ΔOI/Volume 73.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增15010张（+391.0% vs前日OI），连续性待观察（方向未知）
01-15 605.0P — Vol 20,374 | 最新价 $2.36 | OI 42567→55628 (ΔOI +13061张) | ΔOI/Volume 64.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增13061张（+30.7% vs前日OI），连续性待观察（方向未知）
01-15 535.0P — Vol 20,053 | 最新价 $0.74 | OI 38807→51810 (ΔOI +13003张) | ΔOI/Volume 64.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增13003张（+33.5% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 98,066 张（Put 83,056 / Call 15,010），跨 2 个期限｜近端保护（2 档，距现价 ≤5%，权利金合计约 $43M，买/卖方向不可观测）｜多期限 Put 集中加仓呈尾部对冲特征（买/卖方向不可观测）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 249.5k / P 222.1k，今日成交量: C 622.4k / P 755.8k，平值价格ATM: C $3.09 / P $2.47 ｜ ATM IV 34.0%，预期波动 ±0.8%，Max Pain 696
Top ΔOI: C 700 +7,363 ｜ P 687 +7,167 ｜ P 670 +6,759

📆 Forward Expiration Structure

12-17  C +73.1k / P +24.1k ｜ Activity HIGH ｜ 1D
12-18  C +61.2k / P -23.6k ｜ Activity MEDIUM △ ｜ 2D
12-21  C +36.2k / P +8.5k ｜ Activity HIGH ｜ 5D
12-22  C +22.4k / P +17.5k ｜ Activity HIGH ｜ 6D

📆 12-17 Forward Structure
存量OI: C 152.5k / P 76.2k，今日变化ΔOI: C +73.1k / P +24.1k，平值价格ATM: C $4.41 / P $6.93 ｜ ATM IV 28.1%，净 delta 敞口 790k shares
Top ΔOI: C 711 +7,171 ｜ C 732 +4,977 ｜ C 702 +4,767
仓位参考: Max Pain 700 ｜ Call Wall 711（+2.7%，弱）（OI 7.6k） ｜ Put Wall 678（-2.1%，弱）（OI 4.4k）
量化解读： 存量 Call 重｜ATM IV 28.1%｜历史 Rank 97%（近端代理）｜IV/RV 1.75×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 790,182 股

12-18（MEDIUM △）Top ΔOI: 700P -10,097 ｜ 670P -9,447
12-18（MEDIUM △）仓位参考: Max Pain 724 ｜ Call Wall 710（+2.5%，弱）（OI 22.7k） ｜ Put Wall 700（+1.1%，弱）（OI 74.2k）

📆 12-21 Forward Structure
存量OI: C 130.9k / P 47.7k，今日变化ΔOI: C +36.2k / P +8.5k，平值价格ATM: C $6.25 / P $10.46 ｜ ATM IV 21.7%，净 delta 敞口 483k shares
Top ΔOI: C 690 +8,066 ｜ C 708 +4,590 ｜ C 713 +4,518
仓位参考: Max Pain 690 ｜ Call Wall 690（-0.4%，弱）（OI 8.1k） ｜ Put Wall 695（+0.4%，弱）（OI 1.5k）
量化解读： 存量 Call 重｜ATM IV 21.7%｜历史 Rank 97%（近端代理）｜IV/RV 1.35×（近似）｜净 delta 敞口 正 482,593 股

📆 12-22 Forward Structure
存量OI: C 65.8k / P 36.2k，今日变化ΔOI: C +22.4k / P +17.5k，平值价格ATM: C $6.97 / P $11.13 ｜ ATM IV 22.2%，净 delta 敞口 24k shares
Top ΔOI: C 714 +5,847 ｜ P 655 +5,342 ｜ C 709 +3,760
仓位参考: Max Pain 700 ｜ Call Wall 709（+2.4%，弱）（OI 3.8k） ｜ Put Wall 680（-1.8%，弱）（OI 1.9k）
量化解读： 存量 Call 重｜ATM IV 22.2%｜历史 Rank 97%（近端代理）｜IV/RV 1.38×（近似）｜净 delta 敞口 正 23,740 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location near_put_concentration | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 1（? put_buy_confirmation）
验证状态: N=125 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=125）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-16/SPY_morning.json