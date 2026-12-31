# 期权晨报 2026-12-31（快照 10:20 ET）

📊 市场环境

SPY $725.20 ｜ QQQ $661.93
VIX 17.55 ↑4.3%（5D +11.9%） ｜ Vol Regime: NORMAL
CNN 恐惧贪婪 41.7（fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-31 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 本周剩余时间暂无【高】重要性美国数据公布

🔍 重点速览
🟡 **近现价集中开仓**: 01-04 262P ΔOI +1,460（距现价 +0.7%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## IWM---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
IWM  昨收 262.45 → 今开 261.70（-0.3%） | 较昨收变动（含盘初走势） ｜ 今日高 262.24 ｜ 低 259.83

Options: P/C成交量 2.35 | OI比 1.31 | ATM IV 25.9% | Skew 1.3pp | Term 0.67 | ExpMove ±1.1%（近端） | Rank 51%
量化视角： IV 中性（Rank 51%）｜期限结构倒挂（Term 0.67，近月 IV 高于远月）｜保护溢价薄（Skew 1.3pp）｜当日成交偏 Put（P/C量 2.35）——观察点，非方向信号
   ⇒ Put/Call Volume: 2.35×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 1.31×（存量 Put 仓位高于 Call）→ 存量 Put-dominant
   ⇒ 两者结构一致
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量Put-dominant
   ExpMove 期限化（expmove_v1）: 01-04（4D）±1.1% ｜ 01-05（5D）±1.3% ｜ 01-06（6D）±1.6% ｜ 01-07（7D）±1.7%
   ⇒ IV–VIX Spread: +8.4pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -989,171,415 | GEX Change vs 上次快照 -61,940,098 | Flip: Primary Flip: 270.63（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 94%（带内） ｜ IV 有效性: VALID 1038 / LOW 269 / INVALID 2695
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 270.63（全链重定价，覆盖 94%）
Put Wall 255（弱结构｜现价高于该位 2.1%） | Call Wall 280（弱结构｜现价低于该位 7.0%）
最近结构参考: Put Wall 255（现价高于该位 2.1%）
量化视角： 负 Gamma（9.89亿，无历史分位）｜负 Gamma 加深（6194万）｜现价位于 Flip 下方 3.82%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 255（Put Wall，弱结构）；上方 265（MaxPain，仅结算参考） / 280（Call Wall，弱结构）。
• Gamma 区域：切换参考 271（全链重定价，覆盖 94%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-15 254.0P — Vol 60,329 | 最新价 $1.12 | OI 61183→110960 (ΔOI +49777张) | ΔOI/Volume 82.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增49777张（+81.4% vs前日OI），连续性待观察（方向未知）
01-15 246.0P — Vol 16,639 | 最新价 $0.43 | OI 41028→53309 (ΔOI +12281张) | ΔOI/Volume 73.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增12281张（+29.9% vs前日OI），连续性待观察（方向未知）
01-15 255.0P — Vol 24,379 | 最新价 $1.27 | OI 106473→117729 (ΔOI +11256张) | ΔOI/Volume 46.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增11256张（+10.6% vs前日OI），连续性待观察（方向未知）
01-15 257.0P — Vol 11,659 | 最新价 $1.62 | OI 5124→12752 (ΔOI +7628张) | ΔOI/Volume 65.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7628张（+148.9% vs前日OI），连续性待观察（方向未知）
12-31 266.0C — Vol 17,597 | 最新价 $0.10 | OI 2248→7132 (ΔOI +4884张) | ΔOI/Volume 27.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增4884张（+217.3% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 85,826 张（Put 80,942 / Call 4,884），跨 2 个期限｜近端保护（3 档，距现价 ≤5%，权利金合计约 $8M，买/卖方向不可观测）｜多期限 Put 集中加仓呈尾部对冲特征（买/卖方向不可观测）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 205.3k / P 269.3k，今日成交量: C 68.2k / P 160.6k，平值价格ATM: C $0.56 / P $0.44 ｜ ATM IV 25.9%，预期波动 ±0.4%，Max Pain 265
Top ΔOI: P 266 -7,061 ｜ P 260 -6,832 ｜ C 266 +4,884

