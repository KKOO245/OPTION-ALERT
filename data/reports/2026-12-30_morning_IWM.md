# 期权晨报 2026-12-30（快照 10:20 ET）

📊 市场环境

SPY $736.03 ｜ QQQ $673.20
VIX 15.56 ↑0.1%（5D -10.3%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 50.9（neutral）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-30 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-31 265P ΔOI +10,020（距现价 -0.1%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 01-06 264P ΔOI +1,011 占该期限总 OI 12.9%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## IWM---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
IWM  昨收 266.58 → 今开 266.71（+0.0%） | 较昨收变动（含盘初走势） ｜ 今日高 266.83 ｜ 低 264.74

Options: P/C成交量 2.80 | OI比 1.20 | ATM IV 16.8% | Skew 0.6pp | Term 0.96 | ExpMove ±0.0%（近端） | Rank 16%
量化视角： IV 历史低位（Rank 16%，期权偏便宜）｜期限结构正常（Term 0.96）｜保护溢价薄（Skew 0.6pp）｜当日成交偏 Put（P/C量 2.80）——观察点，非方向信号
   ⇒ Put/Call Volume: 2.80×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 1.20×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 12-31（1D）±0.0% ｜ 01-04（5D）±1.1% ｜ 01-05（6D）±1.4% ｜ 01-06（7D）±1.7%
   ⇒ IV–VIX Spread: +1.2pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -710,713,608 | GEX Change vs 上次快照 -268,221,808 | Flip: Primary Flip: 270.42（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 94%（带内） ｜ IV 有效性: VALID 1038 / LOW 266 / INVALID 2700
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 270.42（全链重定价，覆盖 94%）
Put Wall 255（弱结构｜现价高于该位 4.0%） | Call Wall 280（弱结构｜现价低于该位 5.3%）
最近结构参考: Flip 270（现价低于该位 2.0%）
量化视角： 负 Gamma（7.11亿，无历史分位）｜负 Gamma 加深（2.68亿）｜现价位于 Flip 下方 1.95%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 255（Put Wall，弱结构）；上方 267（MaxPain，仅结算参考） / 280（Call Wall，弱结构）。
• Gamma 区域：切换参考 270（全链重定价，覆盖 94%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-29 255.0P — Vol 44,939 | 最新价 $1.59 | OI 2314→46172 (ΔOI +43858张) | ΔOI/Volume 97.6% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增43858张（+1895.3% vs前日OI），连续性待观察（方向未知）
01-22 260.0P — Vol 22,622 | 最新价 $1.80 | OI 541→22202 (ΔOI +21661张) | ΔOI/Volume 95.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增21661张（+4003.9% vs前日OI），连续性待观察（方向未知）
12-31 265.0P — Vol 13,520 | 最新价 $0.57 | OI 13271→23291 (ΔOI +10020张) | ΔOI/Volume 74.1% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增10020张（+75.5% vs前日OI），连续性待观察（方向未知）
12-31 266.0P — Vol 15,385 | 最新价 $0.90 | OI 5085→9383 (ΔOI +4298张) | ΔOI/Volume 27.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4298张（+84.5% vs前日OI），连续性待观察（方向未知）
12-30 269.0C — Vol 8,966 | 最新价 $0.09 | OI 723→4870 (ΔOI +4147张) | ΔOI/Volume 46.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4147张（+573.6% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 83,984 张（Put 79,837 / Call 4,147），跨 4 个期限｜近端保护（4 档，距现价 ≤5%，权利金合计约 $11M，买/卖方向不可观测）｜多期限 Put 集中加仓呈尾部对冲特征（买/卖方向不可观测）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 19.3k / P 23.2k，今日成交量: C 47.7k / P 133.7k，平值价格ATM: C $0.49 / P $0.47 ｜ ATM IV 16.8%，预期波动 ±0.4%，Max Pain 267
Top ΔOI: C 269 +4,147 ｜ P 265 +3,901 ｜ P 266 +2,308

