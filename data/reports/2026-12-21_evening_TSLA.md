# 期权晚报 2026-12-21（快照 21:35 ET）

📊 市场环境

SPY $731.48 ｜ QQQ $677.99
VIX 17.00 ↓2.2%（5D -30.9%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 40.1（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-22 01:04） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-23 08:30　【高】Personal Spending MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】PCE 物价 Price Index MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】Personal Income MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.7
- 周三 12-23 08:30　【高】GDP 增速 Rate QoQ Final　预测 4.3 ｜ 实际 待公布 ｜ 前值 2.2
- 周三 12-23 08:30　【高】耐用品订单 Orders MoM　预测 -0.6 ｜ 实际 待公布 ｜ 前值 0.2

🔍 重点速览
🟡 **近现价集中开仓**: 12-24 395C ΔOI +7,379（距现价 +0.9%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-23 240P ΔOI +8,999 占该期限总 OI 21.9%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## TSLA---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
TSLA: 今开 401.52 → 收盘 391.54（-2.5%） ｜ 今日高 406.20 ｜ 低 391.31 ｜ 昨收 393.33 → 收盘 391.54（-0.5%）
Target 状态: 无待验证 Target（今日无 Setup 触发）

Options: P/C成交量 0.70 | OI比 1.63 | ATM IV 40.5% | Skew 1.2pp | Term 1.02 | ExpMove ±2.4%（近端） | Rank 12%
量化视角： IV 历史低位（Rank 12%，期权偏便宜）｜期限结构正常（Term 1.02）｜保护溢价薄（Skew 1.2pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.70×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 1.63×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构不一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 12-23（2D）±2.4% ｜ 12-24（3D）±2.8% ｜ 12-28（7D）±3.4% ｜ 12-30（9D）±4.3%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 113,282,781 | GEX Change vs 上次快照 -10,036,860 | Flip: Primary Flip: 365.76（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 98%（带内） ｜ IV 有效性: VALID 1082 / LOW 386 / INVALID 1320
结构观察区: Primary Flip 365.76（全链重定价，覆盖 98%）
最近结构参考: Flip 366（现价高于该位 7.0%）
量化视角： 正 Gamma（1.13亿，无历史分位）｜正 Gamma 减弱（1004万）｜现价位于 Flip 上方 7.05%｜⚠️ 重点观察：正 Gamma 由正转负（结构切换）——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 378（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 366（全链重定价，覆盖 98%）。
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

12-23  C +6.6k / P +15.8k ｜ Activity HIGH ｜ 2D
12-24  C +28.1k / P +77.0k ｜ Activity HIGH ｜ 3D
12-28  C +2.5k / P +2.2k ｜ Activity HIGH ｜ 7D
12-30  C +1.1k / P +0.5k ｜ Activity HIGH ｜ 9D

📆 12-23 Forward Structure
存量OI: C 15.7k / P 25.5k，今日变化ΔOI: C +6.6k / P +15.8k，平值价格ATM: C $4.26 / P $5.21 ｜ ATM IV 40.5%，净 delta 敞口 71k shares
Top ΔOI: P 365 +1,158
仓位参考: Max Pain 378 ｜ Call Wall 400（+2.2%）（OI 2.7k）
量化解读： 存量 Put 重｜ATM IV 40.5%｜历史 Rank 12%（近端代理）｜IV/RV 0.77×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 71,444 股

📆 12-24 Forward Structure
存量OI: C 128.1k / P 154.2k，今日变化ΔOI: C +28.1k / P +77.0k，平值价格ATM: C $5.10 / P $6.02 ｜ ATM IV 40.1%，净 delta 敞口 860k shares
Top ΔOI: C 395 +7,379
仓位参考: Max Pain 375 ｜ Call Wall 380（-2.9%，弱）（OI 13.6k）
量化解读： 存量 Put 重｜ATM IV 40.1%｜历史 Rank 12%（近端代理）｜IV/RV 0.76×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 859,665 股

📆 12-28 Forward Structure
存量OI: C 7.1k / P 3.8k，今日变化ΔOI: C +2.5k / P +2.2k，平值价格ATM: C $6.67 / P $6.80 ｜ ATM IV 31.5%，净 delta 敞口 25k shares
Top ΔOI: C 400 +395 ｜ P 380 +373 ｜ P 365 +312
仓位参考: Max Pain 378 ｜ Call Wall 400（+2.2%，弱）（OI 1.2k） ｜ Put Wall 380（-2.9%，弱）（OI 0.4k）
量化解读： 存量 Call 重｜ATM IV 31.5%｜历史 Rank 12%（近端代理）｜IV/RV 0.60×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 25,047 股

📆 12-30 Forward Structure
存量OI: C 2.6k / P 1.4k，今日变化ΔOI: C +1.1k / P +0.5k，平值价格ATM: C $8.20 / P $8.70 ｜ ATM IV 34.9%，净 delta 敞口 29k shares
Top ΔOI: C 400 +155 ｜ C 392 +137 ｜ C 405 +72
仓位参考: Max Pain 375 ｜ Call Wall 390（-0.4%，弱）（OI 0.3k） ｜ Put Wall 375（-4.2%）（OI 0.2k）
量化解读： 存量 Call 重｜ATM IV 34.9%｜历史 Rank 12%（近端代理）｜IV/RV 0.66×（近似）｜净 delta 敞口 正 29,350 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-21/TSLA_evening.json