# 期权晚报 2026-12-30（快照 18:03 ET）

📊 市场环境

SPY $729.61 ｜ QQQ $669.63
VIX 16.82 ↑8.2%（5D -3.0%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 44.4（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-30 23:02） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-31 265P ΔOI +10,020（距现价 +1.0%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）
🔵 **期限 OI 集中**: 01-06 264P ΔOI +1,011 占该期限总 OI 12.9%
   ⇒ 新增仓位相对该期限总量显著（结构观察，非资金方向）


## IWM---CBOE

📋 Thesis Scorecard（今开/晨间条件 vs 收盘实况，只打事实勾）
IWM: 今开 266.71 → 收盘 262.45（-1.6%） ｜ 今日高 266.83 ｜ 低 261.49 ｜ 昨收 266.58 → 收盘 262.45（-1.5%）
Target 等待验证: 3D 收盘涨跌 <= -0.02（3D） — PENDING（评估日 ≈ 2027-01-04，窗口结束前不做对错判定）

Options: P/C成交量 1.80 | OI比 1.20 | ATM IV 23.7% | Skew 26.3pp | Term 0.71 | ExpMove ±0.8%（近端） | Rank 41%
量化视角： IV 中性（Rank 41%）｜期限结构倒挂（Term 0.71，近月 IV 高于远月）｜保护溢价显著（Skew 26.3pp，Put 明显贵于 Call）｜当日成交偏 Put（P/C量 1.80）——观察点，非方向信号
   ⇒ Put/Call Volume: 1.80×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 1.20×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 12-31（1D）±0.8% ｜ 01-04（5D）±1.2% ｜ 01-05（6D）±1.4% ｜ 01-06（7D）±1.6%
   ⇒ IV–VIX Spread: +6.9pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -915,326,911 | GEX Change vs 上次快照 -204,613,303 | Flip: Primary Flip: 270.87（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 94%（带内） ｜ IV 有效性: VALID 1001 / LOW 294 / INVALID 2709
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 270.87（全链重定价，覆盖 94%）
Put Wall 255（弱结构｜现价高于该位 2.9%） | Call Wall 280（弱结构｜现价低于该位 6.3%）
最近结构参考: Put Wall 255（现价高于该位 2.9%）
量化视角： 负 Gamma（9.15亿，无历史分位）｜负 Gamma 加深（2.05亿）｜现价位于 Flip 下方 3.11%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 255（Put Wall，弱结构）；上方 267（MaxPain，仅结算参考） / 280（Call Wall，弱结构）。
• Gamma 区域：切换参考 271（全链重定价，覆盖 94%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 261.0P — Vol 2,359 | 最新价 $1.50 | OI 2152→9887 (ΔOI +7735张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7735张（+359.4% vs前日OI），连续性待观察（方向未知）
12-31 262.0P — Vol 9,768 | 最新价 $0.13 | OI 13127→20739 (ΔOI +7612张) | ΔOI/Volume 77.9% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7612张（+58.0% vs前日OI），连续性待观察（方向未知）
01-22 258.0P — Vol 65 | 最新价 $1.45 | OI 833→4669 (ΔOI +3836张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增3836张（+460.5% vs前日OI），连续性待观察（方向未知）
01-06 265.0P — Vol 102 | 最新价 $1.37 | OI 72→2867 (ΔOI +2795张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2795张（+3881.9% vs前日OI），连续性待观察（方向未知）
12-31 259.0P — Vol 701 | 最新价 $0.05 | OI 1452→3557 (ΔOI +2105张) | ΔOI/Volume N/A（量数据不完整） | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增2105张（+145.0% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 24,083 张（Put 24,083 / Call 0），跨 4 个期限｜近端保护（5 档，距现价 ≤5%，权利金合计约 $2M，买/卖方向不可观测）｜彩票/名义 1 档（价 ≤$0.05）｜多期限 Put 集中加仓呈尾部对冲特征（买/卖方向不可观测）——方向未知，观察连续性，观察点，非方向信号
📆 Forward Expiration Structure

12-31  C +3.0k / P +15.3k ｜ Activity HIGH ｜ 1D
01-04  C +1.0k / P +1.2k ｜ Activity HIGH ｜ 5D
01-05  C +0.5k / P +1.4k ｜ Activity HIGH ｜ 6D
01-06  C +1.2k / P +1.5k ｜ Activity HIGH ｜ 7D

📆 12-31 Forward Structure
存量OI: C 188.9k / P 275.6k，今日变化ΔOI: C +3.0k / P +15.3k，平值价格ATM: C $1.42 / P $0.71 ｜ ATM IV 18.8%，净 delta 敞口 -1.2M shares
Top ΔOI: P 265 +10,020 ｜ P 266 +4,298 ｜ P 263 +1,792
仓位参考: Max Pain 265 ｜ Call Wall 280（+6.7%，弱）（OI 14.8k） ｜ Put Wall 260（-0.9%，弱）（OI 36.3k）
量化解读： 存量 Put 重｜ATM IV 18.8%｜历史 Rank 41%（近端代理）｜IV/RV 0.97×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 负 1,166,816 股

📆 01-04 Forward Structure
存量OI: C 7.7k / P 7.8k，今日变化ΔOI: C +1.0k / P +1.2k，平值价格ATM: C $1.95 / P $1.11 ｜ ATM IV 12.2%，净 delta 敞口 -54k shares
Top ΔOI: C 270 +339 ｜ P 265 +203 ｜ P 267 +177
仓位参考: Max Pain 267 ｜ Call Wall 269（+2.5%）（OI 2.3k） ｜ Put Wall 252（-4.0%，弱）（OI 1.2k）
量化解读： 存量两侧均衡｜ATM IV 12.2%｜历史 Rank 41%（近端代理）｜IV/RV 0.63×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 53,601 股

📆 01-05 Forward Structure
存量OI: C 2.6k / P 4.3k，今日变化ΔOI: C +0.5k / P +1.4k，平值价格ATM: C $2.26 / P $1.44 ｜ ATM IV 13.1%，净 delta 敞口 -31k shares
Top ΔOI: P 256 +391 ｜ P 260 +381 ｜ P 255 +253
仓位参考: Max Pain 268 ｜ Call Wall 280（+6.7%）（OI 0.6k） ｜ Put Wall 267（+1.7%，弱）（OI 0.5k）
量化解读： 存量 Put 重｜ATM IV 13.1%｜历史 Rank 41%（近端代理）｜IV/RV 0.68×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 31,355 股

📆 01-06 Forward Structure
存量OI: C 2.3k / P 5.6k，今日变化ΔOI: C +1.2k / P +1.5k，平值价格ATM: C $2.45 / P $1.70 ｜ ATM IV 14.0%，净 delta 敞口 -63k shares
Top ΔOI: P 264 +1,011 ｜ C 269 +924 ｜ P 257 +121
仓位参考: Max Pain 267 ｜ Call Wall 269（+2.5%）（OI 1.0k） ｜ Put Wall 265（+1.0%）（OI 2.9k）
量化解读： 存量 Put 重｜ATM IV 14.0%｜历史 Rank 41%（近端代理）｜IV/RV 0.73×（近似）｜净 delta 敞口 负 62,672 股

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

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-30/IWM_evening.json