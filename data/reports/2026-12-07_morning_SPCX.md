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
🟡 **近现价集中开仓**: 12-09 135C ΔOI +2,436（距现价 +2.8%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-14 110P ΔOI +1,252 占该期限总 OI 12.0%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## SPCX

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SPCX  昨收 132.01 → 今开 131.65（-0.3%） | 较昨收变动（含盘初走势） ｜ 今日高 132.72 ｜ 低 126.88

Options: P/C成交量 0.49 | OI比 0.82 | ATM IV 96.0% | Skew 4.3pp | Term 0.72 | ExpMove ±5.0%（近端） | Rank 95%
量化视角： IV 历史高位（Rank 95%，期权偏贵）｜期限结构倒挂（Term 0.72，近月 IV 高于远月）｜保护溢价中性（Skew 4.3pp）｜存量 Call 偏重（OI比 0.82）——观察点，非方向信号
   ⇒ Put/Call Volume: 0.49×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.82×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-09（2D）±5.0% ｜ 12-11（4D）±0.0% ｜ 12-14（7D）±7.4% ｜ 12-16（9D）±8.5%
   ⇒ IV–VIX Spread: +73.2pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -30,467,682 | GEX Change vs 上次快照 -13,221,430 | Flip: Primary Flip: 134.20（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 764 / LOW 233 / INVALID 1581
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 134.20（全链重定价，覆盖 99%）
最近结构参考: Flip 134（现价低于该位 2.2%）
量化视角： 负 Gamma（3047万，无历史分位）｜负 Gamma 加深（1322万）｜现价位于 Flip 下方 2.18%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 131（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 134（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-08 95.0P — Vol 9,042 | 最新价 $0.67 | OI 50→9056 (ΔOI +9006张) | ΔOI/Volume 99.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9006张（+18012.0% vs前日OI），连续性待观察（方向未知）
12-07 110.0P — Vol 7,171 | 最新价 $0.04 | OI 480→7222 (ΔOI +6742张) | ΔOI/Volume 94.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增6742张（+1404.6% vs前日OI），连续性待观察（方向未知）
12-18 124.0P — Vol 5,630 | 最新价 $3.34 | OI 472→5324 (ΔOI +4852张) | ΔOI/Volume 86.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4852张（+1028.0% vs前日OI），连续性待观察（方向未知）
12-07 135.0C — Vol 10,175 | 最新价 $0.87 | OI 2392→6719 (ΔOI +4327张) | ΔOI/Volume 42.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4327张（+180.9% vs前日OI），连续性待观察（方向未知）
12-11 80.0P — Vol 4,776 | 最新价 $0.04 | OI 1335→4315 (ΔOI +2980张) | ΔOI/Volume 62.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2980张（+223.2% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 27,907 张（Put 23,580 / Call 4,327），跨 4 个期限｜有实质成本保护 1 档（权利金 >$1，买/卖方向不可观测）｜远端彩票/名义（3 档，距现价 >10%，价 ≤$0.05）｜多期限 Put 集中加仓呈尾部对冲特征（买/卖方向不可观测）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 44.7k / P 36.5k，今日成交量: C 55.3k / P 27.1k，平值价格ATM: C $1.65 / P $1.11 ｜ ATM IV 96.0%，预期波动 ±2.1%，Max Pain 131
Top ΔOI: P 110 +6,742 ｜ C 135 +4,327 ｜ P 106 +2,769

📆 Forward Expiration Structure

12-09  C +7.0k / P +7.1k ｜ Activity HIGH ｜ 2D
12-11  C +9.2k / P +17.3k ｜ Activity HIGH ｜ 4D
12-14  C +4.0k / P +2.2k ｜ Activity HIGH ｜ 7D
12-16  C +1.6k / P +2.1k ｜ Activity HIGH ｜ 9D

📆 12-09 Forward Structure
存量OI: C 20.4k / P 18.9k，今日变化ΔOI: C +7.0k / P +7.1k，平值价格ATM: C $3.50 / P $3.03 ｜ ATM IV 76.8%，净 delta 敞口 98k shares
Top ΔOI: C 135 +2,436 ｜ P 120 +2,012 ｜ C 130 +967
仓位参考: Max Pain 133 ｜ Call Wall 135（+2.8%）（OI 4.0k） ｜ Put Wall 120（-8.6%，弱）（OI 2.6k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 76.8%｜历史 Rank 95%（近端代理）｜IV/RV 1.82×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 97,641 股

📆 12-11 Forward Structure
存量OI: C 103.0k / P 107.4k，今日变化ΔOI: C +9.2k / P +17.3k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 78.3%，净 delta 敞口 10k shares
Top ΔOI: C 134 +2,378 ｜ C 139 +2,315
仓位参考: Max Pain 135 ｜ Call Wall 140（+6.7%，弱）（OI 8.9k） ｜ Put Wall 130（-1.0%，弱）（OI 8.1k）
量化解读： 存量两侧均衡｜ATM IV 78.3%｜历史 Rank 95%（近端代理）｜IV/RV 1.86×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 10,097 股

📆 12-14 Forward Structure
存量OI: C 6.3k / P 4.1k，今日变化ΔOI: C +4.0k / P +2.2k，平值价格ATM: C $4.70 / P $5.00 ｜ ATM IV 64.6%，净 delta 敞口 90k shares
Top ΔOI: C 137 +1,127
仓位参考: Max Pain 132 ｜ Call Wall 137（+4.4%，弱）（OI 1.1k） ｜ Put Wall 140（+6.7%，弱）（OI 0.7k）
量化解读： 存量 Call 重｜ATM IV 64.6%｜历史 Rank 95%（近端代理）｜IV/RV 1.53×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 90,303 股

📆 12-16 Forward Structure
存量OI: C 3.4k / P 2.6k，今日变化ΔOI: C +1.6k / P +2.1k，平值价格ATM: C $5.95 / P $5.20 ｜ ATM IV 70.3%，净 delta 敞口 10k shares
仓位参考: Max Pain 132 ｜ Call Wall 139（+5.9%，弱）（OI 0.2k）
量化解读： 存量 Call 重｜⚠️ 背离：存量 Call 重但当日 Put 增仓更多｜ATM IV 70.3%｜历史 Rank 95%（近端代理）｜IV/RV 1.67×（近似）｜净 delta 敞口 正 10,201 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 1（? put_buy_confirmation）
验证状态: N=111 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=111）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-07/SPCX_morning.json