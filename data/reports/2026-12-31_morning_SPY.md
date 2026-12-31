# 期权晨报 2026-12-31（快照 10:20 ET）

📊 市场环境

SPY $725.20 ｜ QQQ $661.91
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
🟡 **近现价集中开仓**: 01-04 759C ΔOI +8,107（距现价 +4.4%）
   ⇒ 高等级 OI 变化且贴近现价；方向 Unknown（买开/卖开不可观测）


## SPY---CBOE

📋 昨日晚报 → 今日晨报（只列关键项，低于阈值不单列）
SPY  昨收 729.61 → 今开 728.30（-0.2%） | 较昨收变动（含盘初走势） ｜ 今日高 729.18 ｜ 低 724.81

Options: P/C成交量 1.98 | OI比 1.08 | ATM IV 23.2% | Skew 3.1pp | Term 0.62 | ExpMove ±0.9%（近端） | Rank 88%
量化视角： IV 历史高位（Rank 88%，期权偏贵）｜期限结构倒挂（Term 0.62，近月 IV 高于远月）｜保护溢价中性（Skew 3.1pp）｜当日成交偏 Put（P/C量 1.98）——观察点，非方向信号
   ⇒ Put/Call Volume: 1.98×（Put 成交量高于 Call）→ 方向 Unknown
   ⇒ Put/Call OI: 1.08×（两侧接近均衡）
   ⇒ 当日成交 vs 存量仓位：当日成交偏 Put，存量接近均衡
   ⇒ 历史分位（15年 lambdaclass 全链口径）: GEX 50% ｜ P/C OI(近端) 3%
量化视角的组合解读： Gamma 处于历史中位（GEX 分位 50%）｜近端持仓极端 Call 重（P/C OI 分位 3%，历史极低区）——观察点，非方向信号
   ExpMove 期限化（expmove_v1）: 01-04（4D）±0.9% ｜ 01-05（5D）±1.2% ｜ 01-06（6D）±1.3% ｜ 01-07（7D）±1.5%
   ⇒ IV–VIX Spread: +5.7pp*（*近月 ATM IV − VIX；期限未对齐，仅作相对波动率 Proxy，不直接代表期权定价贵/便宜）
🔧 结构（未验证研究层：Mechanism Scenario A/B——OI 开仓方向不可观测）
Gamma Regime: NEGATIVE（模型分类） | GEX(存量) -276,230,980 | GEX Change vs 上次快照 -115,274,778 | Flip: Primary Flip: 728.58（PRIMARY，全链重定价 + 覆盖达标）
🔎 测量完整性: GEX 符号契约 gex_sign_v1（Model A: Call+ / Put−）｜ Gamma 口径 全链重定价 ｜ Effective GEX 覆盖: 90%（带内） ｜ IV 有效性: VALID 2735 / LOW 605 / INVALID 3148
   ⇒ 全链负Gamma，波动易被放大（模型层）
结构观察区: Primary Flip 728.58（全链重定价，覆盖 90%）
最近结构参考: Flip 729（现价低于该位 0.2%）
量化视角： 负 Gamma（2.76亿，历史分位 50%，中性区）｜负 Gamma 加深（1.15亿）｜现价位于 Flip 下方 0.24%｜⚠️ 重点观察：负 Gamma 且日内加深——观察点，非方向信号
🧭 结构解读（全部依赖上方假设）
• 支撑/压力参考：上方 728（MaxPain，仅结算参考）。
• Gamma 区域：切换参考 729（全链重定价，覆盖 90%）。
• 做市商（条件机制）：若 Scenario A + 负 Gamma 成立，跌破关键位下方可能对应顺周期卖出压力增加；实际做市商对冲流量不可观测。Scenario B → 方向相反。不进入方向决策。
• 失效参考：跌破关键位结构参考失效（结构性参考，非预测）。
🔺 Activity（事实层，方向 Unknown）
01-12 740.0C — Vol 15,011 | 最新价 $2.66 | OI 346→13099 (ΔOI +12753张) | ΔOI/Volume 85.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增12753张（+3685.8% vs前日OI），连续性待观察（方向未知）
12-31 752.0C — Vol 15,760 | 最新价 $0.03 | OI 3455→16142 (ΔOI +12687张) | ΔOI/Volume 80.5% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增12687张（+367.2% vs前日OI），连续性待观察（方向未知）
01-15 704.0P — Vol 26,483 | 最新价 $2.07 | OI 30329→41818 (ΔOI +11489张) | ΔOI/Volume 43.4% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增11489张（+37.9% vs前日OI），连续性待观察（方向未知）
12-31 751.0C — Vol 14,874 | 最新价 $0.03 | OI 6741→17899 (ΔOI +11158张) | ΔOI/Volume 75.0% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增11158张（+165.5% vs前日OI），连续性待观察（方向未知）
01-08 721.0P — Vol 10,757 | 最新价 $2.88 | OI 1686→11555 (ΔOI +9869张) | ΔOI/Volume 91.7% | Magnitude: HIGH | 完整度: HIGH
   ⇒ 大额净增9869张（+585.4% vs前日OI），连续性待观察（方向未知）
