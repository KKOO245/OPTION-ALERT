# 期权晨报 2026-12-22（快照 10:20 ET）

📊 市场环境

SPY $728.38 ｜ QQQ $667.65
VIX 17.99 ↑5.8%（5D -29.2%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 44.1（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-22 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-23 08:30　【高】Personal Spending MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】PCE 物价 Price Index MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】Personal Income MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.7
- 周三 12-23 08:30　【高】GDP 增速 Rate QoQ Final　预测 4.3 ｜ 实际 待公布 ｜ 前值 2.2
- 周三 12-23 08:30　【高】耐用品订单 Orders MoM　预测 -0.6 ｜ 实际 待公布 ｜ 前值 0.2

🔍 重点速览
🟡 **近现价集中开仓**: 12-23 392P ΔOI +3,546（距现价 +0.9%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-30 397C ΔOI +4,898 占该期限总 OI 39.7%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## TSLA---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
TSLA  昨收 391.54 → 今开 387.30（-1.1%） | 较昨收变动（含盘初走势） ｜ 今日高 392.05 ｜ 低 382.68

Options: P/C成交量 0.74 | OI比 1.14 | ATM IV 43.2% | Skew 1.6pp | Term 1.17 | ExpMove ±2.1%（近端） | Rank 19%
量化视角： IV 历史低位（Rank 19%，期权偏便宜）｜期限结构正常偏陡（Term 1.17）｜保护溢价薄（Skew 1.6pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.74×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 1.14×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-23（1D）±2.1% ｜ 12-24（2D）±0.0% ｜ 12-28（6D）±3.5% ｜ 12-30（8D）±4.3%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 89,394,473 | GEX Change vs 上次快照 -23,888,308 | Flip: Primary Flip: 370.84（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 99%（带内） ｜ IV 有效性: VALID 1019 / LOW 405 / INVALID 1564
结构观察区: Primary Flip 370.84（全链重定价，覆盖 99%）
最近结构参考: Flip 371（现价高于该位 4.9%）
量化视角： 正 Gamma（8939万，无历史分位）｜正 Gamma 减弱（2389万）｜现价位于 Flip 上方 4.85%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 390（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 371（全链重定价，覆盖 99%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-30 397.5C — Vol 5,102 | 最新价 $6.00 | OI 83→4981 (ΔOI +4898张) | ΔOI/Volume 96.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4898张（+5901.2% vs前日OI），连续性待观察（方向未知）
12-24 397.5C — Vol 7,692 | 最新价 $3.09 | OI 610→5162 (ΔOI +4552张) | ΔOI/Volume 59.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4552张（+746.2% vs前日OI），连续性待观察（方向未知）
12-23 420.0C — Vol 10,013 | 最新价 $0.10 | OI 515→4775 (ΔOI +4260张) | ΔOI/Volume 42.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4260张（+827.2% vs前日OI），连续性待观察（方向未知）
01-15 215.0P — Vol 4,787 | 最新价 $0.13 | OI 1047→5080 (ΔOI +4033张) | ΔOI/Volume 84.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4033张（+385.2% vs前日OI），连续性待观察（方向未知）
12-23 392.5P — Vol 11,974 | 最新价 $5.21 | OI 145→3691 (ΔOI +3546张) | ΔOI/Volume 29.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3546张（+2445.5% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 21,289 张（Put 7,579 / Call 13,710），跨 4 个期限｜近端保护（1 档，距现价 ≤5%，权利金合计约 $2M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-23  C +21.7k / P +17.1k ｜ Activity HIGH ｜ 1D
12-24  C +17.0k / P +16.2k ｜ Activity HIGH ｜ 2D
12-28  C +3.5k / P +2.0k ｜ Activity HIGH ｜ 6D
12-30  C +7.3k / P +1.0k ｜ Activity HIGH ｜ 8D

📆 12-23 Forward Structure
存量OI: C 37.3k / P 42.6k，今日变化ΔOI: C +21.7k / P +17.1k，平值价格ATM: C $3.45 / P $4.56 ｜ ATM IV 43.2%，净 delta 敞口 -395k shares
Top ΔOI: C 420 +4,260 ｜ P 392 +3,546 ｜ P 360 +2,356
仓位参考: Max Pain 390 ｜ Call Wall 420（+8.0%，弱）（OI 4.8k） ｜ Put Wall 392.5（+0.9%，弱）（OI 3.7k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 43.2%｜历史 Rank 19%（近端代理）｜IV/RV 0.82×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 394,946 股

📆 12-24 Forward Structure
存量OI: C 145.1k / P 170.4k，今日变化ΔOI: C +17.0k / P +16.2k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 39.1%，净 delta 敞口 -426k shares
Top ΔOI: C 397 +4,552 ｜ P 397 +3,479 ｜ P 395 +2,118
仓位参考: Max Pain 380 ｜ Call Wall 380（-2.3%，弱）（OI 13.6k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 39.1%｜历史 Rank 19%（近端代理）｜IV/RV 0.74×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 425,765 股

📆 12-28 Forward Structure
存量OI: C 10.6k / P 5.8k，今日变化ΔOI: C +3.5k / P +2.0k，平值价格ATM: C $6.00 / P $7.80 ｜ ATM IV 31.1%，净 delta 敞口 -317 shares
Top ΔOI: C 410 +799 ｜ P 350 +471 ｜ C 397 +393
仓位参考: Max Pain 380 ｜ Call Wall 400（+2.9%）（OI 1.4k） ｜ Put Wall 350（-10.0%，弱）（OI 0.6k）
量化解读： 存量 Call 重｜ATM IV 31.1%｜历史 Rank 19%（近端代理）｜IV/RV 0.59×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 317 股

📆 12-30 Forward Structure
存量OI: C 9.9k / P 2.4k，今日变化ΔOI: C +7.3k / P +1.0k，平值价格ATM: C $7.83 / P $8.85 ｜ ATM IV 35.4%，净 delta 敞口 195k shares
Top ΔOI: C 397 +4,898 ｜ C 400 +689 ｜ C 395 +425
仓位参考: Max Pain 385 ｜ Call Wall 397.5（+2.2%）（OI 5.0k） ｜ Put Wall 390（+0.3%，弱）（OI 0.3k）
量化解读： 存量 Call 重｜ATM IV 35.4%｜历史 Rank 19%（近端代理）｜IV/RV 0.67×（近似）｜净 delta 敞口 正 195,242 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-22/TSLA_morning.json