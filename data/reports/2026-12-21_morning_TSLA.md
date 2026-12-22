# 期权晨报 2026-12-21（快照 10:21 ET）

📊 市场环境

SPY $731.32 ｜ QQQ $677.99
VIX 17.79 ↑2.3%（5D -27.7%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 40.1（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-21 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周三 12-23 08:30　【高】Personal Spending MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】PCE 物价 Price Index MoM　预测 0.2 ｜ 实际 待公布 ｜ 前值 0.3
- 周三 12-23 08:30　【高】Personal Income MoM　预测 0.3 ｜ 实际 待公布 ｜ 前值 0.7
- 周三 12-23 08:30　【高】GDP 增速 Rate QoQ Final　预测 4.3 ｜ 实际 待公布 ｜ 前值 2.2
- 周三 12-23 08:30　【高】耐用品订单 Orders MoM　预测 -0.6 ｜ 实际 待公布 ｜ 前值 0.2

🔍 重点速览
🟡 **近现价集中开仓**: 12-24 395C ΔOI +7,379（距现价 +0.0%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 12-23 240P ΔOI +8,999 占该期限总 OI 21.9%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## TSLA---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
TSLA  昨收 393.33 → 今开 401.52（+2.1%） | 较昨收变动（含盘初走势） ｜ 今日高 406.20 ｜ 低 393.04

Options: P/C成交量 0.68 | OI比 0.88 | ATM IV 56.6% | Skew 1.2pp | Term 0.86 | ExpMove ±2.9%（近端） | Rank 62%
量化视角： IV 中性（Rank 62%）｜期限结构倒挂（Term 0.86，近月 IV 高于远月）｜保护溢价薄（Skew 1.2pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 0.68×（Call 成交量高于 Put）→ 方向 Unknown
   ⇒ Put/Call OI: 0.88×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Call，存量接近均衡
   ExpMove 期限化（expmove_v1）: 12-23（2D）±2.9% ｜ 12-24（3D）±0.0% ｜ 12-28（7D）±3.8% ｜ 12-30（9D）±4.5%
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: POSITIVE（模型分类） | GEX(存量) 123,319,641 | GEX Change vs 上次快照 34,235,983 | Flip: Primary Flip: 369.04（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 97%（带内） ｜ IV 有效性: VALID 995 / LOW 444 / INVALID 1563
结构观察区: Primary Flip 369.04（全链重定价，覆盖 97%）
最近结构参考: Flip 369（现价高于该位 7.0%）
量化视角： 正 Gamma（1.23亿，无历史分位）｜正 Gamma 增强（+3424万）｜现价位于 Flip 上方 7.00%——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 380（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 369（全链重定价，覆盖 97%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
12-24 135.0P — Vol 30,691 | 最新价 $0.01 | OI 0→30691 (ΔOI +30691张) | ΔOI/Volume 100.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增30691张（前日OI缺失），连续性待观察（方向未知）
12-24 160.0P — Vol 12,388 | 最新价 $0.01 | OI 97→10041 (ΔOI +9944张) | ΔOI/Volume 80.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9944张（+10251.5% vs前日OI），连续性待观察（方向未知）
12-23 240.0P — Vol 13,420 | 最新价 $0.01 | OI 1→9000 (ΔOI +8999张) | ΔOI/Volume 67.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8999张（+899900.0% vs前日OI），连续性待观察（方向未知）
12-24 395.0C — Vol 11,555 | 最新价 $6.59 | OI 1313→8692 (ΔOI +7379张) | ΔOI/Volume 63.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7379张（+562.0% vs前日OI），连续性待观察（方向未知）
12-24 407.5C — Vol 8,060 | 最新价 $2.20 | OI 350→7385 (ΔOI +7035张) | ΔOI/Volume 87.3% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7035张（+2010.0% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 64,048 张（Put 49,634 / Call 14,414），跨 2 个期限｜远端彩票/名义（3 档，距现价 >10%，价 ≤$0.05）｜多期限 Put 集中加仓呈尾部对冲特征（买/卖方向不可观测）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 40.0k / P 35.1k，今日成交量: C 179.5k / P 122.0k，平值价格ATM: C $2.56 / P $2.22 ｜ ATM IV 56.6%，预期波动 ±1.2%，Max Pain 380
Top ΔOI: C 395 +2,478 ｜ P 380 +2,217 ｜ C 405 +2,162

📆 Forward Expiration Structure

12-23  C +6.6k / P +15.8k ｜ Activity HIGH ｜ 2D
12-24  C +28.1k / P +77.0k ｜ Activity HIGH ｜ 3D
12-28  C +2.5k / P +2.2k ｜ Activity HIGH ｜ 7D
12-30  C +1.1k / P +0.5k ｜ Activity HIGH ｜ 9D

📆 12-23 Forward Structure
存量OI: C 15.7k / P 25.5k，今日变化ΔOI: C +6.6k / P +15.8k，平值价格ATM: C $5.91 / P $5.35 ｜ ATM IV 45.1%，净 delta 敞口 137k shares
Top ΔOI: P 365 +1,158
仓位参考: Max Pain 378 ｜ Call Wall 400（+1.3%）（OI 2.7k）
量化解读： 存量 Put 重｜ATM IV 45.1%｜历史 Rank 62%（近端代理）｜IV/RV 0.82×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 137,089 股

📆 12-24 Forward Structure
存量OI: C 128.1k / P 154.2k，今日变化ΔOI: C +28.1k / P +77.0k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 59.4%，净 delta 敞口 1.2M shares
Top ΔOI: C 395 +7,379
仓位参考: Max Pain 375 ｜ Call Wall 380（-3.8%，弱）（OI 13.6k）
量化解读： 存量 Put 重｜ATM IV 59.4%｜历史 Rank 62%（近端代理）｜IV/RV 1.07×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 1,212,147 股

📆 12-28 Forward Structure
存量OI: C 7.1k / P 3.8k，今日变化ΔOI: C +2.5k / P +2.2k，平值价格ATM: C $8.00 / P $6.83 ｜ ATM IV 33.4%，净 delta 敞口 45k shares
Top ΔOI: C 400 +395 ｜ P 380 +373 ｜ P 365 +312
仓位参考: Max Pain 378 ｜ Call Wall 400（+1.3%，弱）（OI 1.2k） ｜ Put Wall 380（-3.8%，弱）（OI 0.4k）
量化解读： 存量 Call 重｜ATM IV 33.4%｜历史 Rank 62%（近端代理）｜IV/RV 0.60×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 正 45,332 股

📆 12-30 Forward Structure
存量OI: C 2.6k / P 1.4k，今日变化ΔOI: C +1.1k / P +0.5k，平值价格ATM: C $9.15 / P $8.64 ｜ ATM IV 36.0%，净 delta 敞口 37k shares
Top ΔOI: C 400 +155 ｜ C 392 +137 ｜ C 405 +72
仓位参考: Max Pain 375 ｜ Call Wall 390（-1.2%，弱）（OI 0.3k） ｜ Put Wall 375（-5.0%）（OI 0.2k）
量化解读： 存量 Call 重｜ATM IV 36.0%｜历史 Rank 62%（近端代理）｜IV/RV 0.65×（近似）｜净 delta 敞口 正 36,776 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup: 今日无 Setup 触发（机械检查全部 Setup）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-21/TSLA_morning.json