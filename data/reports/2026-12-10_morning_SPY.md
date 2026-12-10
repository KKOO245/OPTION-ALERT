# 期权晨报 2026-12-10（快照 10:20 ET）

📊 市场环境

SPY $702.34 ｜ QQQ $632.60
VIX 21.64 ↑4.4%（5D +17.2%） ｜ Vol Regime: ELEVATED
CNN 恐惧贪婪 24.1（extreme fear）
全市场 P/C OI（OCC 结算 08-28，2023-06 以来）: Equity 0.75（分位 12%） ｜ Index 0.94（分位 11%）
⇒ 全市场个股期权存量 Put/Call = 0.75，Call 侧明显更重，815 个结算日中只高于 12% 的交易日，处于历史低位区间
⇒ 全市场指数期权存量 Put/Call = 0.94，接近均衡略偏 Call，815 个结算日中只高于 11% 的交易日，处于历史低位区间

⇒ VIX ↑ = SPX 期权隐含的近 30 日预期波动率上升；不判方向，不进入 Direction Edge。

📌 数据源：CBOE（源文档 2026-12-10 15:20） ｜ ΔOI 口径：同源日环比（HIGH，可作观察依据）

## 📅 本周重要美国宏观日历（仅【高】，美东时间）
- 周四 12-10 08:30　【高】Core Inflation Rate MoM　预测 0.2 ｜ 实际 0.2 ｜ 前值 0.3　✅ 今日已公布
- 周四 12-10 08:30　【高】Core Inflation Rate YoY　预测 2.9 ｜ 实际 2.9 ｜ 前值 2.6　✅ 今日已公布
- 周四 12-10 08:30　【高】Inflation Rate MoM　预测 -0.1 ｜ 实际 -0.1 ｜ 前值 0.4　✅ 今日已公布
- 周四 12-10 08:30　【高】Inflation Rate YoY　预测 3.7 ｜ 实际 3.7 ｜ 前值 3.7　✅ 今日已公布

🔍 重点速览
🟡 **近现价集中开仓**: 12-11 745C ΔOI +15,010（距现价 +3.6%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SPY---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SPY  昨收 724.75 → 今开 717.96（-0.9%） | 较昨收变动（含盘初走势） ｜ 今日高 725.58 ｜ 低 715.40

Options: P/C成交量 1.06 | OI比 1.10 | ATM IV 37.1% | Skew 4.4pp | Term 0.48 | ExpMove ±1.3%（近端） | Rank 98%
量化视角： IV 历史高位（Rank 98%，期权偏贵）｜期限结构倒挂（Term 0.48，近月 IV 高于远月）｜保护溢价中性（Skew 4.4pp）｜当日成交与存量接近均衡——观察点，非方向信号
   ⇒ Put/Call Volume: 1.06×（Put 与 Call 成交量接近）→ 方向 Unknown
   ⇒ Put/Call OI: 1.10×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交接近均衡，存量接近均衡
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 34% ｜ P/C OI(近端) 4%
量化视角的组合解读： Gamma 处于历史中位（GEX 分位 34%）｜近端持仓极端 Call 重（P/C OI 分位 4%，历史极低区）——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 12-11（1D）±1.3% ｜ 12-14（4D）±1.7% ｜ 12-15（5D）±1.9% ｜ 12-16（6D）±2.1%
   ⇒ IV–VIX Spread: +15.5pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -986,341,708 | GEX Change vs 上次快照 -137,516,292 | Flip: Primary Flip: 729.52（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 96%（带内） ｜ IV 有效性: VALID 3052 / LOW 536 / INVALID 2356
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 729.52（全链重定价，覆盖 96%）
Put Wall 700（弱结构｜现价高于该位 2.7%）
最近结构参考: Flip 730（现价低于该位 1.5%）
量化视角： 负 Gamma（9.86亿，历史分位 34%，中性区）｜负 Gamma 加深（1.38亿）｜现价位于 Flip 下方 1.46%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：下方 700（Put Wall，弱结构）；上方 727（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 730（全链重定价，覆盖 96%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-08 750.0C — Vol 16,328 | 最新价 $3.42 | OI 30377→45512 (ΔOI +15135张) | ΔOI/Volume 92.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增15135张（+49.8% vs前日OI），连续性待观察（方向未知）
12-11 745.0C — Vol 28,991 | 最新价 $0.18 | OI 12914→27924 (ΔOI +15010张) | ΔOI/Volume 51.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增15010张（+116.2% vs前日OI），连续性待观察（方向未知）
12-11 703.0P — Vol 17,644 | 最新价 $0.60 | OI 3231→11259 (ΔOI +8028张) | ΔOI/Volume 45.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增8028张（+248.5% vs前日OI），连续性待观察（方向未知）
12-10 730.0C — Vol 64,117 | 最新价 $1.65 | OI 3964→11784 (ΔOI +7820张) | ΔOI/Volume 12.2% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7820张（+197.3% vs前日OI），连续性待观察（方向未知）
12-18 727.0C — Vol 9,097 | 最新价 $7.45 | OI 1550→8988 (ΔOI +7438张) | ΔOI/Volume 81.8% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增7438张（+479.9% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 53,431 张（Put 8,028 / Call 45,403），跨 4 个期限｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 239.3k / P 262.2k，今日成交量: C 746.1k / P 788.8k，平值价格ATM: C $2.74 / P $2.97 ｜ ATM IV 37.1%，预期波动 ±0.8%，Max Pain 727
Top ΔOI: C 730 +7,820 ｜ P 710 +6,949 ｜ C 740 +6,603