📆 Forward Expiration Structure

12-31  C +3.0k / P +15.3k ｜ Activity HIGH ｜ 1D
01-04  C +1.0k / P +1.2k ｜ Activity HIGH ｜ 5D
01-05  C +0.5k / P +1.4k ｜ Activity HIGH ｜ 6D
01-06  C +1.2k / P +1.5k ｜ Activity HIGH ｜ 7D

📆 12-31 Forward Structure
存量OI: C 188.9k / P 275.6k，今日变化ΔOI: C +3.0k / P +15.3k，平值价格ATM: C $0.00 / P $0.00 ｜ ATM IV 16.2%，净 delta 敞口 -608k shares
Top ΔOI: P 265 +10,020 ｜ P 266 +4,298 ｜ P 263 +1,792
仓位参考: Max Pain 265 ｜ Call Wall 280（+5.6%，弱）（OI 14.8k） ｜ Put Wall 260（-1.9%，弱）（OI 36.3k）
量化解读： 存量 Put 重｜ATM IV 16.2%｜历史 Rank 16%（近端代理）｜IV/RV 0.84×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 608,191 股

📆 01-04 Forward Structure
存量OI: C 7.7k / P 7.8k，今日变化ΔOI: C +1.0k / P +1.2k，平值价格ATM: C $1.52 / P $1.31 ｜ ATM IV 11.2%，净 delta 敞口 -24k shares
Top ΔOI: C 270 +339 ｜ P 265 +203 ｜ P 267 +177
仓位参考: Max Pain 267 ｜ Call Wall 269（+1.5%）（OI 2.3k） ｜ Put Wall 252（-5.0%，弱）（OI 1.2k）
量化解读： 存量两侧均衡｜ATM IV 11.2%｜历史 Rank 16%（近端代理）｜IV/RV 0.58×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 23,855 股

📆 01-05 Forward Structure
存量OI: C 2.6k / P 4.3k，今日变化ΔOI: C +0.5k / P +1.4k，平值价格ATM: C $2.32 / P $1.49 ｜ ATM IV 12.1%，净 delta 敞口 -12k shares
Top ΔOI: P 256 +391 ｜ P 260 +381 ｜ P 255 +253
仓位参考: Max Pain 268 ｜ Call Wall 280（+5.6%）（OI 0.6k） ｜ Put Wall 267（+0.7%，弱）（OI 0.5k）
量化解读： 存量 Put 重｜ATM IV 12.1%｜历史 Rank 16%（近端代理）｜IV/RV 0.63×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 11,852 股

📆 01-06 Forward Structure
存量OI: C 2.3k / P 5.6k，今日变化ΔOI: C +1.2k / P +1.5k，平值价格ATM: C $2.85 / P $1.70 ｜ ATM IV 12.7%，净 delta 敞口 -24k shares
Top ΔOI: P 264 +1,011 ｜ C 269 +924 ｜ P 257 +121
仓位参考: Max Pain 267 ｜ Call Wall 269（+1.5%）（OI 1.0k） ｜ Put Wall 265（-0.1%）（OI 2.9k）
量化解读： 存量 Put 重｜ATM IV 12.7%｜历史 Rank 16%（近端代理）｜IV/RV 0.66×（近似）｜净 delta 敞口 负 23,554 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 1 ｜ ✗ 2 ｜ ? 1（? put_buy_confirmation）
验证状态: N=141 ｜ OOS Lift N/A ｜ CI 下界 N/A
历史验证卡（独立Episode）: 命中率 41.1%（95% CI 27.2%-55.0%） ｜ 同标的×月基率 39.1% ｜ 超额 +2.1pp
证据等级: 观察级：与基率不可区分（不可作为信号）
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，未达验证资格（N=141）：regimes=0 < 2；OOS Lift N/A < +5pp；95% CI 下界 N/A 未 > 0；OOS 不可计算（规则冻结后数据不足）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-30/IWM_morning.json