📆 Forward Expiration Structure

01-04  C +4.0k / P +3.8k ｜ Activity HIGH ｜ 4D
01-05  C +0.9k / P +1.2k ｜ Activity HIGH ｜ 5D
01-06  C +0.6k / P +1.7k ｜ Activity HIGH ｜ 6D
01-07  C +0.5k / P +0.3k ｜ Activity HIGH ｜ 7D

📆 01-04 Forward Structure
存量OI: C 11.7k / P 11.6k，今日变化ΔOI: C +4.0k / P +3.8k，平值价格ATM: C $1.50 / P $1.26 ｜ ATM IV 12.3%，净 delta 敞口 -164k shares
Top ΔOI: P 262 +1,460 ｜ P 263 +1,085 ｜ C 268 +879
仓位参考: Max Pain 265 ｜ Call Wall 269（+3.4%）（OI 2.2k） ｜ Put Wall 262（+0.7%，弱）（OI 1.6k）
量化解读： 存量两侧均衡｜ATM IV 12.3%｜历史 Rank 51%（近端代理）｜IV/RV 0.61×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 163,601 股

📆 01-05 Forward Structure
存量OI: C 3.5k / P 5.4k，今日变化ΔOI: C +0.9k / P +1.2k，平值价格ATM: C $1.95 / P $1.40 ｜ ATM IV 13.8%，净 delta 敞口 -18k shares
Top ΔOI: C 266 +223 ｜ P 253 +203 ｜ C 267 +173
仓位参考: Max Pain 267 ｜ Call Wall 280（+7.6%，弱）（OI 0.5k） ｜ Put Wall 267（+2.6%，弱）（OI 0.6k）
量化解读： 存量 Put 重｜ATM IV 13.8%｜历史 Rank 51%（近端代理）｜IV/RV 0.69×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 17,959 股

📆 01-06 Forward Structure
存量OI: C 2.9k / P 7.3k，今日变化ΔOI: C +0.6k / P +1.7k，平值价格ATM: C $2.24 / P $1.79 ｜ ATM IV 14.7%，净 delta 敞口 -58k shares
Top ΔOI: P 263 +611 ｜ P 256 +315 ｜ P 251 +202
仓位参考: Max Pain 265 ｜ Call Wall 269（+3.4%）（OI 1.0k） ｜ Put Wall 265（+1.8%）（OI 2.9k）
量化解读： 存量 Put 重｜ATM IV 14.7%｜历史 Rank 51%（近端代理）｜IV/RV 0.74×（近似）｜净 delta 敞口 负 58,243 股

📆 01-07 Forward Structure
存量OI: C 2.4k / P 1.2k，今日变化ΔOI: C +0.5k / P +0.3k，平值价格ATM: C $2.54 / P $1.92 ｜ ATM IV 15.3%，净 delta 敞口 662 shares
Top ΔOI: C 280 +128 ｜ C 263 +94 ｜ P 250 +87
仓位参考: Max Pain 263 ｜ Call Wall 266（+2.2%，弱）（OI 0.3k） ｜ Put Wall 263（+1.0%，弱）（OI 0.2k）
量化解读： 存量 Call 重｜ATM IV 15.3%｜历史 Rank 51%（近端代理）｜IV/RV 0.77×（近似）｜净 delta 敞口 正 662 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 0 ｜ ✗ 3 ｜ ? 1（? put_buy_confirmation）
验证状态: N=141 ｜ OOS Lift N/A ｜ CI 下界 N/A
历史验证卡（独立Episode）: 命中率 41.1%（95% CI 27.2%-55.0%） ｜ 同标的×月基率 39.3% ｜ 超额 +1.9pp
证据等级: 观察级：与基率不可区分（不可作为信号）
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，未达验证资格（N=141）：regimes=0 < 2；OOS Lift N/A < +5pp；95% CI 下界 N/A 未 > 0；OOS 不可计算（规则冻结后数据不足）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-31/IWM_morning.json