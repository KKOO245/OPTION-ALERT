# 期权晚报 2026-12-22（快照 16:40 ET）

📊 市场环境

SPY $728.70 ｜ QQQ $669.19
VIX 17.35 ↑2.1%（5D -31.7%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 44.1（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-22 21:40） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-23 08:30　【高】Personal Spending MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】PCE 物价 Price Index MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】Personal Income MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.7
- 周三 12-23 08:30　【高】GDP 增速 Rate QoQ Final　预测 4.3 ｜ 实际 待公布 ｜ 前值 2.2
- 周三 12-23 08:30　【高】耐用品订单 Orders MoM　预测 -0.6 ｜ 实际 待公布 ｜ 前值 0.2

🔍 重点速览
🟡 **近现价集中开仓**: 12-23 392P ΔOI +3,546（距现价 +0.1%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-30 397C ΔOI +4,898 占该期限总 OI 39.7%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## TSLA---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
TSLA: 今开 387.30 → 收盘 392.16（+1.3%） ｜ 今日高 393.13 ｜ 低 382.68 ｜ 昨收 391.54 → 收盘 392.16（+0.2%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.82 | OI比 1.14 | ATM IV 41.5% | Skew 0.5pp | Term 1.14 | ExpMove ±1.8%（近端） | Rank 14%
量化视角： IV 历史低位（Rank 14%，期权偏便宜）｜期限结构正常（Term 1.14）｜保护溢价薄（Skew 0.5pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.82×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 1.14×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-23（1D）±1.8% ｜ 12-24（2D）±2.4% ｜ 12-28（6D）±3.1% ｜ 12-30（8D）±4.1%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 109,862,879 | GEX Change vs 上次快照 20,468,406 | Flip: Primary Flip: 370.71（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 100%（带内） ｜ IV 有效性: VALID 1058 / LOW 413 / INVALID 1517
结构观察区: Primary Flip 370.71（全链重定价，覆盖 100%）
最近结构参考: Flip 371（现价高于该位 5.8%）
量化视角： 正 Gamma（1.10亿，无历史分位）｜正 Gamma 增强（+2047万）｜现价位于 Flip 上方 5.79%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 390（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 371（全链重定价，覆盖 100%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-24 135.0P — Vol 30,691（Yahoo补） | 最新价 $0.01 | OI 0→30691 (ΔOI +30691张) | ΔOI/Volume 100.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增30691张（前日OI缺失），连续性待观察（方向未知）
12-24 160.0P — Vol 36 | 最新价 $0.01 | OI 97→10041 (ΔOI +9944张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9944张（+10251.5% vs前日OI），连续性待观察（方向未知）
12-23 240.0P — Vol 1 | 最新价 $0.01 | OI 1→9000 (ΔOI +8999张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8999张（+899900.0% vs前日OI），连续性待观察（方向未知）
12-24 395.0C — Vol 8,850 | 最新价 $4.05 | OI 1313→8692 (ΔOI +7379张) | ΔOI/Volume 83.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7379张（+562.0% vs前日OI），连续性待观察（方向未知）
12-24 407.5C — Vol 2,519 | 最新价 $0.92 | OI 350→7385 (ΔOI +7035张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7035张（+2010.0% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 64,048 张（Put 49,634 / Call 14,414），跨 2 个期限｜远端彩票/名义（3 档，距现价 >10%，价 ≤$0.05）｜多期限 Put 集中加仓呈尾部对冲特征（买/卖方向不可观测）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-23  C +21.7k / P +17.1k ｜ Activity HIGH ｜ 1D
12-24  C +17.0k / P +16.2k ｜ Activity HIGH ｜ 2D
12-28  C +3.5k / P +2.0k ｜ Activity HIGH ｜ 6D
12-30  C +7.3k / P +1.0k ｜ Activity HIGH ｜ 8D

📆 12-23 Forward Structure
存量OI: C 37.3k / P 42.6k，今日变化ΔOI: C +21.7k / P +17.1k，平值价格ATM: C $3.38 / P $3.59 ｜ ATM IV 41.5%，净 delta 敞口 -198k shares
Top ΔOI: C 420 +4,260 ｜ P 392 +3,546 ｜ P 360 +2,356
仓位参考: Max Pain 390 ｜ Call Wall 420（+7.1%，弱）（OI 4.8k） ｜ Put Wall 392.5（+0.1%，弱）（OI 3.7k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 41.5%｜历史 Rank 14%（近端代理）｜IV/RV 0.79×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 197,815 股

📆 12-24 Forward Structure
存量OI: C 145.1k / P 170.4k，今日变化ΔOI: C +17.0k / P +16.2k，平值价格ATM: C $4.65 / P $4.65 ｜ ATM IV 40.7%，净 delta 敞口 -263k shares
Top ΔOI: C 397 +4,552 ｜ P 397 +3,479 ｜ P 395 +2,118
仓位参考: Max Pain 380 ｜ Call Wall 380（-3.1%，弱）（OI 13.6k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 40.7%｜历史 Rank 14%（近端代理）｜IV/RV 0.77×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 263,131 股

📆 12-28 Forward Structure
存量OI: C 10.6k / P 5.8k，今日变化ΔOI: C +3.5k / P +2.0k，平值价格ATM: C $6.05 / P $6.05 ｜ ATM IV 29.7%，净 delta 敞口 21k shares
Top ΔOI: C 410 +799 ｜ C 397 +393
仓位参考: Max Pain 380 ｜ Call Wall 400（+2.0%）（OI 1.4k） ｜ Put Wall 380（-3.1%，弱）（OI 0.5k）
量化解读： 存量 Call 重｜ATM IV 29.7%｜历史 Rank 14%（近端代理）｜IV/RV 0.56×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 20,687 股

📆 12-30 Forward Structure
存量OI: C 9.9k / P 2.4k，今日变化ΔOI: C +7.3k / P +1.0k，平值价格ATM: C $8.02 / P $8.20 ｜ ATM IV 34.7%，净 delta 敞口 240k shares
Top ΔOI: C 397 +4,898 ｜ C 400 +689 ｜ C 395 +425
仓位参考: Max Pain 385 ｜ Call Wall 397.5（+1.4%）（OI 5.0k） ｜ Put Wall 390（-0.6%，弱）（OI 0.3k）
量化解读： 存量 Call 重｜ATM IV 34.7%｜历史 Rank 14%（近端代理）｜IV/RV 0.66×（近似）｜净 delta 敞口 正 239,861 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-22/TSLA_evening.json