量化视角： 5 个事件合计 ΔOI ≈ 57,956 张（Put 21,358 / Call 36,598），跨 4 个期限｜近端保护（2 档，距现价 ≤5%，权利金合计约 $5M，买/卖方向不可观测）｜Put 增仓为主（孤立/局部，暂不构成模式推断）——方向未知，观察连续性，观察点，非方向信号
🎯 今日到期（0DTE）
存量OI: C 1142.1k / P 1231.0k，今日成交量: C 451.2k / P 893.5k，平值价格ATM: C $1.73 / P $1.92 ｜ ATM IV 23.2%，预期波动 ±0.5%，Max Pain 728
Top ΔOI: C 752 +12,687 ｜ C 751 +11,158 ｜ P 745 -10,594

📆 Forward Expiration Structure

01-04  C +66.1k / P +34.3k ｜ Activity HIGH ｜ 4D
01-05  C +16.6k / P +11.7k ｜ Activity HIGH ｜ 5D
01-06  C +25.2k / P +8.0k ｜ Activity HIGH ｜ 6D
01-07  C +7.0k / P +6.0k ｜ Activity HIGH ｜ 7D

📆 01-04 Forward Structure
存量OI: C 182.0k / P 108.4k，今日变化ΔOI: C +66.1k / P +34.3k，平值价格ATM: C $3.27 / P $3.32 ｜ ATM IV 10.5%，净 delta 敞口 -598k shares
Top ΔOI: C 759 +8,107 ｜ C 760 +7,416 ｜ C 745 +5,982
仓位参考: Max Pain 734 ｜ Call Wall 745（+2.5%，弱）（OI 11.1k） ｜ Put Wall 725（-0.2%，弱）（OI 6.4k）
量化解读： 存量 Call 重｜ATM IV 10.5%｜历史 Rank 88%（近端代理）｜IV/RV 0.48×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 598,067 股

📆 01-05 Forward Structure
存量OI: C 63.7k / P 52.0k，今日变化ΔOI: C +16.6k / P +11.7k，平值价格ATM: C $4.14 / P $4.26 ｜ ATM IV 11.8%，净 delta 敞口 -139k shares
Top ΔOI: P 715 +3,703 ｜ C 731 +2,403 ｜ C 740 +2,082
仓位参考: Max Pain 734 ｜ Call Wall 743（+2.2%，弱）（OI 5.0k） ｜ Put Wall 734（+1.0%，弱）（OI 6.3k）
量化解读： 存量 Call 重｜ATM IV 11.8%｜历史 Rank 88%（近端代理）｜IV/RV 0.54×（近似）｜期限正常（远月高于近端）｜净 delta 敞口 负 139,138 股

📆 01-06 Forward Structure
存量OI: C 55.5k / P 29.3k，今日变化ΔOI: C +25.2k / P +8.0k，平值价格ATM: C $4.76 / P $4.71 ｜ ATM IV 12.5%，净 delta 敞口 -59k shares
Top ΔOI: C 769 +3,994 ｜ C 770 +3,697 ｜ C 762 +2,338
仓位参考: Max Pain 734 ｜ Call Wall 740（+1.8%，弱）（OI 3.2k） ｜ Put Wall 713（-1.9%，弱）（OI 3.2k）
量化解读： 存量 Call 重｜ATM IV 12.5%｜历史 Rank 88%（近端代理）｜IV/RV 0.57×（近似）｜净 delta 敞口 负 58,991 股

📆 01-07 Forward Structure
存量OI: C 25.6k / P 24.0k，今日变化ΔOI: C +7.0k / P +6.0k，平值价格ATM: C $5.48 / P $5.34 ｜ ATM IV 13.1%，净 delta 敞口 -32k shares
Top ΔOI: C 747 -1,366 ｜ C 738 +1,094 ｜ P 675 +973
仓位参考: Max Pain 735 ｜ Call Wall 740（+1.8%，弱）（OI 4.1k） ｜ Put Wall 730（+0.4%，弱）（OI 5.7k）
量化解读： 存量两侧均衡｜ATM IV 13.1%｜历史 Rank 88%（近端代理）｜IV/RV 0.59×（近似）｜净 delta 敞口 负 32,270 股

数据质量: 行情 A ｜ 期权结构 A ｜ 流向 C ｜ 做市商机制 C —— Flow 相关层（Activity 连续性、做市商机制解读）置信度受限。
Setup A v1 — Core Conditions
Price Regime DOWN | Location below_flip | Gamma Regime NEGATIVE（模型层）
Confirmation: ✓ 2 ｜ ✗ 1 ｜ ? 1（? put_buy_confirmation）
验证状态: N=141 ｜ OOS Lift N/A ｜ CI 下界 N/A
历史验证卡（独立Episode）: 命中率 41.1%（95% CI 27.2%-55.0%） ｜ 同标的×月基率 39.3% ｜ 超额 +1.9pp
证据等级: 观察级：与基率不可区分（不可作为信号）
Target: 3D_close_return <= -0.02 — PENDING（evaluation date 待窗口结束）
Status: 实验中，未达验证资格（N=141）：regimes=0 < 2；OOS Lift N/A < +5pp；95% CI 下界 N/A 未 > 0；OOS 不可计算（规则冻结后数据不足）
环境: Vol NORMAL（仅环境标签，不参与计票）

数据溯源：完整表见附录 / thesis / analytics/daily/2026-12-31/SPY_morning.json