📆 Forward Expiration Structure

12-11  C +72.2k / P +36.1k ｜ Activity HIGH ｜ 1D
12-14  C +24.7k / P +14.1k ｜ Activity HIGH ｜ 4D
12-15  C +22.5k / P +12.0k ｜ Activity HIGH ｜ 5D
12-16  C +24.3k / P +14.0k ｜ Activity HIGH ｜ 6D

📆 12-11 Forward Structure
存量OI: C 418.6k / P 476.9k，今日变化ΔOI: C +72.2k / P +36.1k，平值价格ATM: C $4.65 / P $4.68 ｜ ATM IV 27.6%，净 delta 敞口 1.0M shares
Top ΔOI: C 745 +15,010 ｜ P 703 +8,028 ｜ C 730 +7,240
仓位参考: Max Pain 729 ｜ Call Wall 730（+1.5%，弱）（OI 15.8k） ｜ Put Wall 700（-2.6%，弱）（OI 25.7k）
量化解读： 存量两侧均衡｜⚠️ 背离：存量 Put 重但当日 Call 增仓更多｜ATM IV 27.6%｜历史 Rank 98%（近端代理）｜IV/RV 1.10×（近似）｜期限倒挂（近端 IV > 远月）｜净 delta 敞口 正 1,012,532 股

📆 12-14 Forward Structure
存量OI: C 96.9k / P 77.0k，今日变化ΔOI: C +24.7k / P +14.1k，平值价格ATM: C $5.84 / P $6.16 ｜ ATM IV 19.4%，净 delta 敞口 -128k shares
Top ΔOI: C 725 +3,848 ｜ P 730 +2,379 ｜ C 750 +2,363
仓位参考: Max Pain 725 ｜ Call Wall 725（+0.8%，弱）（OI 4.6k） ｜ Put Wall 700（-2.6%，弱）（OI 5.4k）
量化解读： 存量 Call 重｜ATM IV 19.4%｜历史 Rank 98%（近端代理）｜IV/RV 0.77×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 127,905 股

📆 12-15 Forward Structure
存量OI: C 66.5k / P 64.6k，今日变化ΔOI: C +22.5k / P +12.0k，平值价格ATM: C $6.60 / P $7.25 ｜ ATM IV 20.1%，净 delta 敞口 -104k shares
Top ΔOI: P 693 +4,695 ｜ C 744 +3,843 ｜ C 748 +2,315
仓位参考: Max Pain 725 ｜ Call Wall 725（+0.8%，弱）（OI 2.6k） ｜ Put Wall 723（+0.6%，弱）（OI 2.2k）
量化解读： 存量两侧均衡｜ATM IV 20.1%｜历史 Rank 98%（近端代理）｜IV/RV 0.80×（近似）｜净 delta 敞口 负 103,776 股

📆 12-16 Forward Structure
存量OI: C 80.5k / P 54.9k，今日变化ΔOI: C +24.3k / P +14.0k，平值价格ATM: C $7.49 / P $7.75 ｜ ATM IV 20.3%，净 delta 敞口 -48k shares
Top ΔOI: C 750 +3,510 ｜ C 735 +3,454 ｜ P 680 +2,821
仓位参考: Max Pain 725 ｜ Call Wall 735（+2.2%，弱）（OI 11.1k） ｜ Put Wall 710（-1.2%，弱）（OI 3.8k）
量化解读： 存量 Call 重｜ATM IV 20.3%｜历史 Rank 98%（近端代理）｜IV/RV 0.81×（近似）｜净 delta 敞口 负 48,242 股

📅 事件差分（观察，非因果）: 12-11（1D）ATM IV 27.6% vs 12-14 19.4%（差 +8.2pp）——覆盖 Core Inflation Rate MoM、Core Inflation Rate YoY、Inflation Rate MoM、Inflation Rate YoY
   符合'覆盖事件的期权溢价更高'（美联储 IFDP 1376 实证；单日截面，需连续多日确认）

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 1（? put_buy_confirmation）
验证状态: N=118 ｜ OOS Lift N/A ｜ CI 下界 N/A
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，样本不足（N=118）
环境: Vol ELEVATED（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-10/SPY_morning.json